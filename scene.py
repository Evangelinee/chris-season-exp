import bpy as b,bmesh,random,os,sys
from math import *
from mathutils import Vector as V
random.seed(2027)
U=random.uniform
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=12
s.cycles.max_bounces=4
s.cycles.use_denoising=False
s.render.resolution_x=1600
s.render.resolution_y=900
s.render.fps=30
s.world=b.data.worlds.new('Dusk')
s.world.color=(.035,.06,.14)
s.view_settings.look='AgX - Medium High Contrast'
def mat(name,c,e=0,tex=None):
 m=b.data.materials.new(name);m.use_nodes=True
 t=m.node_tree;p=t.nodes.get('Principled BSDF').inputs
 p['Base Color'].default_value=(*c,1);p['Emission Color'].default_value=(*c,1);p['Emission Strength'].default_value=e
 if tex:
  a=t.nodes.new('ShaderNodeTexImage');a.image=b.data.images.load(os.path.join(os.path.dirname(__file__),tex+'.jpg'));a.projection='BOX'
  t.links.new(t.nodes.new('ShaderNodeTexCoord').outputs['Object'],a.inputs[0])
  t.links.new(a.outputs[0],p['Base Color'])
  d=t.nodes.new('ShaderNodeBump');d.inputs['Distance'].default_value=.006
  t.links.new(a.outputs[0],d.inputs['Height']);t.links.new(d.outputs[0],p['Normal'])
 if name=='Brass':p['Metallic'].default_value=.83;p['Roughness'].default_value=.24
 return m
W,F,B,L=[mat(n,(1,1,1),tex=n) for n in ('wood_table_001','wood_floor_deck','red_brick','fabric_leather_02')]
C=mat('Ivory',(.84,.74,.54));G=mat('Brass',(.9,.46,.095));R=mat('Berry',(.43,.014,.023));P=mat('Fir',(.018,.115,.066));T=mat('Juniper',(.046,.19,.15));K=mat('Ebony',(.013,.009,.008));A=mat('Amber',(1,.42,.07),12);D=mat('Twilight',(.035,.13,.4),1.3);N=mat('Snow',(.79,.87,1));H=mat('Walnut',(.14,.047,.021));J=mat('Oat',(.57,.29,.095))
def group(n):
 global col
 col=b.data.collections.new(n);s.collection.children.link(col)
def obj(n,d,p):
 o=b.data.objects.new(n,d);col.objects.link(o);o.location=p;return o
def shape(m,x,y,z,w,h,d,r=.008,k=0):
 a=bmesh.new()
 if k==0:bmesh.ops.create_cube(a,size=1)
 elif k==1:bmesh.ops.create_uvsphere(a,u_segments=16,v_segments=10,radius=.5)
 else:bmesh.ops.create_cone(a,segments=32,radius1=.5,radius2=.5 if k==2 else .27,depth=1,cap_ends=True)
 bmesh.ops.scale(a,vec=(w,h,d),verts=list(a.verts))
 q=b.data.meshes.new(m.name);a.to_mesh(q);a.free();q.materials.append(m)
 o=obj(col.name,q,(x,y,z))
 if k==1:
  for f in q.polygons:f.use_smooth=True
 elif r:
  v=o.modifiers.new('Soft edge','BEVEL');v.width=r;v.segments=4;v.harden_normals=True
 return o
X=shape
def ball(m,x,y,z,w,h=None,d=None):return X(m,x,y,z,w,h or w,d or w,0,1)
def cyl(m,x,y,z,w,d):return X(m,x,y,z,w,w,d,.003,2)
def line(m,pts,r):
 a=b.data.curves.new('Trim','CURVE');a.dimensions='3D';a.bevel_depth=r;a.bevel_resolution=2
 l=a.splines.new('POLY');l.points.add(len(pts)-1)
 for p,v in zip(l.points,pts):p.co=(*v,1)
 a.materials.append(m);return obj(col.name,a,(0,0,0))
