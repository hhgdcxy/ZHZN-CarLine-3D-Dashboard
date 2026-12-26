"""Render named stills from the saved project, including an unobstructed interior view."""
import bpy
import os
import sys
from pathlib import Path

if not bpy.app.background:
    raise RuntimeError('Run with blender --background <blend> --python model/stills.py')

assembly='纯电总装车间 · 04'
plant='新能源整车厂区 · 00'
cutaway='工艺剖视 · 01–05'
studio='整车精检 · EV 04'
film='工艺联动 · 单车追溯'
shots={'Blender':(assembly,1),'CH40':(assembly,3),'FN60':(assembly,6),
       'Campus':(plant,8),'Press':(cutaway,9),'Weld':(cutaway,10),
       'Paint':(cutaway,11),'Buffer':(cutaway,12),'Utilities':(plant,15),
       'EV04':(studio,17),'Rear':(studio,18),'Wheel':(studio,19),
       'Cockpit':(studio,20),'Seats':(studio,21),'Power':(studio,22),
       'Operator':(assembly,23),'Forklift':(assembly,24),'Dispatch':(plant,25),
       'Charge':(plant,26),'Solar':(plant,27),'Track':(plant,28),'Gate':(plant,29),'Pedestal':(plant,30),
       'Transfer':(film,598)}
# Preserve the original linked PNG paths. Smaller WebP previews keep the
# additional detail gallery light without reducing its pixel dimensions.
original_png={'Blender','CH40','FN60','Campus','Press','Weld','Paint','Buffer','Transfer'}
output_format=os.getenv('EV04_STILL_FORMAT','').upper()
if output_format not in ('','PNG','WEBP'):raise ValueError('Use EV04_STILL_FORMAT=PNG or WEBP')
target=Path(os.getenv('EV04_STILL_DIR','preview')).resolve()
target.mkdir(parents=True,exist_ok=True)
scale=int(os.getenv('EV04_PERCENT','100'))
samples=int(os.getenv('EV04_SAMPLES','48'))
device=os.getenv('EV04_STUDIO_DEVICE','').upper()
if device and device!='CPU':
    # Temporary preferences of this background render process only.
    prefs=bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type=device
    prefs.get_devices()
    for d in prefs.devices:d.use=d.type==device
    if not any(d.use for d in prefs.devices):raise RuntimeError('Missing Cycles device '+device)
keys=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else list(shots)
for name in keys:
    scene_name,number=shots[name]
    scene=bpy.data.scenes[scene_name]
    bpy.context.window.scene=scene
    if scene_name==film:
        scene.frame_set(number)
    elif scene_name==studio:
        scene.frame_set(number-16)
        if device:
            scene.render.engine='CYCLES'
            scene.cycles.device='CPU' if device=='CPU' else 'GPU'
            scene.cycles.samples=samples
            scene.cycles.use_denoising=True
            scene.cycles.max_bounces=6
            scene.cycles.transparent_max_bounces=10
    else:
        prefix=f'{number:02d} · '
        scene.camera=next(o for o in scene.objects if o.type=='CAMERA' and o.name.startswith(prefix))
    r=scene.render
    r.resolution_percentage=scale
    r.resolution_x=1920
    r.resolution_y=1080
    if hasattr(r.image_settings,'media_type'):r.image_settings.media_type='IMAGE'
    fmt=output_format or ('PNG' if name in original_png else 'WEBP')
    r.image_settings.file_format=fmt
    if fmt=='WEBP':r.image_settings.quality=97
    r.filepath=str(target/(name+'.'+fmt.lower()))
    scene.eevee.taa_render_samples=samples
    print('Rendering',name,'with',scene.camera.name,flush=True)
    bpy.ops.render.render(write_still=True,scene=scene.name)
print('Stills complete',flush=True)
