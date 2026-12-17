"""Run with blender -b -P moments.py. Reuse Phase 1 generator up to its export."""
from pathlib import Path
base=Path(__file__).resolve().parent

exec(compile((base/'scene.py').read_text().split('b.ops.file.pack_all()')[0],str(base/'scene.py'),'exec'))
os.chdir(base)
s.frame_start=1;s.frame_end=2700
s.render.resolution_x=1920;s.render.resolution_y=1080
s.render.use_persistent_data=True
s.render.filepath='//frames/'
s.cycles.samples=48
s.render.film_transparent=False
skin=mat('Honey',(.51,.228,.116));tan=mat('Chestnut',(.37,.135,.067))
hair=mat('Espresso',(.028,.012,.009));dark=mat('Denim',(.025,.042,.075))
rose=mat('Rose',(.55,.084,.099));blue=mat('Marine',(.035,.18,.30))
wool=mat('Mustard',(.69,.32,.048));grey=mat('Silver',(.38,.32,.28))
ink=mat('Ink',(.029,.048,.106))
def key(o,path,t,val):
 setattr(o,path,val);o.keyframe_insert(data_path=path,frame=start+round(t*179))
def move(o,t,p):key(o,'location',t,p)
def rot(o,t,p):key(o,'rotation_euler',t,p)
def parent(o,r):
 o.parent=r;return o
def empty(n,p=(0,0,0)):return obj(n,None,p)
def segment(m,r):
 o=ball(m,0,0,0,r,r,1);o.rotation_mode='QUATERNION';return o
def stretch(o,t,a,b):
 a,b=V(a),V(b);v=b-a
 move(o,t,(a+b)/2);key(o,'scale',t,(1,1,v.length+.066));key(o,'rotation_quaternion',t,v.to_track_quat('Z','Y'))
def shot(n,name,p,target,lens):
 global start,stage,idx
 idx=n;start=1+(n-1)*180
 group('%02d '%n+name)
 c=cam('Shot %02d '%n+name,p,target,lens)
 if n==1:s.camera=c
 s.timeline_markers.new(name,frame=start).camera=c
 stage=empty(name)
def finish():
 for o in list(col.objects):
  if o!=stage and not o.parent and o.type!='CAMERA':o.parent=stage
  if o.type in ['LIGHT','MESH','CURVE','FONT']:
   for f,h in [(start-1,True),(start,False),(start+180,True)]:
    o.hide_render=h;o.keyframe_insert('hide_render',frame=f)
    o.hide_viewport=h;o.keyframe_insert('hide_viewport',frame=f)
def text3(word,p,size,m,angle=0):
 a=b.data.curves.new(word,'FONT');a.body=word;a.align_x='CENTER';a.align_y='CENTER';a.size=size;a.extrude=.001;a.materials.append(m)
 o=obj(word,a,p);o.rotation_euler.x=angle;return o