def light(x,y,z,p,size,c=(1,.53,.23),area=False):
 a=b.data.lights.new('Light','AREA' if area else 'POINT');a.energy=p;a.color=c
 if area:a.size=size
 else:a.shadow_soft_size=size
 return obj('Light',a,(x,y,z))
group('House')
X(H,0,0,-.18,9.2,6.2,.3,.04)
for i in range(30):X(F,0,i*.2-2.9,-.02,9,.199,.04,.002)
X(T,0,3.07,1.55,9.2,.14,3.1)
X(T,-4.57,0,1.55,.14,6,3.1)
for z in (.1,1,3.03):
 X(C,0,2.95,z,9,.09,.12);X(C,-4.46,0,z,.09,6,.12)
for i in range(25):X(P,-4.32+.36*i,2.96,.54,.341,.06,.8)
for x in (-3.22,.85,3.24):
 X(D,x,2.89,1.81,1.52,.04,1.6)
 for i in range(48):ball(N,x+U(-.73,.73),2.86,U(1.06,2.56),U(.008,.027))
 for i in (-1,0,1):
  X(C,x+i*.76,2.83,1.81,.058,.11,1.7)
  X(C,x,2.83,1.81+i*.8,1.62,.11,.065)
 X(W,x,2.77,.97,1.8,.29,.08)
 for j in (-1,1):
  for i in range(6):X(R,x+j*(.74+i*.056),2.72+.04*cos(i*3),1.54,.09,.11,2.55,.044)
group('Hearth')
x=-1.2
X(K,x,2.69,.55,1.55,.49,1.1)
for u in (-1,1):X(B,x+u*.76,2.57,.55,.42,.8,1.1)
X(B,x,2.57,1.14,1.94,.8,.42)
X(B,x,2.81,2.2,1.94,.36,1.7)
X(W,x,2.51,1.36,2.14,.95,.13)
X(B,x,2.26,.075,2.1,1.31,.15)
ember=mat('Cinders',(1,.085,.004),4)
for i in range(24):
 xx=x+U(-.44,.44);h=U(.095,.42);delta=U(-.11,.11)
 points=[];faces=[]
 for j,r in enumerate((.054,.065,.032,.024,.001)):
  for k in range(10):
   a=k*pi/5;points.append((xx+delta*j/4+.025*sin(j*2)+r*cos(a),2.24+i*.004+r*sin(a),.29+j*h/4))
   n=10*j+k;v=10*j+(k+1)%10
   if j:faces.append((n-10,v-10,v,n))
 q=b.data.meshes.new('Flame');q.from_pydata(points,[],faces);q.materials.append(ember if i%3 else A);obj('Flame',q,(0,0,0))
for i in range(3):
 yy=-1.55+i*1.18
 X(G,-4.42,yy,1.91,.068,.92,1.26)
 X(C,-4.38,yy,1.91,.03,.85,1.18)
 X(P,-4.36,yy,1.91,.024,.71,1.04)
 ball(J,-4.33,yy+.12,2.17,.025,.21,.21)
 for j in range(3):
  ball([T,C,H][j],-4.31+.02*j,yy,1.61-j*.075,.022,.71,.38-.075*j).rotation_euler.x=.21*(-1)**j
for i in range(3):cyl(H,x,2.09+i*.085,.22+i*.066,.14,.93).rotation_euler.y=1.56
light(x,1.99,.48,85,.36,(1,.21,.035))
for i in range(90):
 a=i*2.4
 ball([P,T,P,R,G][i%5 if i%4==0 else 0],x+.45*cos(a),2.54,2.23+.45*sin(a),U(.085,.21))
for u in (-1,1):
 for i in range(3):
  h=.14+.07*i;xx=x+u*(.69+.12*i)
  cyl(C,xx,2.38,1.43+h/2,.085,h);ball(A,xx,2.38,1.47+h,.03,.03,.075)
 xx=x+u*.7
 X(R,xx,1.99,1.06,.18,.09,.48,.044);X(C,xx,1.98,1.27,.22,.11,.11,.03);ball(R,xx+.07,1.98,.85,.29,.11,.16)
