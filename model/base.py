# Coordinates in metres, z up, product moves towards +x. Uses Blender's built-in mesh API.
import bpy, math, random
from math import sin, cos, pi, radians, sqrt, atan2
from mathutils import Vector, Matrix
project = 'EV04 - Final Assembly'
sc = bpy.data.scenes.get(project)
if sc is None:
    sc = bpy.data.scenes.new(project)
    sc['ev04'] = 1
if not sc.get('ev04'):
    raise ValueError('Existing scene has a conflicting name')
bpy.context.window.scene = sc

def rgb(h):
    c = [((int(h[i:i+2],16)/255 + .055) / 1.055)**2.4 for i in (0,2,4)]
    return (*c,1)
def finish(name, h, rough=.48, metal=0., alpha=1., light=0.):
    m = bpy.data.materials.get('EV_'+name)
    if m is None: m = bpy.data.materials.new('EV_'+name)
    m.use_nodes = True
    m.diffuse_color=(*rgb(h)[:3],alpha)
    shader=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    shader.inputs['Base Color'].default_value=rgb(h)
    shader.inputs['Metallic'].default_value=metal
    shader.inputs['Roughness'].default_value=rough
    shader.inputs['Alpha'].default_value=alpha
    if name in ('paint','robot','window','nappa'):
        amount,roughness={'paint':(.62,.15),'robot':(.28,.22),'window':(.38,.08),'nappa':(.075,.5)}[name]
        shader.inputs['Coat Weight'].default_value=amount
        shader.inputs['Coat Roughness'].default_value=roughness
    if light>0:
        shader.inputs['Emission Color'].default_value=rgb(h)
        shader.inputs['Emission Strength'].default_value=light
    return m
pal={}
def palette(items):
    for key,style in items.items(): pal[key] = finish(key,*style)
palette({
'paint':('087d9b',.235,.54), 'chrome':('cdd5df',.21,.83), 'satin':('a2b0bc',.36,.66),
'iron':('334050',.42,.5),'graphite':('1c2832',.38,.2),'tyre':('16191d',.83),'tread':('292c31',.68),
'black':('0c151b',.34,.12),'window':('142534',.15,.32,.84),'laminated':('9ec5d1',.2,.08,.19),
'ruby':('f93933',.22,.2,1,.55),'ice':('dbf8ff',.2,.03,1,1.7),
'leather':('e7dfce',.72),'armrest':('827662',.76),'screen':('11445d',.22,.2),
'amber':('ff771e',.36,.12),'blue':('137ec1',.37,.18),'cobalt':('064496',.35,.25),
'cell':('379bce',.34,.38),'red':('ce3322',.44,.08),'copper':('f88937',.25,.45),
'orange':('f56729',.37,.13),'robot':('ef4e28',.31,.29),'safety':('ffcc20',.44,.1),
'white':('edf0ef',.4,.09),'green':('03de8a',.32,0,1,.45),'dark':('15212c',.5,.22),
'navy':('213c59',.39,.22),'yellow':('ffbd0b',.38,.18),'lime':('b1d935',.5),
'concrete':('85878a',.72),'workzone':('78959e',.72),'epoxy':('575d64',.6),
'tarmac':('393e43',.81),'aisle':('109660',.7),'wall':('efeee5',.76),
'sky':('b4ccd3',.52,.08),'timber':('bd885b',.81),'carton':('ce9661',.77),
'skin':('ca8e6e',.74),'jade':('219c7c',.6),'fog':('abb9c3',.58,.23)})
verts=[]; faces=[]; slots=[]; smoothFlags=[]
objects=[]
def vertex(p):
    verts.append(tuple(p))
    return len(verts)-1
def face(ids,m,s=False,rev=False):
    faces.append(tuple(reversed(ids)) if rev else tuple(ids))
    slots.append(m);smoothFlags.append(s)
def surf(rows,m,loop=False,cap=False,s=True,rev=False):
    rings=[[vertex(v) for v in row] for row in rows]
    n=len(rings[0])
    for i in range(1,len(rings)):
        a,b=rings[i-1],rings[i]
        for j in range(n if loop else n-1):
            k=(j+1)%n
            face((a[j],a[k],b[k],b[j]),m,s,rev)
    if cap:
        face(rings[0],m,False,not rev)
        face(rings[-1],m,False,rev)