def smooth(t):return (1-cos(pi*max(0,min(1,t))))/2
def pulse(t):return sin(pi*t)**2
times=[i/24 for i in range(25)]
# Character coordinates: hips at local origin, gaze along -Y. Hands follow world-space props.
def actor(person,x,y,angle=0,pose='stand',action='talk',left=None,right=None,z=0):
 from mathutils import Matrix
 size=[1,.96,1.045,.96,.68,.61][person]
 fabric=[rose,T,blue,wool,blue,R][person];face=[skin,tan,tan,skin,skin,tan][person]
 h=[hair,hair,grey,grey,H,hair][person]
 seated=pose!='stand'
 origin=V((x,y,z+(.105*size if pose=='floor' else (.079*size+.54 if pose=='sofa' else .46+.078*size) if seated else .895*size)))
 M=Matrix.Rotation(angle,3,'Z')
 root=empty(['Sister • cranberry','Sister • evergreen','Grandpa','Grandma','Child A','Child B'][person],origin)
 root.scale=(size,)*3;root.rotation_euler.z=angle
 def own(o,p=None):return parent(o,p or root)
 def orb(m,x,y,z,a,b,c,p=None):return own(ball(m,x,y,z,a,b,c),p)
 torso=own(empty('Breath'))
 orb(dark,0,0,.018,.368,.294,.224)
 orb(fabric,0,0,.293,.429,.30,.62,torso)
 orb(fabric,0,0,.126,.416,.307,.292,torso)
 orb(C,0,0,.525,.305,.259,.087,torso)
 orb(face,0,0,.569,.149,.144,.186,torso)
 for j in range(3):orb(C,0,-.151,.25+j*.086,.025,.014,.025,torso)
 head=own(empty('Gaze',(0,-.013,.696)),torso)
 orb(face,0,-.021,0,.307,.283,.356,head)
 orb(h,0,.039,.074,.345,.311,.288,head)
 if person in (0,1,3,5):
  orb(h,0,.107,-.061,.336,.176,.396,head)
  if person in (1,3):orb(h,0,.133,.186,.191,.178,.174,head)
  else:
   for j in (-1,1):
    for k in range(6):orb(h,j*(.154+.014*sin(k)),.038,-.092*k,.114,.131,.162,head)
 eyes=[]
 for j in (-1,1):
  orb(face,j*.145,-.006,-.015,.052,.058,.088,head)
  orb(h,j*.124,-.073,.103,.083,.111,.155,head).rotation_euler.y=-j*.45
  eyes.append(orb(K,j*.061,-.157,.002,.041,.026,.052,head))
  orb(N,j*.061-.006,-.17,.011,.011,.007,.011,head)
  orb(h,j*.062,-.148,.049,.055,.014,.015,head).rotation_euler.y=j*.1
 orb(face,0,-.158,-.025,.035,.033,.037,head)
 mouth=orb(hair,0,-.158,-.064,.062,.016,.021,head)
 own(line(H,[(i*.009,-.159,-.067+.0012*i*i) for i in range(-4,5)],.006),head)
 for j in (-1,1):
  hip=(.107*j,0,0)
  knee=(j*.126,-.391,-.029) if seated else (j*.115,-.027,-.405)
  foot=(j*.185,-.685,-.009) if pose=='floor' else (j*.126,-.425,-.44 if pose!='sofa' else -.517) if seated else (j*.121,0,-.789)
  for a,d in [(hip,knee),(knee,foot)]:stretch(own(segment(dark,.168)),0,a,d)
  orb(H,foot[0],foot[1]-.059,foot[2]-.03,.158,.276,.142)
  arm=own(segment(fabric,.142));fore=own(segment(fabric,.109));palm=orb(face,0,0,0,.096,.109,.118)
  orb(face,-j*.039,-.029,.005,.053,.068,.061,palm)
  for t in times:
   u=t*2*pi;v=sin(2*u+person)
   shoulder=V((j*.186,0,.465))
   target=left if j<0 else right
   hand=V((j*.23,-.195,.006)) if not seated else V((j*.155,-.328,.104))
   if action=='talk' and j==1:hand+=V((.032,-.112,.22))*pulse(t)*(.8+.2*v)
   if action=='wave' and j==1:hand=V((.36+.117*sin(3*u),-.16,.33+.411*smooth(t*5)))
   if action=='pray':hand=V((j*.044,-.281,.412))
   if action=='sing':hand=V((j*.177,-.328,.319+.016*v))
   if target:hand=M.transposed()@(V(target(t))-origin)/size
   d=hand-shoulder
   side=V((j*.48,.26,-1));side-=side.project(d)
   elbow=shoulder+d*.51+side.normalized()*sqrt(max(.001,.30**2-d.length_squared*.25))
   stretch(arm,t,shoulder,elbow);stretch(fore,t,elbow,hand);move(palm,t,hand)
 for t in times:
  u=2*pi*t
  tilt=.12 if action in ('mix','write','play') else 0
  if action=='pray':tilt=.43*smooth(t*3)
  if action=='laugh':tilt=-.14*pulse(t)*(1+.32*sin(6*u))
  rot(head,t,(tilt+.049*sin(2*u+person),.045*cos(u+person),(.31 if person%2==0 else -.31)*pulse(t)+.037*sin(2*u)))
  rot(torso,t,(.029*sin(u+person)+(.108 if action in ('mix','write','play') else 0),.024*sin(u),.026*sin(u+person)))
  key(mouth,'scale',t,(1,1,.65+abs(sin(5*u+person))*1.8 if action in ('sing','talk','laugh') else .48))
  for eye in eyes:key(eye,'scale',t,(1,1,.08 if round(24*t) in [5+person,19+person] or (action=='pray' and t>.25) else 1))
 return root
