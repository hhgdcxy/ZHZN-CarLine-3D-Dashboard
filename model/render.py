"""Render any of the three production reels. Never resaves the source."""
import bpy
import os
import sys
from pathlib import Path

if not bpy.app.background:
    raise RuntimeError('Run with blender --background <blend> --python model/render.py')
reels={'EV00':('工艺联动 · 单车追溯',1920,1080),
       'Workshops':('分区工艺 · 双线与物流',1920,1080),
       'FN60':('FN-60 · 轮毂拧紧动画',1280,720)}
selected=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['EV00']
if not selected or set(selected)-set(reels):
    raise ValueError('Use -- Workshops EV00 FN60 or select one of the three reels')
target=Path(os.getenv('EV04_VIDEO_DIR','preview')).resolve()
target.mkdir(parents=True,exist_ok=True)
for key in selected:
    name,width,height=reels[key]
    film=bpy.data.scenes[name]
    bpy.context.window.scene=film
    r=film.render
    r.resolution_percentage=100
    r.resolution_x=width
    r.resolution_y=height
    r.fps=30
    r.use_file_extension=True
    if hasattr(r.image_settings,'media_type'):
        r.image_settings.media_type='VIDEO'
    else:
        r.image_settings.file_format='FFMPEG'
    r.ffmpeg.format='MPEG4'
    r.ffmpeg.codec='H264'
    r.ffmpeg.constant_rate_factor='MEDIUM'
    r.ffmpeg.ffmpeg_preset='GOOD'
    r.ffmpeg.audio_codec='NONE'
    film.eevee.taa_render_samples=int(os.getenv('EV04_SAMPLES','16'))
    r.filepath=str(target/(key+'_'))
    film.frame_set(1)
    print('Rendering',film.name,film.frame_end,'frames to',target,flush=True)
    bpy.ops.render.render(animation=True,scene=film.name)
    print('Finished',key,film.frame_end,flush=True)
