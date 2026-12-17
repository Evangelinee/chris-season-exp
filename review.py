import bpy as b,sys,os
s=b.context.scene
s.use_nodes=False
s.render.use_persistent_data=True
s.render.resolution_percentage=25
s.cycles.samples=3
s.cycles.max_bounces=3
s.cycles.sample_clamp_indirect=3
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
os.makedirs('review',exist_ok=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for f in (map(int,args) if args else range(1,2701,9)):
 path=os.path.abspath('review/%04d.png'%f)
 if os.path.exists(path):continue
 s.frame_set(f);s.cycles.samples=5 if 361<=f<=1980 or 2161<=f<=2340 else 3;s.render.filepath=path
 b.ops.render.render(write_still=True)
