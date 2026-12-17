"""Denoise each review frame with the free Intel OIDN command line tool."""
from pathlib import Path
import subprocess,sys,shutil,time,os
folder=Path('clean')
folder.mkdir(exist_ok=True)
for f in ([int(v) for v in sys.argv[1:] if v.isdigit()] or range(1,2701,9)):
 name=f'{f:04}.png'
 src=Path('review')/name
 dst=folder/name
 if dst.exists():continue
 if '--wait' in sys.argv:
  while not src.exists():time.sleep(1)
  time.sleep(.09)
 if not src.exists():raise FileNotFoundError(src)
 tmp=folder/'temp.png'
 shutil.copyfile(src,tmp)
 subprocess.run([sys.executable,'denoise.py',str(tmp)],check=True,stdout=subprocess.DEVNULL)
 os.replace(tmp,dst)
