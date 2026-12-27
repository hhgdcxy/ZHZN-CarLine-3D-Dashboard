# A native, editable camera cut with shared mesh data. No drivers, add-ons or external textures.
# Accepts a sequence, or consecutive chunks of the sequence, with original frame numbers intact.
import bpy, math
from mathutils import Vector
def make_sequence(reel):
    plant_reel='title' in reel
    title=reel.get('title','工艺联动 · 单车追溯')
    scope='ev04-workshops' if plant_reel else 'ev04-film'
    prefix='工艺 · ' if plant_reel else '追溯 · '
    source=bpy.data.scenes['纯电总装车间 · 04']
    park=bpy.data.scenes['新能源整车厂区 · 00']
    library=bpy.data.scenes['EV04 - Final Assembly']
    film=bpy.data.scenes.get(title)
    if film is None:
        film=bpy.data.scenes.new(title)
        film[scope]=1
    if not film.get(scope):raise ValueError('Scene in use: '+title)
    bpy.context.window.scene=film
    def collection(name):
        found=film.collection.children.get(name)
        if found is None:
            found=bpy.data.collections.new(name)
            film.collection.children.link(found)
        return found
    def add(col,name,data):
        o=bpy.data.objects.new(name,data)
        o[scope]=1
        col.objects.link(o)
        return o
    def share(col,o):
        if o.name not in col.objects:col.objects.link(o)
    if reel['clips'][0]['head']==1:
        for ob in list(film.objects):
            if ob.get(scope)==1:bpy.data.objects.remove(ob,do_unlink=True)
        for act in list(bpy.data.actions):
            if act.get(scope)==1 and not act.users:bpy.data.actions.remove(act)
        film.timeline_markers.clear()
        film.camera=None
        film.world=source.world
        film.render.engine=source.render.engine
        film.render.resolution_x=1920
        film.render.resolution_y=1080
        film.render.resolution_percentage=100
        film.render.image_settings.file_format='PNG'
        film.eevee.taa_render_samples=24
        film.view_settings.look=source.view_settings.look
        film.view_settings.exposure=source.view_settings.exposure
        film.render.filepath='//preview/Workshops_' if plant_reel else '//preview/EV00_'
        film.render.fps=30
        film.frame_start=1
        film.frame_end=reel['count']
        if not plant_reel:film['单车编号']='EV-'+str(reel['id']).zfill(6)
        film['演示说明']='工序片段按观察节奏剪辑，工位间省略等待与部分移送。'
        backdrop=collection(prefix+'00 地坪与配套')
        for col in source.collection.children:
            if not plant_reel and col.name.startswith(('01 ·','05 ·','B ·','A · TR','A · GL','A · EL')):
                if col.name not in film.collection.children:film.collection.children.link(col)
        for o in park.objects:
            if o.type=='LIGHT' or o.name.startswith(('园区 · CampusGround','园区 · AvenueTree','园区 · Evergreen')) or not plant_reel and o.name.startswith(('园区 · BridgePier','园区 · StreetLight')):
                share(backdrop,o)
        for o in source.objects:
            if not plant_reel and o.name.startswith(('Rack.','HighBay','PartsRack','Energy','Tracks','Rack','Rail.','Feeder')):share(backdrop,o)
    def material(base,hexcolor):
        name=base.name+'-'+hexcolor[1:]
        tone=bpy.data.materials.get(name)
        if tone is None:
            tone=base.copy()
            tone.name=name
            rgba=tuple(((int(hexcolor[i:i+2],16)/255+.055)/1.055)**2.4 for i in (1,3,5))+(1,)
            tone.diffuse_color=rgba
            node=next(n for n in tone.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
            node.inputs['Base Color'].default_value=rgba
        return tone
    def spray(tone,slot,keys):
        name=prefix+'喷涂 · '+str(slot)+' · '+tone.name
        coat=bpy.data.materials.get(name)
        if coat is None:
            coat=tone.copy()
            coat.name=name
            tree=coat.node_tree
            shader=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
            uv=tree.nodes.new('ShaderNodeTexCoord')
            u=tree.nodes.new('ShaderNodeSeparateXYZ')
            blend=tree.nodes.new('ShaderNodeMixRGB')
            uv.location=(-1010,260)
            u.location=(-790,260)
            blend.location=(-365,258)
            tree.links.new(uv.outputs['Object'],u.inputs[0])
            dist=tree.nodes.new('ShaderNodeMapRange')
            dist.name='Coverage'
            dist.location=(-602,260)
            dist.clamp=True
            tree.links.new(u.outputs[0],dist.inputs[0])
            tree.links.new(dist.outputs[0],blend.inputs[0])
            blend.inputs[1].default_value=tone.diffuse_color
            blend.inputs[2].default_value=(.56,.58,.55,1)
            tree.links.new(blend.outputs[0],shader.inputs['Base Color'])
        tree=coat.node_tree
        dist=tree.nodes['Coverage']
        tree.animation_data_clear()
        for frame,edge in keys:
            for index,width in [(1,-.09),(2,.09)]:
                t=dist.inputs[index]
                t.default_value=edge+width
                t.keyframe_insert(data_path='default_value',frame=frame)
        tree.animation_data.action[scope]=1
        return coat
    cameras=collection(prefix+'机位切换')
    for clip in reel['clips']:
        name=clip['name']
        col=collection(prefix+name)
        parts=[]
        edges={i:clip['streams'][key] for i,ch,key in clip['bindings'] if ch==10}
        for i,(parent,key,paint,v) in enumerate(clip['nodes']):
            mesh=library.objects['04_'+key].data if key else None
            o=add(col,name[:2]+' / '+str(i).zfill(3)+' '+(key or '机构'),mesh)
            if parent>=0:o.parent=parts[parent]
            if not mesh:o.empty_display_size=.072
            o.location=v[0:3]
            o.rotation_mode='XYZ'
            o.rotation_euler=v[3:6]
            o.scale=v[6:9]
            o.hide_render=o.hide_viewport=not v[9]
            if paint:
                for slot in o.material_slots:
                    base=slot.material
                    if base.name not in ('EV_paint','EV_beamColour'):continue
                    slot.link='OBJECT'
                    tinted=material(base,paint)
                    if i in edges:slot.material=spray(tinted,i,edges[i])
                    elif v[10]<-2.48:slot.material=bpy.data.materials['EV_primer']
                    else:slot.material=tinted
            parts.append(o)
        for i,ch,k in clip['bindings']:
            if ch==10:continue
            obj=parts[i]
            for frame,val in clip['streams'][k]:
                if ch==9:
                    obj.hide_render=obj.hide_viewport=not val
                    obj.keyframe_insert(data_path='hide_render',frame=frame)
                    obj.keyframe_insert(data_path='hide_viewport',frame=frame)
                else:
                    axis=ch%3
                    path=['location','rotation_euler','scale'][ch//3]
                    if ch<3:obj.location[axis]=val
                    elif ch<6:obj.rotation_euler[axis]=val
                    else:obj.scale[axis]=val
                    obj.keyframe_insert(data_path=path,index=axis,frame=frame)
            obj.animation_data.action[scope]=1
        for o in park.objects:
            if o.get('label') and any(c.name.startswith(tuple(clip['labels'])) for c in o.users_collection):
                share(col,o)
        for frame,label,eye,at,lens in clip['shots']:
            data=bpy.data.cameras.new(label)
            data.lens=lens
            data.clip_start=max(.04,(Vector(eye)-Vector(at)).length/87)
            data.clip_end=680
            cam=add(cameras,'CAM '+str(frame).zfill(4)+' · '+label,data)
            cam.location=eye
            cam.rotation_euler=(Vector(at)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
            if label=='高架连廊':
                for tick,dx in clip['dolly']:
                    cam.location.x=eye[0]+dx
                    cam.keyframe_insert(data_path='location',index=0,frame=tick)
                cam.animation_data.action[scope]=1
            marker=film.timeline_markers.new(label,frame=frame)
            marker.camera=cam
            if frame==1:film.camera=cam
    film.frame_set(1)
    print(film.name,film.frame_end,'frames,',len(film.timeline_markers),'camera cuts,',len(film.objects),'objects')
    bpy.context.window.scene=source
make_sequence(sequence)