shot(1,'One last sweater',(-.92,-7.37,2.36),(-2.42,-5.27,1.045),38)
light(-1.4,-6.55,2.32,57,.74)
X(T,-2.02,-5.22,.91,.88,.704,.194,.07)
lid=empty('Packing hinge',(-2.02,-4.88,.996))
parent(X(T,0,-.34,0,.88,.68,.089,.041),lid)
parent(X(C,0,-.34,-.053,.791,.598,.025),lid)
for t in times:rot(lid,t,(-1.09+1.09*smooth(2.3*t-1.28),0,0))
def sweater(t):
 q=smooth(t*2.25)
 return (-2.42+.334*q,-5.89+.579*q,1.267+.151*sin(pi*q)-.292*q)
sweat=X(rose,0,0,0,.467,.341,.092,.042)
for t in times:move(sweat,t,sweater(t))
actor(0,-2.43,-5.98,pi,'stand','mix',lambda t:V(sweater(t))+V((.21,-.041,.053))+V((0,-.42,.18))*smooth(4*t-2),lambda t:V(sweater(t))+V((-.18,-.06,.043))+V((0,-.47,.19))*smooth(4*t-2))
finish()
shot(2,'The driveway',(10.52,-9.13,3.28),(6.15,-3.81,.59),32)
car=empty('Reverse into drive')
for o in list(b.data.collections['Family estate car'].objects):
 if o.type=='MESH' and o.location.z>-.15:parent(o,car)
for t in times:
 move(car,t,(0,-3.49*(1-smooth(t*1.21)),0))
 for o in car.children:
  if abs(o.location.z-.189)<.002:rot(o,t,(0,pi/2,-10*smooth(t*1.21)))
# Keep car visible after this shot.
# car pivot remains at the origin outside this cut
car.parent=None
finish()
shot(3,'At the door',(7.46,-2.43,1.72),(5.61,1.02,.863),36)
light(6.21,-.62,2.26,101,.86)
actor(0,5.83,.77,-.62,action='wave',z=-.16)
actor(1,6.28,1.57,-.71,action='wave',z=-.16)
actor(3,5.07,1.23,.82,action='wave')
finish()
shot(4,'Stir together',(2.14,-7.64,1.68),(2.51,-5.13,1.32),37)
spoon=next(o for o in b.data.collections['Baking together'].objects if abs(o.location.z-1.262)<.001)
def mixing(t):return V((1.84+.124*cos(6*pi*t),-5.57+.12*sin(6*pi*t),1.402+.019*cos(6*pi*t)))
for t in times:
 p=mixing(t);q=V((1.84,-5.57,1.099))+(p-V((1.84,-5.57,1.402)))*.52
 move(spoon,t,(p+q)/2);rot(spoon,t,(p-q).to_track_quat('Z','Y').to_euler())
