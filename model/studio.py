# Standalone inspection stage. No baked image planes, private assets or duplicate
# car meshes. Edit any library component and its close-up follows automatically.
def build_studio():
    import bpy
    from math import sin,cos,pi
    from mathutils import Vector,Matrix
    scene=bpy.data.scenes.new('整车精检 · EV 04')
    bpy.context.window.scene=scene
    scene['ev04']=1
    scene['检查方法']='第 1–6 帧切换前视、后视、轮组、座舱、座椅、三电。视图与渲染同步剖切。'
    lib=bpy.data.scenes['EV04 - Final Assembly']
    def folder(name):
        collection=bpy.data.collections.new('精检 · '+name)
        scene.collection.children.link(collection)
        return collection
    body=folder('车身')
    drive=folder('三电与制动')
    doors=folder('车门与玻璃')
    cabin=folder('座舱')
    wheels=folder('轮胎与轮辋')
    stage=folder('棚拍环境')
    gear=folder('相机')
    def add(coll,name,data):
        o=bpy.data.objects.new('精检 / '+name,data)
        coll.objects.link(o)
        o['ev04']=1
        return o
    def component(coll,key,pose=Matrix.Identity(4)):
        for name in (key,'D_'+key):
            ref=lib.objects.get('04_'+name)
            if ref is None:continue
            ob=add(coll,name,ref.data)
            ob.matrix_world=pose
    component(body,'Shell')
    for key in ('Shield','Cooler','Pack','DriveF','DriveR'):
        component(drive,key)
    for key in ('Glass','DoorL0','DoorL1','DoorR0','DoorR1'):
        component(doors,key)
    for key in ('Cockpit','Seats'):component(cabin,key)
    for x in (-1.48,1.48):
        for s in (-1,1):
            mat=Matrix.Translation((x,.852*s,.365))@Matrix.Rotation(pi if s<0 else 0,4,'Z')
            component(wheels,'Wheel',mat)
            for key in ('BrakeL' if s>0 else 'Brake','Disc'):component(drive,key,mat)
            for i in range(5):
                a=2*pi*i/5
                component(wheels,'HubBolt',mat@Matrix.Translation((.05715*cos(a),.122,.05715*sin(a))))
    # Seamless circular cyclorama. The floor catches the car's full contact shadow.
    profile=[(6.,0.)]+[(6+4*sin(i*pi/32),4-4*cos(i*pi/32)) for i in range(1,17)]+[(10,14)]
    n=128
    pts=[(r*cos(j*2*pi/n),r*sin(j*2*pi/n),z) for r,z in profile for j in range(n)]
    polys=[tuple(range(n))]
    for i in range(1,len(profile)):
        for j in range(n):
            a=(i-1)*n+j
            b=(i-1)*n+(j+1)%n
            polys.append((b,a,a+n,b+n))
    mesh=bpy.data.meshes.new('EV 04 · 无缝弧幕')
    mesh.from_pydata(pts,[],polys)
    for p in mesh.polygons:p.use_smooth=True
    mat=bpy.data.materials.new('EV 04 · 摄影棚灰')
    mat.use_nodes=True
    node=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    node.inputs['Base Color'].default_value=(.087,.105,.128,1)
    node.inputs['Roughness'].default_value=.38
    node.inputs['Metallic'].default_value=.16
    mesh.materials.append(mat)
    add(stage,'弧幕',mesh)
    def aim(ob,p,target):
        ob.location=p
        ob.rotation_euler=(Vector(target)-Vector(p)).to_track_quat('-Z','Y').to_euler()
        return ob
    def softbox(name,p,t,power,w,h,color):
        data=bpy.data.lights.new(name,'AREA')
        data.shape='RECTANGLE'
        data.size=w
        data.size_y=h
        data.energy=power
        data.color=color
        aim(add(stage,name,data),p,t)
        return data
    softbox('主灯',(1.2,-2.8,5.2),(0,0,.42),610,5.2,2.6,(.9,.947,1))
    softbox('轮廓',(-2.1,2.1,3.5),(-.6,0,.8),850,6.3,.74,(.7,.875,1))
    softbox('前光',(4.8,1.2,2.36),(1.3,0,.71),380,1.16,3.3,(1,.924,.818))
    softbox('漆面灯带',(.5,-4.2,2.2),(.05,0,1.12),230,5.8,.39,(.92,1,1))
    softbox('后光',(-4.9,-2.5,2.27),(-1.42,0,.81),285,1.7,2.45,(1,.856,.714))
    softbox('弧幕反射',(-3.1,2.4,5.2),(-6,6,1.42),1140,4,2,(.77,.875,1))
    # A soft interior bounce for the instrument panel, active only in frame 4.
    dome=softbox('座舱补光',(-.104,.016,1.388),(.667,.12,.79),0,.806,.456,(.894,.946,1))
    for frame,power in ((3,0),(4,7),(5,0)):
        dome.energy=power
        dome.keyframe_insert(data_path='energy',frame=frame)
    world=bpy.data.worlds.new('EV 04 · 环境光')
    world.use_nodes=True
    bg=next(n for n in world.node_tree.nodes if n.type=='BACKGROUND')
    bg.inputs['Color'].default_value=(.59,.71,.83,1)
    bg.inputs['Strength'].default_value=.28
    scene.world=world
    def camera(name,pos,target,lens):
        data=bpy.data.cameras.new(name)
        data.lens=lens
        data.clip_start=.01
        cam=aim(add(gear,name,data),pos,target)
        scene.timeline_markers.new(name,frame=int(name[:2])-16).camera=cam
        return cam
    scene.camera=camera('17 · 整车前视',(6.42,-7.12,2.68),(.16,0,.73),58)
    camera('18 · 车尾灯组',(-5.48,-6.78,2.14),(-.32,0,.78),53)
    camera('19 · 轮辋与胎纹',(2.19,-2.04,.635),(1.49,-.888,.381),36)
    camera('20 · 中控仪表',(-.255,.075,1.243),(.705,.083,.804),18.5)
    camera('21 · 前排座椅',(.926,-2.93,1.478),(-.15,0,.788),43)
    camera('22 · 三电系统',(3.86,-4.77,5.82),(0,0,.22),46)
    # Each marker selects a real camera. Auto-key only visibility; the original
    # components remain editable and no driver or script is needed on reopening.
    scene.frame_start=1
    scene.frame_end=6
    scene.render.fps=1
    for coll,hide_at in ((doors,5),(wheels,6),(cabin,6),(body,6)):
        for ob in coll.objects:
            for frame in (1,hide_at):
                ob.hide_viewport=ob.hide_render=frame==hide_at
                for attr in ('hide_viewport','hide_render'):
                    ob.keyframe_insert(data_path=attr,frame=frame)
    scene.frame_set(1)
    scene.render.resolution_x=1920
    scene.render.resolution_y=1080
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'
    scene.view_settings.look='AgX - Medium High Contrast'
    scene.view_settings.exposure=-.25
    scene.render.filepath='//preview/EV04.png'
    scene.eevee.taa_render_samples=64
    # Camera names stay available from the scene selector, without changing
    # visibility in production shots or adding a frame handler to the blend.
    print(scene.name,len(scene.objects),'objects')
build_studio()