def frame(d):
    n = Vector(d).normalized()
    u = Vector((0,0,1)) if abs(n.z)<.96 else Vector((1,0,0))
    u = (u - n*u.dot(n)).normalized()
    return u,n.cross(u),n
def lathe(p,d,profile,m,n=16,s=True,cap=True):
    u,v,w=frame(d)
    q=Vector(p)
    dirs=[u*cos(2*pi*i/n)+v*sin(2*pi*i/n) for i in range(n)]
    surf([[q+w*t+e*r for e in dirs] for t,r in profile],m,True,cap,s)
def rod(a,b,r,m,n=10,r2=None):
    d=Vector(b)-Vector(a)
    if d.length>.00001:lathe(a,d,[(0,r),(d.length,r if r2 is None else r2)],m,n)
def cable(ps,r,m,n=8):
    for i in range(1,len(ps)): rod(ps[i-1],ps[i],r,m,n)
def ball(p,rad,m,n=12,k=8):
    a,b,c=rad
    x,y,z=p
    rows=[]
    for j in range(k+1):
        phi=(j/k-.5)*pi
        rows.append([(x+a*cos(phi)*cos(i*2*pi/n),y+b*cos(phi)*sin(i*2*pi/n),z+c*sin(phi)) for i in range(n)])
    surf(rows,m,True,False,True)
def rect(w,h,r,detail):
    if not r: return [(-w,-h),(w,-h),(w,h),(-w,h)]
    out=[]
    for k,(a,b) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        for i in range(detail+1):
            t=.5*pi*(k+i/detail)
            out.append((a*(w-r)+r*cos(t),b*(h-r)+r*sin(t)))
    return out
def box(p,size,m,r=0.,axis=2,rot=None,detail=2):
    # A rounded outline with a separate bevel band on each face.
    x,y,z=p; ids=[(axis+1)%3,(axis+2)%3,axis]
    w,h,d=[size[i]*.5 for i in ids]
    r=min(w*.97,h*.97,r)
    b=min(d*.6,r*.48)
    rings=[]
    for t,j in ([(-d,b),(-d+b,0),(d-b,0),(d,b)] if r else [(-d,0),(d,0)]):
        ring=[]
        for a,c in rect(w-j,h-j,r-j,detail):
            co=(a,c,t)
            xyz=co[-axis-1:]+co[:-axis-1]
            if rot is not None: xyz=rot@Vector(xyz)
            ring.append((x+xyz[0],y+xyz[1],z+xyz[2]))
        rings.append(ring)
    surf(rings,m,True,True,False)
def beam(a,b,w,h,m):
    u,v,n=frame(Vector(b)-Vector(a))
    surf([[Vector(p)+u*s*h*.5+v*t*w*.5 for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]] for p in (a,b)],m,True,True,False)
def prism(points,dy,y,m):
    surf([[(a,y+t,b) for a,b in points] for t in (dy/2,-dy/2)],m,True,True,False)
def group(name):
    key='04_'+name
    ob=bpy.data.objects.get(key)
    geom=bpy.data.meshes.new(key+'_mesh')
    geom.from_pydata(verts,[],faces)
    mats=list(dict.fromkeys(slots))
    for mat in mats: geom.materials.append(pal[mat])
    index={m:i for i,m in enumerate(mats)}
    geom.polygons.foreach_set('material_index',[index[m] for m in slots])
    geom.polygons.foreach_set('use_smooth',smoothFlags)
    geom.update()
    if ob is None:
        ob=bpy.data.objects.new(key,geom)
        sc.collection.objects.link(ob)
    else:
        if ob.get('ev04')!=1: raise ValueError('Conflicting object name')
        old=ob.data; ob.data=geom
        if old.users==0:bpy.data.meshes.remove(old)
    ob.location=(0,0,0)
    ob['ev04']=1
    objects.append(ob)
    verts.clear();faces.clear();slots.clear();smoothFlags.clear()
    return ob
def export_parts(file):
    for ob in sc.objects: ob.select_set(False)
    for ob in objects: ob.select_set(True)
    bpy.context.view_layer.objects.active=objects[0]
    bpy.context.view_layer.update()
    print(len(objects),'objects',sum(len(ob.data.vertices) for ob in objects),'vertices')
    print(bpy.ops.export_scene.gltf(filepath=BASE+'/assets/'+file+'.glb',use_active_scene=True,use_selection=True,export_animations=False,export_cameras=False,export_lights=False,check_existing=False))
