# Screen-size proxies only. Native assembly scenes and inspection shots always
# instance the editable full-resolution meshes. No animation or pivot changes.
for key,ratio in {'Shell':.52,'Cockpit':.44,'Seats':.32,'RobotBase':.5,
                  'RobotFore':.39,'RobotLink':.42,'RobotSocket':.51,
                  'Operator':.43,'Technician':.43,'Truck':.61}.items():
    source=sc.objects['04_'+key]
    ob=bpy.data.objects.new('04_L_'+key,source.data)
    sc.collection.objects.link(ob)
    mod=ob.modifiers.new('Distance','DECIMATE')
    mod.ratio=ratio
    mod.use_collapse_triangulate=True
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    geo=bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    ob.modifiers.clear()
    ob.data=geo
    geo.name=ob.name+'_mesh'
    ob['ev04']=1
    ob['source']=source.name
    objects.append(ob)
# Explicit low-poly radial loops prevent wobble from uneven edge collapse.
lathe((0,0,0),(0,1,0),[(-.102,.25),(-.119,.322),(-.084,.365),
      (.085,.365),(.119,.324),(.121,.252)],'tyre',28,True,False)
lathe((0,0,0),(0,1,0),[(-.113,.253),(.118,.255),(.125,.236),
      (.099,.223),(-.11,.223)],'satin',24,True,False)
rod((0,.079,0),(0,.127,0),.07,'iron',12)
rod((0,.122,0),(0,.129,0),.034,'chrome',10)
for i in range(10):
    a=i*2*pi/10
    beam((.054*cos(a),.102,.054*sin(a)),(.237*cos(a+.103),.116,.237*sin(a+.103)),.024,.023,'chrome')
    beam((.143*cos(a+.07),.106,.143*sin(a+.07)),(.228*cos(a-.135),.111,.228*sin(a-.135)),.013,.014,'iron')
group('L_Wheel')
export_parts('distance')