def fir(x,y,z,h,snow=False):
 cyl(H,x,y,z+h*.4,.12,h*.8)
 verts=[];faces=[]
 for i in range(270):
  t=i/270;a=i*2.4;r=(1-t)*h*.33*U(.7,1.07)
  o=V((x,y,z+h*(.32+.68*t)));u=V((cos(a),sin(a),-.4));v=V((-sin(a),cos(a),0))
  for j in range(12):
   p=o+u*r*j/12
   for k in (-1,1):
    w=u*.18+v*k*(.28-.016*j)+V((0,0,U(-.08,.16)))
    for l in range(4):
     q=p+w*r*l/4
     for sign in (-1,1):
      n=len(verts);verts.extend([q,q+u*.03,q+w*r*.32+V((0,0,.042))+u*sign*.047]);faces.append((n,n+1,n+2))
 mesh=b.data.meshes.new('Spruce');mesh.from_pydata(verts,[],faces);mesh.materials.append(P);mesh.materials.append(N if snow else T)
 for f in mesh.polygons:f.material_index=int(random.random()<.26)
 obj('Spruce',mesh,(0,0,0))
group('Christmas spruce')
x,y=-3.22,1.45
fir(x,y,0,2.66)
pts=[]
for i in range(230):
 t=i/230;a=t*42;r=.86*(1-t)+.055
 p=(x+r*cos(a),y+r*sin(a),.55+t*2.04+.044*sin(5*a));pts.append(p)
 ball(A,*p,.032)
 if i%4==0:ball(random.choice([G,R,C]),*V(p)-V((0,0,.09)),.099)
 if i%28==0:light(*p,4,.09)
line(G,pts,.006)
line(A,[(x+.18*sin(i*4*pi/5),y,2.73+.18*cos(i*4*pi/5)) for i in range(6)],.016)
for i in range(10):
 group('Present %02d'%i)
 a=i*.54-3;r=.81 if i<7 else .43
 xx=x+r*cos(a);yy=y+r*sin(a);h=U(.18,.43);w=U(.24,.39);m=[R,C,T][i%3]
 X(m,xx,yy,h/2,w,w,h);X(m,xx,yy,h-.025,w+.018,w+.018,.06)
 X(G,xx,yy,h/2,.045,w+.023,h+.018);X(G,xx,yy,h/2,w+.023,.045,h+.018)
 for j in (-1,1):ball(G,xx+j*.045,yy,h+.041,.115,.04,.054).rotation_euler.y=-j*.45
group('Reading nook')
for i,m in enumerate([R,C,R,G,R]):
 X(m,-1.54,-.62,.006+i*.004,4.4-i*.12,3.46-i*.12,.009)
for j in (-1,1):
 for i in range(38):X(J,-3.48+i*.105,-.62+j*1.55,.032,.063,.063,.005).rotation_euler.z=.78
X(L,-3.35,-.87,.26,1,2.56,.33,.12)
for j in (-1,1):X(L,-3.35,-.87+j*1.22,.49,1.04,.22,.56,.109)
for i in range(3):
 yy=-1.6+i*.73
 X(L,-3.28,yy,.46,.84,.72,.2,.099)
 X(L,-3.77,yy,.71,.28,.735,.82,.135).rotation_euler.y=-.13
 X([T,C,R][i],-3.51,yy,.78,.21,.54,.53,.102).rotation_euler=(.2*i,.22,0)
def table(x,y,w,d,h,m):
 X(m,x,y,h-.04,w,d,.08,.027)
 for i in (-1,1):
  for j in (-1,1):X(W,x+i*(w/2-.056),y+j*(d/2-.056),(h-.08)/2,.064,.064,h-.08)
def mug(x,y,z,m):
 cyl(m,x,y,z+.065,.124,.13);cyl(H,x,y,z+.131,.11,.004)
 line(m,[(x+.06+.048*sin(i*pi/16),y,z+.068+.044*cos(i*pi/16)) for i in range(17)],.011)
 for j in range(3):cyl(C,x+.027*cos(j*2),y+.027*sin(j*2),z+.14,.022,.018)
