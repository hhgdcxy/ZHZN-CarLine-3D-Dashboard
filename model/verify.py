"""Read-only check of the exported scenes, camera markers and FN-60 socket geometry."""
import bpy
from math import atan2, degrees, remainder, pi
from mathutils import Vector

if not bpy.app.background:
    raise RuntimeError('Open the blend with --background --python model/verify.py')

def check(condition, message):
    if not condition:
        raise ValueError(message)

scenes = bpy.data.scenes
for name in ['EV04 - Final Assembly', '纯电总装车间 · 04', '工艺剖视 · 七区联线', '新能源整车厂区 · 00']:
    scene = scenes[name]
    check(len(scene.objects) > 100, name + ' has missing objects')
    if not name.startswith('EV04'):
        check(scene.camera and scene.camera.type == 'CAMERA', name + ' needs a camera')
    print(name, len(scene.objects), 'objects')
# Evaluate the target scene before reading matrices. Inactive scenes may
# still contain the identity matrix for every instance until the first update.
def unique_instances(scene,frame):
    bpy.context.window.scene=scene
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    seen={}
    for ob in scene.objects:
        if ob.type!='MESH' or ob.hide_render:
            continue
        key=(ob.data.name,tuple(round(v,5) for row in ob.matrix_world for v in row))
        if key in seen:
            raise ValueError(f'{scene.name} duplicate mesh placement: {ob.name} and {seen[key]}')
        seen[key]=ob.name
    print(scene.name,frame,len(seen),'visible mesh placements, no duplicates')

unique_instances(scenes['新能源整车厂区 · 00'],1)
unique_instances(scenes['工艺剖视 · 七区联线'],1)
unique_instances(scenes['分区工艺 · 双线与物流'],2331)
# Verify each numbered camera used by the gallery, including the tool-side
# close-up and both charger states. Check the actual saved mesh links and
# world transforms, not just the object names in the generated scene plan.
assembly=scenes['纯电总装车间 · 04']
plant=scenes['新能源整车厂区 · 00']
library=scenes['EV04 - Final Assembly']
for scene,expected in ((assembly,[*range(1,8),23,24]),(plant,[*range(8,17),*range(25,37)])):
    names=[o.name[:2] for o in scene.objects if o.type=='CAMERA']
    for index in expected:
        check(names.count('%02d'%index)==1,'Missing or duplicate camera '+str(index))
check(not any(o.type=='FONT' for o in bpy.data.objects),'Unconverted lettering requires external fonts')
bpy.context.window.scene=plant
bpy.context.view_layer.update()
def positions(key):
    ref=library.objects['04_'+key]
    objects=[o for o in plant.objects if o.data==ref.data]
    coords={tuple(round(v,4) for v in o.matrix_world.translation) for o in objects}
    check(len(coords)==len(objects),'Overlapping instances of '+key)
    return coords
stands,leads=positions('ChargeStand'),positions('ChargeLead')
check(len(stands)==40 and len(leads)==33 and leads<stands,'Charger occupancy mismatch')
check(positions('D_ChargeStand')==stands,'Detached meter detail')
check(positions('D_ChargeLead')==leads,'Detached charge-gun detail')
empty={(round(o.matrix_world.translation.x,4),round(o.matrix_world.translation.y-3.128,4),0.0) for o in plant.objects if o.get('label')=='等待接入'}
check(empty==stands-leads,'Empty-bay screens disagree with the charging leads')
print('Charger positions and labels:',len(leads),'connected,',len(empty),'available')
studio = scenes['整车精检 · EV 04']
bpy.context.window.scene = studio
check(len(studio.timeline_markers) == 6, 'Missing inspection cameras')
for frame in (6, 5, 3, 4, 2, 1):
    studio.frame_set(frame)
    bpy.context.view_layer.update()
    check(studio.camera.name.startswith('精检 / '+str(16+frame)), 'Wrong inspection view')
    for key in ('Shell','D_Shell','Wheel','D_Wheel','Seats','DoorL1','Glass','DriveF','BrakeL','Disc'):
        obj=studio.objects['精检 / '+key]
        hidden=(frame==6 and key not in ('DriveF','BrakeL','Disc')) or (frame==5 and key in ('Glass','DoorL1'))
        check(hidden==obj.hide_viewport==obj.hide_render, 'Unexpected visibility of '+key)
        check(obj.data==scenes['EV04 - Final Assembly'].objects['04_'+key].data, 'Detached '+key)
print(studio.name, '6 views, shared geometry, visibility OK')
movie = scenes['工艺联动 · 单车追溯']
hub = scenes['FN-60 · 轮毂拧紧动画']
check(movie.get('单车编号') == 'EV-001028', 'Production reel vehicle mismatch')
check((movie.frame_start,movie.frame_end,movie.render.fps) == (1,1349,30), 'Production reel timing')
check((hub.frame_start,hub.frame_end,hub.render.fps) == (1,428,30), 'Wheel animation timing')
check(len(hub.timeline_markers) == 10, 'Wheel assembly phases are missing')
markers = sorted(movie.timeline_markers, key=lambda m: m.frame)
check(len(markers) == 18, '18 shots expected')
bpy.context.window.scene = movie
for marker in markers:
    movie.frame_set(marker.frame)
    check(marker.camera and movie.camera == marker.camera, 'Camera not selected at ' + str(marker.frame))
    check(marker.camera.name in movie.objects, 'Detached shot camera')
