# Place real, editable-in-source lettering on arbitrary surfaces. The stock Blender
# font is triangulated here because the web renderer batches untextured meshes.
glyphs={}
def lettering(label,point,w,h,material,relief=0.0):
    key=(label,relief>0)
    if key not in glyphs:
        curve=bpy.data.curves.new('EV type master',type='FONT')
        curve.align_x='CENTER'
        curve.align_y='CENTER'
        curve.body=label
        curve.resolution_u=3
        curve.extrude=.024 if relief else 0
        obj=bpy.data.objects.new('EV type master',curve)
        sc.collection.objects.link(obj)
        try:
            bpy.context.view_layer.update()
            mesh=obj.to_mesh()
            mesh.calc_loop_triangles()
            coords=[v.co.copy() for v in mesh.vertices]
            lo=[min(v[i] for v in coords) for i in range(3)]
            hi=[max(v[i] for v in coords) for i in range(3)]
            pts=[tuple((v[i]-lo[i])/max(1e-8,hi[i]-lo[i])-(.5 if i<2 else 0) for i in range(3)) for v in coords]
            glyphs[key]=(pts,[tuple(t.vertices) for t in mesh.loop_triangles])
        finally:
            obj.to_mesh_clear()
            bpy.data.objects.remove(obj,do_unlink=True)
            bpy.data.curves.remove(curve)
    coords,polys=glyphs[key]
    ids=[vertex(point(u*w,v*h,t*relief)) for u,v,t in coords]
    for a,b,c in polys:
        face((ids[a],ids[b],ids[c]),material)