table(-1.71,-.85,.96,1.56,.45,W)
for j in (-1,1):mug(-1.89,-.85+j*.47,.45,C if j==1 else T)
cyl(C,-1.68,-.85,.467,.36,.03)
for i in range(6):
 a=i*pi/3;xx=-1.68+.102*cos(a);yy=-.85+.102*sin(a)
 cyl(J,xx,yy,.495,.096,.026)
 for j in range(4):ball(H,xx+U(-.026,.026),yy+U(-.026,.026),.508,.012)
group('Toy train')
for i,m in enumerate([R,T,J]):
 xx=-2.1+i*.42;X(m,xx,.29,.122,.37,.2,.13);X(m,xx-.07,.29,.255,.175,.195,.14)
 for j in (-1,1):
  for k in (-1,1):cyl(K,xx+.115*j,.29+k*.106,.083,.123,.035).rotation_euler.x=pi/2
cyl(G,-1.15,.29,.262,.08,.145)
group('Piano')
X(H,.94,2.39,.65,1.57,.47,1.3,.035)
for z in (.15,.73,1.3):X(W,.94,2.33,z,1.64,.64,.07)
for i in range(52):
 xx=.226+.028*i;X(C,xx,2.055,.782,.026,.23,.036,.002)
 if i%7 not in (1,4) and i<51:X(K,xx+.014,2.106,.81,.016,.13,.035,.002)
for j in (-1,1):
 X(W,.94+j*.74,2.045,.35,.084,.084,.7);X(C,.94+j*.12,2.127,1.01,.237,.025,.31).rotation_euler.x=-.15
table(.94,1.48,.84,.38,.53,K)
group('Supper')
table(2.36,-.7,1.38,2.45,.79,W)
X(R,2.36,-.7,.799,.43,2.46,.014)
for i in (-1,1):
 for j in (-1,0,1):
  xx=2.36+i*.91;yy=-.7+j*.8
  table(xx,yy,.48,.48,.46,T)
  for k in range(5):X(W,xx+i*.22,yy-.19+k*.095,.73,.04,.036,.61)
  X(W,xx+i*.22,yy,1,.064,.5,.12)
  xx=2.36+i*.449
  cyl(G,xx,yy,.802,.365,.016);cyl(C,xx,yy,.82,.329,.025)
  X(T,xx,yy,.842,.1,.233,.019)
  mug(xx,yy+.269,.79,C)
for j in range(3):
 yy=-1.12+j*.42
 cyl(G,2.36,yy,.91,.067,.21);cyl(C,2.36,yy,1.13,.046,.26);ball(A,2.36,yy,1.3,.034,.034,.079)
for xx,yy,h in [(2.36,-.7,2.18),(-3.98,-2.52,1.57)]:
 cyl(G,xx,yy,(h+3.1)/2 if xx>0 else h/2,.025,3.1-h if xx>0 else h)
 X(mat('Silk',(1,.59,.24),1.4),xx,yy,h,.62,.62,.39,.009,3)
 light(xx,yy,h-.26,90,.28)
cyl(G,-3.98,-2.52,.03,.39,.06)
group('Arrival')
X(N,6.31,0,-.31,3.62,6.2,.21,.065)
stone=mat("Stone",(.14,.16,.19))
for i in range(6):
 for j in range(10):X(stone,5.03+i*.48,-2.79+j*.62,-.19,.474,.615,.054)
X(T,4.55,1.6,1.53,.16,2.93,3.06)
X(C,4.66,1.14,1.16,.11,1.38,2.32)
X(R,4.73,1.14,1.1,.09,1.17,2.2)
for yy in (.89,1.39):
 for z in (.55,1.57):X(H if z<1 else D,4.79,yy,z,.05,.41,.86)