actor(0,1.96,-4.798,action='mix',left=mixing,right=lambda t:(2.046,-5.44,1.126))
actor(1,2.98,-4.757,-.31,action='laugh')
finish()
shot(5,'The last cherry',(3.84,-6.98,1.718),(3.25,-5.25,1.301),41)
cherry=next(o for o in b.data.collections['Baking together'].objects if abs(o.location.z-1.254)<.001)
move(cherry,-1,cherry.location.copy())
move(cherry,-.01,cherry.location.copy())
def fruit(t):
 q=smooth(t*1.68)
 return (3.36+.19*q,-5.11-.46*q,1.375+.109*sin(pi*q)-.121*q)
for t in times:move(cherry,t,fruit(t))
actor(1,3.272,-4.82,action='mix',right=lambda t:V(fruit(t))+V((0,.025,.07))+V((-.13,.365,.088))*smooth(3*t-1.92))
actor(0,2.31,-4.78,.314,action='laugh')
finish()
def couch(chat=False):
 for i,y in enumerate((-1.43,-.54)):
  actor(i,-3.201,y,pi/2+(.39 if i==0 else -.39)*chat,'sofa','talk' if chat else 'laugh')
  X(T if i==0 else rose,-2.869,y,.687,.663,.739,.213,.099)
  for k in range(3):X(C,-2.712+k*.049,y,.794,.016,.564,.005)
  X(T if i==0 else rose,-2.59,y,.478,.127,.714,.556,.062)
shot(6,'Just one more movie',(-.52,-2.54,1.53),(-2.79,-.81,1.011),32)
couch()
# A tiny original snowman film staged on the screen with shallow relief meshes.
tvshot=cam('06B • Snow day',(-3.615,-1.008,1.494),(-.1,-1.22,1.061),46)
s.timeline_markers.new('Snow day',frame=start+90).camera=tvshot
ice=mat('Screen snow',(.61,.81,1),1.42)
X(night,-.101,-1.24,1.12,.011,1.46,.804)
X(ice,-.116,-1.24,.784,.012,1.455,.111)
ball(ice,-.123,-1.675,1.379,.013,.161,.161)
for j in range(4):
 y=-.72-.334*j
 for i in range(3):
  X(P,-.129,y,.933+.092*i,.019,.27-i*.048,.213,0,3)
for i in range(35):
 flake=ball(ice,-.234,U(-1.896,-.574),1,.01,.012,.012)
 a=U(.89,1.51)
 for t in times:move(flake,t,(-.234,flake.location.y,a-.19*t))
for y in (-1.24,):
 ball(ice,-.165,y,.963,.064,.291,.286)
 ball(ice,-.161,y,1.173,.066,.207,.207)
 for j in (-1,1):
  ball(K,-.197,y+j*.036,1.192,.017,.024,.024)
  X(R,-.159,y,1.08,.086,.216,.048)
  arm=empty('Snowman twig',(-.174,y+j*.101,1.014))
  parent(X(H,0,j*.091,0,.018,.184,.021),arm)
  for t in times:rot(arm,t,(j*(.54+.431*sin(6*pi*t)),0,0))
 ball(J,-.205,y,1.156,.02,.043,.034)
 X(K,-.175,y,1.304,.097,.146,.098)
 X(K,-.175,y,1.265,.11,.246,.024)
