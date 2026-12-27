# Uses assembly helpers from assemble.py. Master data is linked, so edits propagate between views.
# The outside and cutaway scenes differ only by the removable exterior collections and active camera.
master=twin
def park_scene(name):
    scene=bpy.data.scenes.get(name)
    if scene is None:
        scene=bpy.data.scenes.new(name)
        scene['ev04-campus']=1
    if not scene.get('ev04-campus'):raise ValueError('Scene name in use: '+name)
    scene.world=master.world
    scene.render.engine=master.render.engine
    scene.render.resolution_x=1920
    scene.render.resolution_y=1080
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'
    scene.eevee.taa_render_samples=48
    scene.view_settings.look=master.view_settings.look
    scene.view_settings.exposure=master.view_settings.exposure
    scene.render.fps=30
    return scene
park=park_scene('新能源整车厂区 · 00')
cut=park_scene('工艺剖视 · 七区联线')
twin=park
missing=sorted({key for g,key,h,m,edge in parkItems if '04_'+key not in lib.objects})
if missing:raise ValueError('Missing campus assets: '+str(missing))
bpy.context.window.scene=park
for ob in list(park.objects):
    if ob.get('ev04-park')==1:bpy.data.objects.remove(ob,do_unlink=True)
def include(scene,c):
    if c.name not in scene.collection.children:scene.collection.children.link(c)
for collection in master.collection.children:
    if collection.name.startswith('07 ·') or collection.name.startswith('06 ·'):continue
    include(park,collection)
    include(cut,collection)
groups={}
def coat_material(material,h,edge):
    if edge>=2.47:return tint(material,h)
    if edge<=-2.47:return bpy.data.materials['EV_primer']
    name='EV primer '+h+' '+str(round(edge,4))
    mat=bpy.data.materials.get(name)
    if mat:return mat
    mat=tint(material,h).copy()
    mat.name=name
    tree=mat.node_tree
    shader=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
    coord=tree.nodes.new('ShaderNodeTexCoord')
    coord.location=(-1010,233)
    split=tree.nodes.new('ShaderNodeSeparateXYZ')
    split.location=(-790,237)
    dist=tree.nodes.new('ShaderNodeMapRange')
    dist.location=(-595,237)
    dist.inputs[1].default_value=edge-.09
    dist.inputs[2].default_value=edge+.09
    dist.clamp=True
    mixnode=tree.nodes.new('ShaderNodeMixRGB')
    mixnode.location=(-364,237)
    mixnode.inputs[1].default_value=mat.diffuse_color
    mixnode.inputs[2].default_value=(.56,.58,.55,1)
    tree.links.new(coord.outputs['Object'],split.inputs[0])
    tree.links.new(split.outputs['X'],dist.inputs[0])
    tree.links.new(dist.outputs[0],mixnode.inputs[0])
    tree.links.new(mixnode.outputs[0],shader.inputs['Base Color'])
    return mat
for g,key,h,m,edge in parkItems:
    ref=lib.objects['04_'+key]
    ob=entry(g,'园区 · '+key,ref.data)
    ob.matrix_world=matrix(m)
    if h:
        for slot in ob.material_slots:
            if slot.material.name in ('EV_paint','EV_beamColour'):
                original=slot.material
                slot.link='OBJECT'
                slot.material=coat_material(original,h,edge)
for ob in master.objects:
    if ob.type=='MESH' and ob.name.split('.')[0] in ('Roof','RoofEquipment','Pillars'):
        cover=entry('14 · 总装外立面','园区 · '+ob.name,ob.data)
        cover.matrix_world=ob.matrix_world.copy()
for g,kind,text,w,h,m in parkSigns:
    mat=matrix(m)
    if kind=='charger':
        lettering(g,text['id']+'   /   '+text['label'],'white',.042,mat,0,.103)
        lettering(g,text['pct'],'ice',.078,mat,0,0)
        lettering(g,text['kw'],'white',.042,mat,0,-.098)
    else:
        lettering(g,text,'midnight' if kind=='number' else 'white',min(h*1.03,w/max(1,len(text))*.972),mat)