ball(G,4.86,.73,1.07,.108)
X(W,4.94,1.14,-.08,.86,1.91,.16)
light(5.16,1.14,2.32,78,.22);ball(A,4.87,1.14,2.54,.18)
fir(7.32,2.15,-.16,2.95,True)
for i in range(35):ball(N,7.87,U(-3,2.8),-.21,.51,.69,U(.25,.64))
for xx,yy,h,m in [(5.68,.31,.72,T),(6.24,.15,.55,R)]:
 X(m,xx,yy,h/2-.11,.52,.29,h,.07)
 for j in (-1,1):
  X(H,xx+j*.16,yy,h/2-.11,.045,.3,h+.008)
  ball(K,xx+j*.16,yy,-.113,.1)
  cyl(G,xx+j*.09,yy,h+.05,.019,.34)
 X(K,xx,yy,h+.21,.21,.04,.042)
group('Studio')
group('Movie night')
screen=mat('Smoked glass',(.008,.016,.029))
X(W,-.08,-1.24,.29,.41,1.68,.56)
X(K,-.08,-1.24,.645,.29,.49,.14)
X(K,-.04,-1.24,1.12,.088,1.54,.89)
X(screen,-.089,-1.24,1.12,.013,1.489,.836)
X(K,-1.4,-1.32,.469,.062,.194,.03).rotation_euler.z=.35
X(R,-1.4,-.53,.527,.139,.139,.15,.012,3).rotation_euler.x=pi
for i in range(36):ball(C,-1.4+U(-.067,.067),-.53+U(-.063,.063),.603+U(0,.029),.033)
group('Christmas dinner')
for yy in (-1.58,-.7,.17):
 ball(C,2.36,yy,.84,.39,.477,.073)
 for i in range(14):
  a=i*pi/7
  ball([J,P,R][i%3],2.36+.143*cos(a),yy+.178*sin(a),.898,.068,.068,.054)
 ball(H if yy<0 else J,2.36,yy,.943,.253,.31,.166)
 for j in (-1,1):ball(J,2.36+.093*j,yy-.109,.933,.105,.16,.093)
group('New wing')
X(H,0,-5.4,-.18,9.2,4.6,.3)
for i in range(23):X(F,0,-3.1-i*.2,-.02,9,.199,.04,.002)
X(T,-4.57,-5.35,1.55,.14,4.7,3.1)
for x,w in [(-2.89,3.22),(0,.38),(3.15,2.7)]:
 X(T,x,-3,1.55,w,.14,3.1)
 X(C,x,-3,3.05,w,.2,.11)
for x,w in [(-.73,1.12),(.99,1.64)]:X(T,x,-3,2.69,w,.14,.82)
X(T,0,-4.6,1.55,.12,3.2,3.1)
X(C,0,-4.6,3.05,.18,3.2,.1)
group('Sisters room')
night=mat('Midnight',(.009,.028,.15),.9)
X(night,-2.92,-3.1,1.97,2.47,.055,1.61)
for i in range(130):ball(N,-2.92+U(-1.2,1.2),-3.14,U(1.2,2.73),U(.006,.021))
ball(mat('Moon',(.76,.85,1),3),-2.43,-3.15,2.39,.286,.028,.286)
for i in (-1,0,1):
 X(C,-2.92+i*1.23,-3.17,1.97,.068,.12,1.67)
 X(C,-2.92,-3.17,1.97+.81*i,2.55,.12,.068)
pts=[(-4.36+i*.05,-3.28,2.98-.21*abs(sin(i*pi/26))) for i in range(84)]
line(H,pts,.007)
for p in pts[::2]:ball(A,*p,.034)
for x in (-3.57,-1.86):
 X(W,x,-4.54,.23,1.36,2.38,.42,.08)
 X(W,x,-3.38,.63,1.39,.112,1.07,.046)
 X(C,x,-4.54,.52,1.35,2.28,.26,.113)
 X(C,x,-3.86,.787,1.03,.66,.245,.117).rotation_euler.z=U(-.13,.13)
 m=T if x<-3 else R
 X(m,x,-4.98,.698,1.43,1.63,.221,.108)
 for i in range(8):X(C,x,-5.43+i*.05,.806,1.27,.018,.009)
 X(C,x,-4.31,.792,1.36,.31,.156,.075).rotation_euler.z=.053