print('EV-001028', movie.frame_end, 'frames,', len(markers), 'camera cuts')

workshops=scenes['分区工艺 · 双线与物流']
check((workshops.frame_start,workshops.frame_end,workshops.render.fps)==(1,2400,30),'Workshop reel timing')
check(len(workshops.timeline_markers)==42,'Workshop camera markers')
bpy.context.window.scene=workshops
for m in workshops.timeline_markers:
    workshops.frame_set(m.frame)
    check(m.camera and workshops.camera==m.camera,'Workshop camera at '+str(m.frame))
def workshop_objects(key):
    return [o for o in workshops.objects if o.data==library.objects['04_'+key].data]
for key,count in [('PowerFrame',20),('PowerSocket',36),('PowerPallet',24),('ForkTongue',2),('OpticBar',2),('DispatchBar',3),('CoolingFan',2)]:
    check(len(workshop_objects(key))==count,'Incorrect workshop equipment count for '+key)
all_sockets=workshop_objects('PowerSocket')
all_fasteners=workshop_objects('PowerFastener')
error=0
contacts=0
for first,x,z,expected in [(1,72,1.434,10),(451,-40,1.853,8)]:
    for lane,y in enumerate((175,191)):
        samples=range(180-168*lane,252-168*lane)
        for offset in samples:
            workshops.frame_set(first+offset)
            bpy.context.view_layer.update()
            def here(objects):
                return [o for o in objects if abs(o.matrix_world.translation.y-y)<1.1 and abs(o.matrix_world.translation.x-x)<1.35 and not o.hide_render]
            sockets,fasteners=here(all_sockets),here(all_fasteners)
            check(len(sockets)==len(fasteners)==expected,'Wrong tool count at '+str(first+offset))
            for socket in sockets:
                tip=socket.matrix_world.translation
                bolt=min(fasteners,key=lambda o:(o.matrix_world.translation-tip).length)
                fasteners.remove(bolt)
                error=max(error,(bolt.matrix_world.translation-tip).length)
                check(abs(socket.rotation_euler.z-bolt.rotation_euler.z)<.00002,'Lost hex engagement')
                gap=.0015*(7+bolt.rotation_euler.z/(2*pi))
                check(abs(bolt.matrix_world.translation.z-(z+gap))<.00002,'Incorrect fastener lead')
                contacts+=1
        check(socket.rotation_euler.z< -43.96,'Right-hand tightening did not reach seven clockwise turns')
check(error<.000015,'Socket not seated on the actual fastener')
print(workshops.name,workshops.frame_end,'frames,',len(workshops.timeline_markers),'shots,',contacts,'contacts, peak %.6f mm'%(error*1000))

# Validate the final Blender transforms, including parent axes and Euler conversions.
# Each socket tip must be coincident with a unique bolt and face the opposite way.
def verify_sockets(scene, frames):
    bpy.context.window.scene = scene
    bpy.context.view_layer.update()
    prefix = '06 / ' if scene == movie else 'FN60 '
    spindles = [o for o in scene.objects if o.name.startswith(prefix) and o.name.endswith(' Spindle')]
    bolts = [o for o in scene.objects if o.name.startswith(prefix) and o.name.endswith(' HubBolt')]
    check(len(spindles) == len(bolts) == 20, 'Incorrect spindle count in ' + scene.name)
    peak = 0
    phase_peak = 0
    first = None
    for frame in frames:
        scene.frame_set(frame)
        bpy.context.view_layer.update()
        if first is None:
            first = spindles[0].rotation_euler.x
        targets = {bolt: bolt.matrix_world.translation.copy() for bolt in bolts}
        for spindle in spindles:
            tip = spindle.matrix_world @ Vector((.122, 0, 0))
            bolt = min(targets, key=lambda b: (targets[b] - tip).length_squared)
            gap = (targets.pop(bolt) - tip).length
            x = spindle.matrix_world.to_3x3().col[0].normalized()
            y = bolt.matrix_world.to_3x3().col[1].normalized()
            check(x.dot(y) < -.99999, 'Direction mismatch at ' + str(frame))
            check(gap < .00005, 'Socket error %.4f mm at frame %d' % (gap * 1000, frame))
            # Both hexagons are indexed from local +Z. Their angular difference
            # is periodic every 60 degrees, even during the seven full turns.
            u=spindle.matrix_world.to_3x3().col[2].normalized()
            v=bolt.matrix_world.to_3x3().col[2].normalized()
            phase=abs(degrees(remainder(atan2(x.dot(u.cross(v)),u.dot(v)),pi/3)))
            check(phase<.03, 'Hexagonal socket not indexed at '+str(frame))
            phase_peak=max(phase_peak,phase)
            peak = max(peak, gap)
    check(abs(spindles[0].rotation_euler.x - first) > 30, 'Spindle is not turning')
    print(scene.name, len(frames) * 20, 'contacts, max error %.6f mm, hex phase %.6f deg' % (peak * 1000,phase_peak))

verify_sockets(hub, range(202, 342))
verify_sockets(movie, range(1064, 1144))
print('Blender checks passed')
