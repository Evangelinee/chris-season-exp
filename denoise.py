"""Optional CPU noise reduction for Blender builds without bundled OIDN."""
from PIL import Image
import numpy as np
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
for path in sys.argv[1:]:
 with TemporaryDirectory() as tmp:
  src,dst=[Path(tmp)/n for n in ('in.pfm','out.pfm')]
  im=Image.open(path).convert('RGB')
  with src.open('wb') as f:
   f.write(f'PF\n{im.width} {im.height}\n-1.0\n'.encode())
   (np.asarray(im,dtype='<f4')[::-1]/255).tofile(f)
  subprocess.run(['oidnDenoise','-d','cpu','--ldr',src,'--srgb','-o',dst],check=True)
  with dst.open('rb') as f:
   for _ in range(3):f.readline()
   result=np.fromfile(f,dtype='<f4').reshape(im.height,im.width,3)[::-1]
  Image.fromarray(np.clip(result*255+.5,0,255).astype('uint8')).save(path)
