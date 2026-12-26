"""Render the production reel from the saved Blender scene. No source data is modified."""
import bpy
import os

if not bpy.app.background:
    raise RuntimeError('Run with blender --background <blend> --python model/render.py')
film=bpy.data.scenes['工艺联动 · 单车追溯']
bpy.context.window.scene=film
r=film.render
r.resolution_percentage=100
r.resolution_x=1920
r.resolution_y=1080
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
film.eevee.taa_render_samples=12
target=os.path.abspath(os.getenv('EV04_VIDEO_DIR','preview'))
os.makedirs(target,exist_ok=True)
r.filepath=os.path.join(target,'EV00_')
film.frame_set(1)
print('Rendering',film.name,film.frame_end,'frames to',target)
bpy.ops.render.render(animation=True,scene=film.name)
