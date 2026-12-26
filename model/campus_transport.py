# A profile-derived far vehicle with independent paint. Uses the very same roof, belt and wheelbase as the detailed EV.
def stock_body():
    xs=sorted(set(series(-2.46,2.46,26)+[a+s*.403 for a in (-1.48,1.48) for s in (-1,1)]+[-1.971,-.166,-.066,1.291]))
    for side in (-1,1):
        skirt=[]
        for x in xs:
            w=width(x)
            z=belt(x)
            skirt.append([(x,side*(w+delta),height) for delta,height in [(-.043,arch(x)),(.001,.48*arch(x)+.52*z),(-.018,z-.057),(-.053,z)]])
        surf(skirt,'paint',False,False,True,side<0)
        for x0,x1,m in [(-2.46,-1.68,'paint'),(-1.68,-1.431,'midnight'),(-1.431,-.159,'midnight'),(-.159,-.103,'seal'),(-.103,1.157,'midnight'),(1.157,2.46,'paint')]:
            rows=[[(x,side*(width(x)-.053),belt(x)),(x,side*roofW(x),top(x)-.044)] for x in series(x0,x1,7)]
            surf(rows,m,False,False,True,side<0)
        for x0,x1 in ((-1.94,-1.371),(-.156,-.115),(1.12,1.311)):
            beam((x1,side*(width(x1)-.046),belt(x1)),(x0,side*roofW(x0),top(x0)-.043),.047,.04,'paint' if x1!=-.115 else 'graphite')
        points=[(x,side*roofW(x),top(x)-.043) for x in series(-1.976,1.312,11)]
        for a,b in zip(points,points[1:]):beam(a,b,.047,.039,'paint')
        for x in (-.909,.135):
            box((x,side*width(x),.781),(.163,.02,.037),'satin')
            beam((x-.143,side*.912,.212),(x-.147,side*(width(x-.147)-.036),.954),.015,.014,'iron')
        box((.841,side*1.016,1.031),(.169,.232,.085),'paint')
        box((0,.896*side,.171),(2.204,.085,.063),'graphite')
        for axle in (-1.48,1.48):
            # Concentric tyre, rim lip, hub and swept spokes.
            rod((axle,.684*side,.365),(axle,.957*side,.365),.365,'tyre',16)
            rod((axle,.95*side,.365),(axle,.97*side,.365),.244,'iron',14)
            rod((axle,.97*side,.365),(axle,.977*side,.365),.081,'aluminium',8)
            for k in range(7):
                a=pi*2*k/7
                beam((axle+.054*cos(a),.982*side,.365+.054*sin(a)),(axle+.239*cos(a+.19),.981*side,.365+.239*sin(a+.19)),.035,.028,'zinc')
    for x0,x1,m in [(-2.46,-1.962,'paint'),(-1.962,-.817,'midnight'),(-.817,.305,'paint'),(.305,1.298,'midnight'),(1.298,2.46,'paint')]:
        surf([[(x,roofW(x)*u,top(x)-.044*u*u) for u in (-1,-.66,0,.66,1)] for x in series(x0,x1,7)],m,False,False,True,True)
    box((0,0,.346),(4.633,1.53,.349),'graphite')
    for side in (-1,1):
        x=2.414*side
        box((x,0,.438 if side>0 else .543),(.13,1.369,.499 if side>0 else .758),'paint')
        box((x+.072*side,0,.396),(.03,1.104,.216),'midnight')
        box((x+.091*side,0,.421),(.015,.423,.114),'turquoise')
        box((x+.073*side,0,.647 if side>0 else .828),(.038,1.381,.058),'ice' if side>0 else 'ruby')
        for s in (-1,1):
            beam((x,s*.666,belt(x)-.064),(side*2.124,s*.91,belt(side*2.124)-.064),.055,.057,'ice' if side>0 else 'ruby')
stock_body()
group('StockEV')

# A single lot and a dual gun DC pedestal. Bay spacing 3.2 m. Cars face north.
for side in (-1,1):pad(1.6*side,0,.021,.108,6.322,'stripe')
pad(0,3.118,.021,3.223,.105,'stripe')
for s in (-1,1):
    box((s*.842,2.011,.093),(.631,.198,.186),'graphite',.031)
    box((s*.842,2.009,.191),(.271,.198,.018),'yellow')
group('LotSpace')
pad(0,0,.008,3.057,6.155,'jade')
flat([(-.261,-1.768),(.615,-1.768),(.071,-2.229),(.451,-2.229),(-.588,-3.014),(-.19,-2.395),(-.593,-2.395)],.029,'white')
for s in (-1,1):
    pad(s*1.427,.099,.024,.082,5.404,'white')
    rod((s*.923,2.901,0),(s*.923,2.901,.662),.073,'yellow',9)
    rod((s*.923,2.901,.336),(s*.923,2.901,.457),.074,'iron',9)
