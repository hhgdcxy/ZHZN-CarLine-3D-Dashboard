# Outdoor finishes and plan geometry shared by the campus asset packs. Layout dimensions are in metres.
palette({
    'road': ('49545e',.83), 'course': ('3e4752',.88), 'paving': ('a6afb3',.82),
    'kerb': ('d0d6d5',.68), 'asphalt': ('77828a',.86), 'zinc': ('c4cdd1',.42,.45),
    'enamel': ('f2f4f4',.41,.21), 'facade': ('ced8db',.51,.21), 'spandrel': ('648596',.239,.36),
    'solar': ('264463',.23,.46), 'panel': ('245681',.25,.39),'mullion': ('a2bcca',.42,.41),
    'water': ('4eafbb',.22,.07), 'lawn': ('84a873',.93), 'sward': ('759f68',.87),
    'bark': ('745e4c',.86), 'crown': ('3e7754',.92), 'leaf': ('68a160',.94), 'lightleaf': ('8bb860',.91),
    'grass': ('4b8c61',.87), 'stripe': ('f7f6ed',.67), 'vermilion': ('e35a37',.51),
    'plinth': ('263c50',.36,.37),'turquoise': ('16baac',.43,.15),'marking': ('fac231',.5),
    'ceiling': ('d4e3e9',.45,.09), 'pressed': ('b1c1cf',.32,.71), 'primer': ('adb5bc',.57,.21),
    'oxide': ('b36337',.57,.47), 'seal': ('2a3744',.51,.19),'midnight': ('193348',.25,.49)
})
def flat(points,z,m):
    face([vertex((x,y,z)) for x,y in points],m)
def pad(x,y,z,w,h,m):
    flat([(x+i*w*.5,y+j*h*.5) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))],z,m)
def stripe(a,b,z,width,m):
    v=Vector(b)-Vector(a)
    n=Vector((-v.y,v.x)).normalized()*(width/2)
    flat([Vector(a)-n,Vector(b)-n,Vector(b)+n,Vector(a)+n],z,m)
def arrow(x,y,a,length=3.4,z=.019,m='stripe'):
    pts=[(-.5,-.064),(.07,-.064),(.07,-.203),(.5,0),(.07,.203),(.07,.064),(-.5,.064)]
    flat([(x+length*(u*cos(a)-v*sin(a)),y+length*(u*sin(a)+v*cos(a))) for u,v in pts],z,m)
def dash(a,b,z=.02,w=.17,m='stripe',step=6.,frac=.54):
    length=(Vector(b)-Vector(a)).length
    n=max(1,round(length/step))
    d=(Vector(b)-Vector(a))/n
    for i in range(n):
        stripe(Vector(a)+(i+.5-.5*frac)*d,Vector(a)+(i+.5+.5*frac)*d,z,w,m)
def crosswalk(x,y,width=11,angle=0):
    for j in range(14):
        v=(j-6.5)*width/14
        box((x-v*sin(angle),y+v*cos(angle),.017),(3.55,width/24,.009),'stripe',rot=Matrix.Rotation(angle,3,'Z'))
def chevrons(x,y,z,w,depth,step=.38,base='graphite',mark='yellow'):
    box((x,y,z),(w,depth,.23),base)
    count=max(1,int((w-.17)/step))
    for j in range(count):
        px=x+(j-(count-1)*.5)*step
        prism([(px-.171,z-.113),(px-.011,z-.113),(px+.171,z+.113),(px+.011,z+.113)],.008,y-depth*.5-.003,mark)
def handrail(x,y,z,w,axis=0,h=1.04,m='safety'):
    sections=max(1,round(w/1.54))
    for j in range(sections+1):
        d=w*(j/sections-.5)
        box((x+d*(1-axis),y+d*axis,z+h/2),(.05,.05,h),m)
    for dz in (h*.51,h):
        box((x,y,z+dz),(.054+w*(1-axis),.054+w*axis,.054),m)
def pilaster(x,y,z,height,width=.24):
    box((x,y,z+height/2),(width,width,height),'iron')
    for i in range(6):
        box((x,y,z+.145+i*.29),(width+.021,width+.021,.29),'yellow' if i%2 else 'graphite')
    box((x,y,z+.041),(width+.163,width+.162,.082),'graphite')
