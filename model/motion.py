# Expects motion, the compact sampling result from model/hub-motion.mjs.
import bpy, math
from mathutils import Vector
lib=bpy.data.scenes['EV04 - Final Assembly']
master=bpy.data.scenes['纯电总装车间 · 04']
motionName='FN-60 · 轮毂拧紧动画'
shot=bpy.data.scenes.get(motionName)
if shot is None:
    shot=bpy.data.scenes.new(motionName)
    shot['ev04']=1
if not shot.get('ev04'):raise ValueError('Conflicting scene')
bpy.context.window.scene=shot
for obj in list(shot.objects):
    if obj.get('ev04')==1:bpy.data.objects.remove(obj,do_unlink=True)
for act in list(bpy.data.actions):
    if act.get('ev04')==1 and not act.users:bpy.data.actions.remove(act)
# The armature is a hierarchy of rigid components, all motions in local coordinates.
def add(name,data=None):
    obj=bpy.data.objects.new(name,data)
    obj['ev04']=1
    shot.collection.objects.link(obj)
    return obj
objs=[]
for i,(p,key,col,values) in enumerate(motion['nodes']):
    obj=add('FN60 %03d · '%i+(key or '关节'),lib.objects['04_'+key].data if key else None)
    if p>=0:obj.parent=objs[p]
    if not key:obj.empty_display_size=.078
    obj.location=values[:3]
    obj.rotation_mode='XYZ'
    obj.rotation_euler=values[3:6]
    obj.scale=values[6:]
    if col:
        for slot in obj.material_slots:
            if slot.material.name in ('EV_paint','EV_beamColour'):
                painted=bpy.data.materials.get(slot.material.name+'-'+col[1:])
                if painted:
                    slot.link='OBJECT'
                    slot.material=painted
    objs.append(obj)
for i,channel,stream in motion['bindings']:
    ob=objs[i]
    path=['location','rotation_euler','scale'][channel//3]
    axis=channel%3
    for frame,value in motion['streams'][stream]:
        if channel<3:ob.location[axis]=value
        elif channel<6:ob.rotation_euler[axis]=value
        else:ob.scale[axis]=value
        ob.keyframe_insert(data_path=path,index=axis,frame=frame)
    ob.animation_data.action['ev04']=1
deck=add('FN60 · 工位基座',lib.objects['04_StationDeck'].data)
deck.location=(15,-6,0)
for ob in master.objects:
    if ob.type=='LIGHT' or (ob.name.startswith('Letter ·') and ob.users_collection[0].name.startswith('A · FN-60')):
        clone=add('FN60 · '+ob.name,ob.data)
        clone.matrix_world=ob.matrix_world.copy()
def shot_camera(name,pos,target,lens):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    data.clip_start=.035
    ob=add(name,data)
    ob.location=pos
    ob.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    return ob
shot.camera=shot_camera('FN60 · 01 轮毂特写',(18.056,-8.301,1.541),(16.502,-7.207,.928),44)
shot_camera('FN60 · 02 近侧双臂',(18.922,-9.492,2.698),(15.918,-6.896,1.182),32)
shot_camera('FN60 · 03 回装工位',(21,-17.6,5.47),(15,-6,2.42),30)
shot.world=master.world
shot.render.engine=master.render.engine
shot.render.resolution_x=1920
shot.render.resolution_y=1080
shot.render.resolution_percentage=100
shot.render.fps=30
shot.render.image_settings.file_format='PNG'
shot.render.filepath='//preview/FN60_'
shot.eevee.taa_render_samples=32
shot.view_settings.look=master.view_settings.look
shot.view_settings.exposure=master.view_settings.exposure
shot.frame_start=1
shot.frame_end=motion['count']
shot.timeline_markers.clear()
for phase,t in [(0,'轮毂待装'),(.037,'送轮定位'),(.283,'托架释放'),(.295,'套筒进给'),(.457,'对位咬合'),(.48,'五轴预紧'),(.69,'定扭锁付'),(.77,'扭矩复核'),(.803,'退枪'),(.965,'完成')]:
    shot.timeline_markers.new(t,frame=round(1+phase*427.7))
shot.frame_set(241)
bpy.context.view_layer.update()
print('FN-60 frames',shot.frame_end,'rig objects',len(objs),'animation channels',len(motion['bindings']))
bpy.context.window.scene=master