table(-.65,-3.83,.63,.77,.64,W)
cyl(G,-.65,-3.74,.88,.034,.49)
X(C,-.65,-3.74,1.16,.394,.394,.32,.01,3)
light(-.65,-3.74,.999,39,.14)
X(R,-.63,-4,.665,.29,.19,.04).rotation_euler.z=.12
light(-2.72,-4.4,3.12,153,2,(1,.62,.4),True)
light(-2.7,-3.55,2.28,44,.44,(.22,.38,1))
group('Baking together')
for i in range(4):
 x=2.13+i*.66
 X(P,x,-3.51,.45,.65,.81,.9)
 X(T,x,-3.934,.45,.59,.048,.807)
 X(G,x,-3.98,.768,.27,.043,.035)
 X(C,x,-3.39,2.19,.65,.57,1.03)
 X(W,x,-3.686,2.19,.58,.04,.947)
 ball(G,x+.17,-3.74,1.89,.062)
X(C,3.12,-3.52,.928,2.71,.94,.072)
X(K,3.45,-3.98,.487,.62,.06,.728)
X(screen,3.45,-4.023,.418,.54,.03,.456)
X(G,3.45,-4.07,.701,.56,.057,.04)
for i in range(4):
 cyl(G,3.23+i*.145,-4.04,.799,.066,.043).rotation_euler.x=pi/2
 cyl(K,3.29+i%2*.317,-3.69+i//2*.31,.969,.25,.02)
for i in range(3):
 x=2.06+i*.26;h=.42-.067*i
 cyl([C,J,H][i],x,-3.4,.968+h/2,.213,h);cyl(W,x,-3.4,.98+h,.228,.044)
table(2.58,-5.61,2.51,1.21,.91,W)
for x in (1.61,3.59):
 X(T,x,-5.61,.425,.4,1.07,.82)
X(K,2.58,-5.84,.927,.73,.52,.029)
for i in range(12):
 x=2.32+i%4*.17;y=-6+i//4*.16
 cyl(J,x,y,.964,.121,.039)
 for j in range(6):ball(H,x+U(-.034,.034),y+U(-.034,.034),.984,.014)
cyl(C,3.36,-5.57,.93,.638,.039)
for i in range(3):
 cyl(H,3.36,-5.57,.996+i*.089,.483,.09);cyl(C,3.36,-5.57,1.04+i*.089,.5,.025)
for i in range(12):ball(R,3.36+.19*cos(i*pi/6),-5.57+.19*sin(i*pi/6),1.254,.074)
ball(T,1.84,-5.57,1.044,.454,.454,.33)
cyl(C,1.84,-5.57,1.135,.398,.023)
cyl(W,1.93,-5.57,1.262,.031,.4).rotation_euler.y=.52
for x in (1.62,1.89):mug(x,-5.98,.91,C)
for i in range(3):ball(C,2.22+i*.096,-5.27,.955,.078,.081,.104)
cyl(W,2.77,-5.28,.965,.102,.56).rotation_euler.y=pi/2
light(2.54,-5.29,3.14,205,2,(1,.66,.39),True)
group('Bethlehem')
table(3.19,2.28,1.92,.78,.75,W)
X(H,3.19,2.6,1.43,1.36,.079,1.37)
for j in (-1,1):
 X(W,3.19+j*.64,2.31,1.31,.088,.52,1.14)
 X(W,3.19+j*.368,2.31,1.99,.86,.69,.087).rotation_euler.y=.41*j
 for i in range(3):
  x=3.19+j*(.74+i*.085);h=.36-.087*i
  cyl(C,x,2.11,.75+h/2,.078,h)
  ball(A,x,2.11,.8+h,.033,.033,.079)
 light(3.19+j*.77,2,1.16,13,.112)
 x=3.19+j*.367;h=.596+j*.079
 X(T if j<0 else J,x,2.34,.75+h/2,.363,.332,h,.021,3)
 ball(W,x,2.34,.85+h,.238)
 ball(J,x-j*.028,2.265,.84+h,.19)
 line(G,[(x+.15*cos(i*pi/20),2.38,.89+h+.15*sin(i*pi/20)) for i in range(41)],.012)
 X(W,3.19+j*.101,2.09,.872,.056,.29,.309).rotation_euler.y=j*.74
X(J,3.19,2.09,.993,.46,.324,.086)
ball(C,3.22,2.09,1.087,.32,.19,.155);ball(J,3.04,2.09,1.126,.151)
line(A,[(3.19+(.146 if i%2==0 else .04)*sin(i*pi/4),2.39,1.829+(.218 if i%2==0 else .043)*cos(i*pi/4)) for i in range(9)],.012)
group('Family estate car')
X(N,6.31,-5.4,-.31,3.62,4.6,.21)
for i in range(6):
 for j in range(7):X(stone,5.03+i*.48,-3.41-j*.62,-.19,.474,.615,.054)
x,y=6.21,-4.25
X(P,x,y,.476,1.87,4.44,.717,.285)
X(screen,x,y+.22,.997,1.709,3.22,.876,.394)
X(P,x,y+.28,1.386,1.546,2.71,.167,.082)
X(P,x,y-1.412,.823,1.823,1.451,.24,.114)
X(K,x,y-2.216,.493,1,.03,.299)
for j in (-1,1):
 xx=x+j*.89
 for u in (-1,1):
  for m,r,d in [(K,.695,.237),(stone,.466,.25),(G,.167,.26)]:
   cyl(m,xx,y+u*1.398,.189,r,d).rotation_euler.y=pi/2
  X(G,xx,y+.22+u*.57,.761,.042,.2,.04)
 X(P,x+j*.847,y+.2,1.05,.075,.096,.694)
 X(P,x+j*.62,y+.27,1.496,.052,2.38,.076)
 ball(P,x+j*.97,y-.836,.952,.23,.158,.136)
 X(C,x+j*.632,y-2.19,.621,.43,.105,.164,.047)
 X(R,x+j*.646,y+2.19,.621,.41,.086,.144,.042)
light(6,-4,4,400,3,(.42,.58,1),True)
light(-1,0,3.45,325,4,(1,.58,.32),True)
light(2,1,3.5,170,3,(1,.68,.41),True)
light(5,-2,6,660,5,(.38,.56,1),True)
light(-3,-3,3.4,110,3,(.53,.68,1),True)
def cam(name,p,t,f):
 a=b.data.cameras.new(name);o=obj(name,a,p);o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();a.lens=f;return o
wide=cam('Homecoming',(10,-23,19),(1.63,-2.26,.58),42)
close=cam('Fireside',(-1.12,-2.86,1.61),(-1.89,1.65,1.29),27)
kitchen=cam("Baking",(3.99,-8.37,2.22),(2.52,-5.14,1.18),35)
bed=cam("Midnight",(-1.1,-9.23,2.27),(-2.47,-4.05,1.51),32)
stable=cam("Bethlehem",(3.53,.17,1.43),(3.19,2.27,1.43),36)
dinner=cam("Supper",(1.04,-2.84,1.58),(2.62,-.28,1.06),25)
s.camera=wide
s.use_nodes=True
t=s.node_tree;t.nodes.clear()
a=t.nodes.new('CompositorNodeGlare');a.glare_type='FOG_GLOW';a.threshold=1.9;a.size=8;a.mix=-.68
t.links.new(t.nodes.new('CompositorNodeRLayers').outputs[0],a.inputs[0]);t.links.new(a.outputs[0],t.nodes.new('CompositorNodeComposite').inputs[0])
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Home.blend'),compress=True)
if '--draft' in sys.argv:s.cycles.samples=3;s.render.resolution_percentage=40
for o in (wide,close,kitchen,bed,stable,dinner):
 s.camera=o;s.render.filepath=os.path.abspath(o.name.split(".")[0]+".png");b.ops.render.render(write_still=True)