box((0,3.446,.139),(1.234,.937,.278),'kerb',.098)
box((0,3.493,1.153),(.831,.554,1.933),'enamel',.097)
box((0,3.217,1.349),(.707,.081,1.337),'graphite',.076,1)
box((0,3.167,1.192),(.517,.05,.391),'screen',.033,1)
for j in range(5):box((-.168+j*.084,3.135,1.163),(.057,.017,.109),'green' if j<4 else 'satin')
box((0,3.156,1.762),(.553,.072,.073),'paint',.019)
for s in (-1,1):
    for j in range(9):box((s*.417,3.498,.509+j*.078),(.03,.341,.027),'graphite')
    box((s*.445,3.488,1.483),(.134,.212,.222),'iron',.038)
    if s<0:
        pipe(bez((s*.413,3.495,.573),(s*.763,3.25,.077),(s*.865,3.269,1.269),(s*.474,3.414,1.47)),.034,'black')
group('ChargeStand')
# The right pedestal cable reaches the nose-side charge port.
p1=bez((.418,3.513,.57),(1.633,3.417,.082),(1.339,1.464,.325),(1.019,1.717,.678))
pipe(p1,.033,'graphite',9)
rod((1.116,1.654,.596),(.966,1.757,.729),.067,'graphite',9)
rod((1.047,1.696,.65),(.984,1.749,.714),.072,'turquoise',9)
group('ChargeLead')
for s in (-1,1):
    x=s*7.625
    for y in (-2.08,2.126):
        pilaster(x,y,.017,3.686,.161)
        beam((x,y,2.749),(x-1.05*s,y,3.612),.161,.147,'zinc')
    box((x,0,3.611),(.163,5.483,.216),'iron')
for y in (-2.425,0,2.425):box((0,y,3.668),(16.041,.159,.263),'iron')
box((0,-2.763,3.617),(16.157,.284,.561),'midnight')
box((0,-2.937,3.888),(16.186,.153,.088),'turquoise')
for j in range(5):box(((j-2)*3.2,-1.133,3.476),(2.793,.094,.063),'ice')
group('ChargeShelter')

# Twin-deck transporter with a cab ahead of the decks. Slots at -5.25, 0 and +5.25 metres.
box((1.26,0,.714),(18.595,2.152,.333),'iron')
for s in (-1,1):
    for x in (-6.51,-5.291,-4.071,6.834,9.57):
        rod((x,.695*s,.475),(x,1.279*s,.475),.476,'tyre',18)
        rod((x,1.27*s,.475),(x,1.291*s,.475),.29,'satin',16)
        rod((x,1.291*s,.475),(x,1.328*s,.475),.121,'iron',10)
    box((1.144,1.089*s,.567),(8.364,.24,.48),'zinc',.034)
    for j in range(8):box((-2.351+j*1.003,s*1.223,.568),(.148,.045,.478),'iron')
for z in (.981,3.095):
    box((0,0,z),(15.974,2.69,.159),'iron')
    for s in (-1,1):
        box((0,s*1.354,z+.051),(16.073,.131,.261),'paint')
        box((0,s*.861,z+.089),(15.922,.554,.027),'zinc')
        for j in range(24):
            box((-7.667+j*.666,s*1.429,z+.071),(.319,.025,.071),'white' if j%2 else 'red')
    for x in (-7.966,-2.634,2.634,7.966):
        for s in (-1,1):
            box((x,s*1.33,z+1.018),(.119,.138,2.107 if z<2 else 1.939),'paint')
            beam((x,s*1.336,z+1.753),(x+.918*int(1 if x<0 else -1),s*1.336,z+.122),.094,.092,'paint')
for s in (-1,1):
    box((0,s*1.347,5.032),(16.112,.127,.137),'paint')
    for j in (-1,1):
        beam((4.997*j,s*1.36,1.271),(2.623*j,s*1.363,2.973),.126,.126,'satin')
    box((-8.075,s*.89,.882),(.183,.49,.166),'ruby')
    box((-8.011,s*.851,1.1),(.473,.536,.089),'yellow')
box((9.557,0,1.743),(2.688,2.454,1.592),'enamel',.17,1)
box((9.576,0,2.737),(2.401,2.411,1.143),'midnight',.239,1)
box((9.471,0,3.44),(2.662,2.481,.493),'enamel',.135)
box((8.402,0,2.941),(.689,2.45,1.251),'enamel',.097)
for s in (-1,1):
    box((9.446,1.239*s,2.147),(2.373,.056,.167),'paint')
    beam((10.471,s*1.221,2.429),(10.74,s*1.527,2.267),.067,.076,'black')
    box((10.754,s*1.504,2.329),(.214,.163,.528),'graphite',.037)
    box((10.914,s*.925,1.231),(.116,.493,.236),'ice',.046)
    box((9.327,s*1.229,1.718),(1.176,.068,.179),'iron')
for j in range(6):box((10.913,0,1.331+j*.128),(.111,1.243,.078),'navy')
box((10.972,0,.804),(.192,2.447,.332),'iron')
box((11.078,0,.849),(.051,.587,.181),'yellow')
group('Hauler')
export_parts('campus_transport')