outline_labels()
lightGroup='19 · 厂区灯光与摄影机'
for ob in master.objects:
    if ob.type=='LIGHT':
        other=entry(lightGroup,'公共照明 · '+ob.name,ob.data)
        other.matrix_world=ob.matrix_world.copy()
for i,x,y in [(1,74,98),(2,-30,98),(3,-134,98),(5,-145,0),(10,56,183),(11,-56,183)]:
    for k in (-1,1):
        for dx in (-20,0,20):
            lamp('顶灯 '+str(i)+' · '+str(k)+' · '+str(dx),'AREA',3120,(.783,.91,1),(x+dx,y+8*k,11.16),(x+dx,y+8*k,0),14.6)
def plant_camera(name,position,aim,lens):
    ob=camera(name,position,aim,lens)
    # Preserve precision between road markings and pavement at the full 425 m overview.
    ob.data.clip_start=max(.095,(Vector(position)-Vector(aim)).length/44)
    ob.data.clip_end=2000
    return ob
park.camera=plant_camera('08 · 厂区鸟瞰',(116,-476,473),(0,22,0),37.2)
cut.camera=plant_camera('09 · 冲压作业',(97.6,48.43,22.12),(74,92,4.1),35.63)
plant_camera('10 · 白车身焊装',(-26.21,84.626,3.16),(-30,89.72,1.294),37)
plant_camera('11 · 色漆喷涂',(-130.376,83.044,3.338),(-134,90,1.546),43)
plant_camera('12 · 车身缓存',(-117,-48,28.346),(-145,1,2.03),31.46)
plant_camera('13 · 光伏充电与发运',(168,-63,41.32),(140,-7,1.015),31.07)
plant_camera('14 · 试车环道',(19,-317,184),(0,-96,0),26.22)
plant_camera('15 · 冷却与储能',(193,47,37),(164,98,2.31),33)
plant_camera('16 · 厂区剖视',(128,-471,489),(0,21,0),36.7)
plant_camera('25 · 发运装车',(170,-39,7.911),(180,-18,2.079),38)
plant_camera('26 · 补能枪口',bayEye,bayTarget,33)
plant_camera('27 · 屋面光伏',(28,-31,20),(14,-26,14.389),40)
plant_camera('28 · 动态测试站',(17,-122,9.031),(0,-98,3.847),38)
plant_camera('29 · 门岗与闸杆',(168,-60,5.17),(184,-53,2.811),36)
plant_camera('30 · 空闲充电桩',emptyEye,emptyTarget,30)
plant_camera('31 · 动力电池装配全景',(75,149,15.46),(54,181,1.63),29)
plant_camera('32 · 电驱双线全景',(-27.32,149.15,14.7),(-59,181,1.664),30)
plant_camera('33 · 箱盖锁付工具',(74.951,170.484,3.725),(72,175,1.693),34)
plant_camera('34 · 电机试转工具',(-22.769,172.781,3.074),(-24,175,2.028),36)
plant_camera('35 · 北区进料与周转',(146.496,139.649,19.145),(156,185,3.46),33)
plant_camera('36 · 车身出库升降',(-114.3,-22.8,8.73),(-105,-6,4.3),35)
for name,col in groups.items():
    for ob in col.objects:ob['ev04-park']=1
    if name.startswith('外立面') or name.startswith('14 ·'):continue
    include(cut,col)
bpy.data.materials['EV_spray'].surface_render_method='BLENDED'
park.render.filepath='//preview/Campus.png'
cut.render.filepath='//preview/Press.png'
print('Campus',len(park.objects),'objects,',len(groups),'campus groups. Cutaway:',len(cut.objects))
bpy.context.window.scene=master
twin=master