tv=light(-1.12,-1,1.3,19,.84,(.32,.6,1))
for t in times:key(tv.data,'energy',t,23+10*sin(12*t))
finish()
shot(7,'Still awake',(-1.58,-.14,1.427),(-3.16,-1.058,1.09),39)
couch(True)
finish()
shot(8,'A place for everyone',(2.41,-2.886,1.74),(2.34,-.39,1.1),23)
for i in range(6):
 j=(-1 if i%2==0 else 1)
 actor([0,1,3,2,4,5][i],2.36+j*.918,-1.5+.8*(i//2),-j*pi/2,'sit','talk',z=.115 if i>3 else 0)
finish()
shot(9,'All aboard',(-.448,-1.294,.928),(-1.72,.607,.44),33)
train=empty('Roll')
for o in list(b.data.collections['Toy train'].objects):parent(o,train)
def slide(t):return .238*sin(t*2*pi)
for t in times:move(train,t,(slide(t),0,0))
actor(4,-1.69,.758,0,'floor','play',right=lambda t:(-1.75+slide(t),.295,.36))
actor(5,-.885,.937,-.45,'floor','laugh')
finish()
shot(10,'For you',(-1.13,-2.13,1.41),(-1.63,.825,1.18),36)
gift=empty('Pass the parcel')
for o in list(b.data.collections['Present 02'].objects):parent(o,gift)
origin=gift.children[0].location.copy()
def parcel(t):return V((-1.96+.64*smooth(t),.89,.982+.116*sin(pi*t)))
move(gift,-.01,(0,0,0))
for t in times:move(gift,t,parcel(t)-origin)
for i,x in enumerate((-2.264,-1.006)):
 def hand(t,j,i=i):
  q=1-smooth(3*t-.27) if i else smooth(3*t-1.72)
  return parcel(t)+V(((1 if i else -1)*(.144+.36*q),j*.085,-.028-.13*q))
 actor(i,x,.89,(1 if not i else -1)*pi/2,action='smile',left=lambda t:hand(t,-1),right=lambda t:hand(t,1))
finish()
shot(11,'Carols by the piano',(-.968,-1.089,1.74),(.618,1.288,1.178),30)
actor(2,.94,1.447,pi,'sit','play',left=lambda t:(1.147+.078*sin(t*13),2,.837+.016*sin(t*44)),right=lambda t:(.741+.072*cos(t*11),2,.855+.02*cos(t*37)))
for i,x in enumerate((-.279,.274,1.721)):
 y=1.019 if i<2 else 1.192
 actor(i if i<2 else 3,x,y,0,action='sing')
 for j in (-1,1):
  X(R,x+j*.084,y-.328,1.196,.17,.025,.231).rotation_euler.z=.205*j
  X(C,x+j*.084,y-.314,1.203,.161,.014,.219).rotation_euler.z=.205*j
finish()
shot(12,'The light of Bethlehem',(0,6.79,1.17),(0,10,1.2),49)
# A backlit paper theatre, using the figures from the family creche.
paper=mat('Parchment',(1,.78,.478))
nodes=paper.node_tree
trans=nodes.nodes.new('ShaderNodeBsdfTranslucent');trans.inputs[0].default_value=(1,.62,.272,1)
nodes.links.new(trans.outputs[0],nodes.nodes['Material Output'].inputs[0])
X(paper,0,10,1.2,3,.005,1.84,0)
# Single plane for transmitted shadows
sheet=col.objects[-1]
sheet.scale.z=0
sheet.hide_render=True
col.objects.unlink(sheet)
q=b.data.meshes.new('Paper');q.from_pydata([(-1.5,0,-.92),(1.5,0,-.92),(1.5,0,.92),(-1.5,0,.92)],[],[(0,1,2,3)]);q.materials.append(paper);obj('Paper',q,(0,10,1.2))
for o in list(b.data.collections['Bethlehem'].objects):
 x,y,z=o.location
 if o.type=='MESH' and z>.771 and abs(x-3.19)<.601 and y<2.5:
  new=o.copy();col.objects.link(new);new.location=(x-3.19,10.195+(y-2.23)*.36,z-.076)
for j in (-1,1):
 X(H,j*.389,10.175,1.715,.923,.074,.064).rotation_euler.y=.385*j
 X(H,j*.78,10.175,1.134,.064,.077,.904)
 for i in range(3):
  x=j*(.848+.083*i);cyl(C,x,9.69,.716,.077,.325-.076*i);ball(A,x,9.69,.919-.038*i,.033,.033,.089)
X(H,0,10.149,.537,2.68,.1,.293)
star=line(A,[(.113*sin(i*pi/4)*(.3 if i%2 else 1),9.973,1.601+.169*cos(i*pi/4)*(.3 if i%2 else 1)) for i in range(9)],.009)
source=light(0,11.71,1.194,250,.044,(1,.614,.274))
for t in times:
 move(source,t,(.235*cos(pi*t),11.71,1.18+.049*sin(2*pi*t)))
 key(source.data,'energy',t,88+261*smooth(2*t))
finish()
shot(13,'A quiet prayer',(-1.18,-7.94,1.515),(-2.737,-5.514,1.309),38)
light(-2.63,-6.64,2.08,65,.69)
for i,x in enumerate((-3.457,-2.079)):actor(i,x,-5.516,0,'sofa','pray',z=.183)
finish()
shot(14,'Gratitude',(2.75,-2.187,1.714),(2.315,-1.245,.833),49)
# Overhead notebook on the cleared corner of the kitchen island, facing the writer.
c=s.timeline_markers['Gratitude'].camera
c.location=(2.952,-6.087,2.246);c.rotation_euler=(V((2.552,-5.806,.978))-c.location).to_track_quat('-Z','Y').to_euler()
X(H,2.578,-5.806,1.023,.746,.52,.043)
for j in (-1,1):
 X(C,2.578+j*.182,-5.806,1.057,.355,.49,.035)
 for i in range(8):X(J,2.578+j*.182,-5.972+i*.044,1.076,.298,.001,.001)
text3('Grateful for', (2.393,-5.642,1.079),.048,ink)
text3('time together',(2.394,-5.733,1.079),.042,ink)
text3('faith & family',(2.394,-5.82,1.079),.042,ink)
text3('2027',(2.764,-5.643,1.079),.07,ink)
def nib(t):return V((2.753+.097*sin(t*2*pi)**3,-5.857+.007*(13*cos(t*2*pi)-5*cos(4*pi*t)-2*cos(6*pi*t)-cos(8*pi*t)),1.082))
heart=line(rose,[nib(i/96) for i in range(97)],.004)
pen=cyl(ink,0,0,0,.014,.218);pen.rotation_euler.y=-.462
for t in times:
 key(heart.data,'bevel_factor_end',t,t)
 move(pen,t,nib(t)+V((-.049,0,.097)))
actor(0,2.48,-6.402,pi,action='write',left=lambda t:nib(t)+V((-.04,-.021,.088)))
finish()
shot(15,'Midnight 2027',(-.932,-5.069,1.157),(-.638,-3.84,.84),51)
# A mantel clock beside the sisters' beds.
light(-.89,-4.31,1.21,9,.241)
for m,d,y in [(G,.362,-3.918),(C,.319,-3.951)]:
 cyl(m,-.681,y,.855,d,.055).rotation_euler.x=pi/2
for i in range(12):
 a=i*pi/6;X(H,-.681+.132*sin(a),-3.983,.855+.132*cos(a),.009,.006,.027).rotation_euler.y=a
for i in range(2):
 pivot=empty('Clock hand',(-.681,-3.991-i*.005,.855))
 parent(X(ink if i else R,0,0,.047+i*.013,.012,.006,.097+i*.023),pivot)
 for t in times:rot(pivot,t,(0,-(.014 if i==0 else .185)*(1-smooth(t*1.23)),0))
text3('2027',(-.681,-4,.797),.046,H,pi/2)
X(W,-.681,-3.913,.666,.299,.119,.053)
finish()
for o in b.data.collections['Movie night'].objects:
 if o.location.z>1:
  for f,h in [(1800,False),(1801,True),(1981,False)]:
   o.hide_render=h;o.keyframe_insert('hide_render',frame=f)
   o.hide_viewport=h;o.keyframe_insert('hide_viewport',frame=f)
s.frame_set(1)
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(base/'Moments.blend'),compress=True)
