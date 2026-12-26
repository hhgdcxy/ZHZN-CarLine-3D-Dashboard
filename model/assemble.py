# Input: placements, signs and station titles from model/snapshot.mjs.
import bpy, math
from mathutils import Matrix,Vector
lib=bpy.data.scenes['EV04 - Final Assembly']
missing=sorted({key for g,key,h,m in placements if '04_'+key not in lib.objects})
if missing:raise ValueError('Missing model parts: '+str(missing))
sceneName='纯电总装车间 · 04'
twin=bpy.data.scenes.get(sceneName)
if twin is None:
    twin=bpy.data.scenes.new(sceneName)
    twin['ev04']=1
if not twin.get('ev04'):raise ValueError('Name conflict')
bpy.context.window.scene=twin
for ob in list(twin.objects):
    if ob.get('ev04')==1:bpy.data.objects.remove(ob,do_unlink=True)
groups={}
def bucket(name):
    if name not in groups:
        c=twin.collection.children.get(name)
        if c is None:
            c=bpy.data.collections.new(name)
            twin.collection.children.link(c)
        groups[name]=c
    return groups[name]
def entry(g,name,data):
    o=bpy.data.objects.new(name,data)
    o['ev04']=1
    bucket(g).objects.link(o)
    return o
def matrix(a):
    return Matrix((a[:4],a[4:8],a[8:12],(0,0,0,1)))
def tint(m,h):
    n=m.name+'-'+h[1:]
    mat=bpy.data.materials.get(n)
    if mat is None:
        mat=m.copy();mat.name=n
        color=tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (1,3,5))+(1,)
        mat.diffuse_color=color
        shader=next(k for k in mat.node_tree.nodes if k.type=='BSDF_PRINCIPLED')
        shader.inputs['Base Color'].default_value=color
    return mat
for g,key,h,m in placements:
    ref=lib.objects['04_'+key]
    ob=entry(g,key,ref.data)
    ob.matrix_world=matrix(m)
    if h:
        for slot in ob.material_slots:
            if slot.material.name in ('EV_paint','EV_beamColour'):
                baseMaterial=slot.material
                slot.link='OBJECT'
                slot.material=tint(baseMaterial,h)
    if key in ('Roof','Pillars','RoofEquipment'):
        ob.hide_render=True
        ob.hide_viewport=True
font=bpy.data.fonts.load(FONTFILE,check_existing=True)
def lettering(g,t,col,size,mat,x=0,z=0):
    name='Mark · '+str(t)
    data=bpy.data.curves.new(name,'FONT')
    data.body=str(t)
    data.align_x='CENTER'
    data.align_y='CENTER'
    data.size=size
    data.font=font
    data.materials.append(bpy.data.materials['EV_'+col])
    ob=entry(g,name,data)
    ob.matrix_world=mat@Matrix.Translation((x,-.008,z))@Matrix.Rotation(math.pi/2,4,'X')
    ob['label']=str(t)
for g,kind,text,w,h,m in signs:
    mat=matrix(m)
    if kind=='station':
        code,cn,en=stationNames[text]
        lettering(g,'0'+str(text+1),'black',.544,mat,-1.477)
        lettering(g,cn,'black',.296,mat,.349,.07)
        lettering(g,code+'  '+en,'iron',.105,mat,.369,-.186)
    elif kind=='status':
        code,cn,en=stationNames[text]
        lettering(g,code,'yellow',.209,mat,-1.108,.106)
        lettering(g,cn,'white',.191,mat,-.703,-.092)
        lettering(g,'●  ONLINE','green',.164,mat,.991,.09)
    elif kind=='wall':
        lettering(g,text,'black',3.72,mat)
    elif kind=='sub':
        lettering(g,text,'yellow',1.83,mat)
    elif kind=='room':
        lettering(g,text,'white',.488,mat)
    else:
        lettering(g,text,'dark',1.148,mat)
