"""Read-only check of the exported scenes, camera markers and FN-60 socket geometry."""
import bpy
from mathutils import Vector

if not bpy.app.background:
    raise RuntimeError('Open the blend with --background --python model/verify.py')

def check(condition, message):
    if not condition:
        raise ValueError(message)

scenes = bpy.data.scenes
for name in ['EV04 - Final Assembly', '纯电总装车间 · 04', '工艺剖视 · 01–05', '新能源整车厂区 · 00']:
    scene = scenes[name]
    check(len(scene.objects) > 100, name + ' has missing objects')
    if not name.startswith('EV04'):
        check(scene.camera and scene.camera.type == 'CAMERA', name + ' needs a camera')
    print(name, len(scene.objects), 'objects')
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
            peak = max(peak, gap)
    check(abs(spindles[0].rotation_euler.x - first) > 30, 'Spindle is not turning')
    print(scene.name, len(frames) * 20, 'contacts, max error %.6f mm' % (peak * 1000))

verify_sockets(hub, range(202, 342, 3))
verify_sockets(movie, range(1064, 1144, 2))
print('Blender checks passed')