# Outline the lettering so the source scene can be opened outside Windows without shipping a font.
def outline_labels():
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    for o in list(twin.objects):
        if o.type!='FONT' or not o.get('ev04'):continue
        mesh=bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        old=o.data
        obj=entry(o.users_collection[0].name,'Letter · '+o['label'],mesh)
        obj.matrix_world=o.matrix_world.copy()
        obj['label']=o['label']
        bpy.data.objects.remove(o,do_unlink=True)
        if not old.users:bpy.data.curves.remove(old)
outline_labels()
lightGroup='07 · 灯光与摄影机'
def look(obj,pos,target):
    obj.location=pos
    obj.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
def lamp(name,kind,energy,color,pos,target,size):
    data=bpy.data.lights.new(name,kind)
    data.energy=energy
    data.color=color
    if kind=='SUN':
        data.angle=size
    else:
        data.shape='RECTANGLE'
        data.size=size
        data.size_y=size*.28
        data.use_shadow=False
    ob=entry(lightGroup,name,data)
    look(ob,pos,target)
lamp('Daylight','SUN',2.62,(1,.948,.841),(-35,-42,88),(0,0,0),.17)
lamp('Cool bounce','SUN',.75,(.778,.86,1),(29,54,37),(0,0,0),.42)
for x in (-34,-13,8,29):
    for y in (-13,1,16):
        lamp('Ceiling softbox','AREA',2360,(.841,.931,1),(x,y,12.5),(x,y,0),11.7)
world=bpy.data.worlds.get('EV04 Studio') or bpy.data.worlds.new('EV04 Studio')
world.use_nodes=True
bg=next(n for n in world.node_tree.nodes if n.type=='BACKGROUND')
bg.inputs['Color'].default_value=(.678,.742,.81,1)
bg.inputs['Strength'].default_value=.378
twin.world=world
def camera(n,at,target,lens):
    data=bpy.data.cameras.new(n)
    data.lens=lens
    data.clip_end=500
    ob=entry(lightGroup,n,data)
    look(ob,at,target)
    return ob
twin.camera=camera('01 · 主总装',(32,-37,19.4),(2,-1.96,2.45),35)
camera('02 · 全厂鸟瞰',(44,-93,66),(0,0,2),27)
camera('03 · 底盘电池合装',(-10.633,-14.45,4.67),(-5,-6,2.221),37)
camera('04 · 四轮同步拧紧',(19.64,-12.34,3.23),(15,-6,1.798),36)
camera('05 · 电池分装岛',(13,12.388,11.144),(-8,24,1.841),35)
camera('06 · 轮毂锁付特写',(17.94,-8.13,1.456),(16.492,-7.161,.934),48)
camera('07 · 机械臂作业面',(19.315,-9.52,2.555),(16.13,-6.806,1.25),39)
camera('23 · 岗位巡检',(-2.788,-11.473,1.667),(-6,-13.117,.958),34)
camera('24 · 厂内物流',(-14.77,-37.96,2.833),(-20.2,-32.2,1.302),41)
twin.render.resolution_x=1920
twin.render.resolution_y=1080
twin.render.resolution_percentage=100
twin.render.image_settings.file_format='PNG'
twin.render.film_transparent=False
twin.render.filepath=BASE+'/preview/Blender.png'
twin.eevee.taa_render_samples=48
twin.view_settings.look='AgX - High Contrast'
twin.view_settings.exposure=-.33
for mat in ('window','laminated'):
    bpy.data.materials['EV_'+mat].surface_render_method='BLENDED'
twin.render.fps=30
twin.render.use_file_extension=True
bpy.context.view_layer.update()
for a in (bpy.context.screen.areas if bpy.context.screen else []):
    if a.type=='VIEW_3D':
        v=a.spaces.active
        v.region_3d.view_perspective='CAMERA'
        v.region_3d.view_camera_zoom=3.
        v.overlay.show_overlays=False
        v.shading.color_type='MATERIAL'
print('EV-04',len(twin.objects),'objects',len(groups),'collections')
