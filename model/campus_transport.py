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
        # Follow the belt and roof curvature; straight bars cut through the quarter windows.
        for x0,x1 in ((-1.94,-1.371),(-.156,-.115),(1.12,1.311)):
            strip=[]
            for t in (0,.25,.5,.75,1):
                row=[]
                for dx in (-.039,.039):
                    q=x1+(x0-x1)*t+dx
                    row.append((q,side*((width(q)-.053)*(1-t)+roofW(q)*t+.011),belt(q)*(1-t)+(top(q)-.044)*t))
                strip.append(row)
            surf(strip,'paint' if x1!=-.115 else 'graphite',False,False,True,side>0)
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
    # Match the EV charge flap centre on the right rear quarter, even when a parked car swaps LOD.
    cx=-1.986
    for z,h,m,d in ((.699,.214,'graphite',.002),(.699,.185,'paint',.005)):
        a=.133 if m=='graphite' else .119
        surf([[(x,-width(x)-d,z-h/2),(x,-width(x)-d,z+h/2)] for x in (cx-a,cx,cx+a)],m,False,False,True,True)
    box((0,0,.346),(4.633,1.53,.349),'graphite')
    for side in (-1,1):
        x=2.414*side
        box((x,0,.438 if side>0 else .543),(.13,1.369,.499 if side>0 else .758),'paint')
        if side>0:
            box((x+.072,0,.396),(.03,1.104,.216),'midnight')
            box((x+.091,0,.421),(.015,.423,.114),'turquoise')
        else:
            box((x-.072,0,.551),(.029,.503,.163),'graphite')
            box((x-.091,0,.552),(.015,.423,.114),'turquoise')
            box((x-.061,0,.224),(.073,1.299,.116),'graphite')
            for s in (-1,1):box((x-.079,s*.556,.312),(.038,.196,.041),'red')
        box((x+.073*side,0,.647 if side>0 else .828),(.038,1.381,.058),'ice' if side>0 else 'ruby')
        for s in (-1,1):
            # Wrap the running light around the curved bumper instead of burying it in the body.
            h=.647 if side>0 else .828
            rows=[[(x+side*.089,s*.675,h+dz) for dz in (-.029,.029)]]
            for u in (2.451,2.347,2.234,2.124):
                rows.append([(side*u,s*(width(side*u)+.012),h+(2.451-u)*.175+dz) for dz in (-.029,.029)])
            surf(rows,'ice' if side>0 else 'ruby',False,False,True,s*side<0)
stock_body()
group('StockEV')

# A single lot and a dual gun DC pedestal. Charging cars reverse into the bay, facing south.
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
box((0,3.137,1.192),(.474,.002,.337),'midnight',.011,1)
box((0,3.156,1.762),(.553,.072,.073),'paint',.019)
for s in (-1,1):
    for j in range(9):
        face([vertex((s*.419,3.498+a,.509+j*.078+b)) for a,b in ((-.17,-.014),(.17,-.014),(.17,.014),(-.17,.014))],'graphite',rev=s<0)
    box((s*.445,3.488,1.483),(.134,.212,.222),'iron',.038)
    if s>0:
        pipe(bez((s*.413,3.495,.573),(s*.763,3.25,.077),(s*.865,3.269,1.269),(s*.474,3.414,1.47))[::2],.034,'black')
box((0,3.157,1.507),(.354,.048,.066),'satin')
box((-.151,3.15,.954),(.178,.054,.135),'black')
rod((.173,3.173,.957),(.173,3.101,.957),.083,'yellow',8)
rod((.173,3.106,.957),(.173,3.068,.957),.054,'red',8)
box((0,3.478,2.132),(.844,.591,.066),'navy')
group('ChargeStand')
# Keypad, card reader, status light strip and the emergency-stop escutcheon.
# The near-field insert shares the pedestal pivot, not the floor markings.
for side in (-1,1):
    for z in (.742,1.884):
        bolt((side*.309,3.174,z),(0,-1,0),.011)
    box((side*.316,3.17,1.285),(.014,.012,.911),'satin')
for i in range(8):
    box((-.224+i*.064,3.136,1.762),(.021,.011,.054),'seal')
for j in range(3):
    arc=[(-.173+.015*j+(.034+.006*j)*cos(t),3.119,.954+(.034+.006*j)*sin(t)) for t in series(-.876,.876,9)]
    pipe(arc,.0028,'zinc',5)
turned((.173,3.097,.957),(0,-1,0),.019,.066,.049,'black',24)
rod((.173,3.07,.957),(.173,3.058,.957),.036,'ruby',24)
for j in range(6):
    box((-.157+.063*j,3.131,1.507),(.031,.011,.021),'iron',.004,1)
group('D_ChargeStand')
# The plug points along +X into (-1.986, -width, .699) after yaw -pi/2 and a .017 m lift.
# Route around the yellow bollard and the end bay's canopy post at (-1.225, 2.425).
port=(-width(-1.986)-.002,1.986,.716)
waypoints=[(-.418,3.513,.57),(-.766,3.489,.567),(-1.391,3.328,.211),(-1.475,2.919,.199),
           (-1.54,2.587,.182),(-1.498,1.782,.164),(-1.323,1.805,.322),
           (-1.221,1.813,.395),(-1.182,1.895,.463),(-1.152,1.945,.512)]
lead=[]
for j in (0,3,6):lead.extend(bez(*waypoints[j:j+4])[:-1:3])
pipe(lead+[waypoints[-1]],.033,'graphite',7)
rod((-.449,3.515,.57),(-.597,3.497,.549),.058,'graphite',9)
rod(waypoints[-1],(-1.109,1.986,.703),.049,'graphite',10)
# The inlet recess and hinged flap belong to the connected-state mesh, keeping idle cars closed.
surf([[(-width(-u)-.012,u,.716+h) for h in (-.076,.076)] for u in (1.883,1.986,2.089)],'graphite')
rod((-.974,1.881,.647),(-.974,1.881,.785),.014,'iron',7)
box((-1.059,1.824,.716),(.207,.019,.154),'seal',rot=Matrix.Rotation(.582,3,'Z'))
lathe(port,(-1,0,0),[(-.018,.071),(.012,.074),(.028,.057),(.052,.073),(.132,.073),(.204,.056),(.218,.038)],'graphite',10)
lathe(port,(-1,0,0),[(.048,.075),(.082,.075)],'turquoise',12)
turned((port[0]-.064,port[1],port[2]),(-1,0,0),.013,.077,.067,'paint',28)
box((-1.071,1.986,.789),(.084,.046,.023),'satin')
group('ChargeLead')
# The collar's circular bands are perpendicular to the plug axis. The cable
# bends into an inclined handle with a strain-relief boot at the lower end.
for dx,w,r,m in ((.032,.012,.068,'rubber'),(.047,.009,.077,'nickel'),
                 (.084,.008,.077,'iron'),
                 (.098,.017,.076,'titanium'),(.136,.006,.0756,'rubber')):
    turned((port[0]-dx,port[1],port[2]),(-1,0,0),w,r,r-.009,m,28)
lathe(port,(-1,0,0),[(.107,.0748),(.119,.076),(.137,.074),(.188,.064),(.21,.055),(.22,.042),(.222,.032)],'enamel',32,True,False)
turned((port[0]-.222,port[1],port[2]),(-1,0,0),.009,.034,.023,'titanium',24)
rod((port[0]-.219,port[1],port[2]),(port[0]-.228,port[1],port[2]),.023,'seal',24)
for offset in (-.009,0,.009):
    box((port[0]-.229,1.986+offset,.716),(.002,.003,.017),'zinc',rot=Matrix.Rotation(-.35,3,'X'))
handle=Vector((-1.109,1.986,.703))-Vector(waypoints[-1])
for j in range(7):
    c=Vector(waypoints[-1])+handle*(.043+j*.091)
    lathe(c,handle,[(-.004,.049),(-.003,.0515),(.003,.0515),(.004,.049)],'tyre',16,True,False)
for j in range(4):
    c=Vector(waypoints[-1]).lerp(Vector(lead[-2]),.026+j*.086)
    rod(c,c+(Vector(lead[-2])-Vector(waypoints[-1])).normalized()*.009,.043-j*.0015,'rubber',16)
box((-1.071,1.986,.802),(.074,.038,.013),'rubber',.005)
for j in range(5):
    box((-1.095+.012*j,1.986,.809),(.005,.034,.003),'iron')
for s in (-1,1):
    bolt((-1.073,1.986+s*.074,.717),(0,s,0),.0051)
# Body-coloured outer surface and moulded inner liner of the swing-open cover.
swing=Matrix.Rotation(.582,3,'Z')
for h,m in [(-.009,'paint'),(.009,'rubber')]:
    p=Vector((-1.059,1.824,.716))+swing@Vector((0,h,0))
    box(p,(.206,.007,.154),m,.016,1,swing,4)
# A narrow rubber perimeter covers the seam on the closed painted flap.
rim=[(-width(-1.986-u)-.011,1.986+u,.716+h) for u,h in rect(.104,.077,.016,4)]
pipe(rim+[rim[0]],.009,'rubber',8)
rim=[Vector((-1.059,1.824,.716))+swing@Vector((u,.014,h)) for u,h in rect(.087,.061,.014,4)]
pipe(rim+[rim[0]],.003,'iron',6)
hinge=Vector((-1.059,1.824,.716))+swing@Vector((0,.014,0))
rod(hinge,hinge+swing@Vector((0,.004,0)),.039,'iron',24)
rod(hinge,hinge+swing@Vector((0,.006,0)),.035,'black',24)
for z in (.668,.769):
    rod((-.978,1.88,z),(-.978,1.88,z+.022),.015,'nickel',12)
group('D_ChargeLead')
for s in (-1,1):
    x=s*7.625
    for y in (-2.08,2.425):
        pilaster(x,y,.017,3.686,.144)
        beam((x,y,2.749),(x-1.05*s,y,3.612),.161,.147,'zinc')
    box((x,0,3.611),(.163,5.483,.216),'iron')
    # String inverter, cable tray and rainwater downpipe are clear of the end parking bays.
    box((x,.174,1.347),(.211,.842,2.611),'iron')
    box((x,.174,1.616),(.252,.862,1.159),'enamel')
    box((x,-.272,1.864),(.189,.042,.165),'graphite')
    box((x,-.297,1.862),(.137,.018,.059),'green')
    box((x,.174,3.048),(.119,.163,.893),'satin')
    rod((x+s*.156,-2.08,.063),(x+s*.156,-2.08,3.705),.063,'satin',7)
    for z in (.422,2.548,3.678):
        box((x+s*.144,-2.08,z),(.232,.159,.062),'iron')
for y in (-2.144,0,2.144):box((0,y,3.668),(16.041,.159,.263),'iron')
box((0,-2.763,3.617),(16.157,.284,.561),'midnight')
box((0,-2.937,3.888),(16.186,.153,.088),'turquoise')
box((0,-1.133,3.573),(15.371,.177,.156),'iron')
for j in range(5):box(((j-2)*3.2,-1.133,3.476),(2.793,.094,.063),'ice')
group('ChargeShelter')

# Twin-deck transporter with a cab ahead of the decks. Slots at -5.25, 0 and +5.25 metres.
box((1.26,0,.714),(18.595,2.152,.333),'iron')
for s in (-1,1):
    for x in (-6.51,-5.291,-4.071,6.834,9.57):
        rod((x,.695*s,.475),(x,1.279*s,.475),.476,'tyre',18)
        rod((x,1.27*s,.475),(x,1.291*s,.475),.29,'satin',16)
        rod((x,1.291*s,.475),(x,1.328*s,.475),.121,'iron',10)
        for j in range(8):
            a=j*pi/4
            face([vertex((x+.213*cos(a)+.038*cos(t*pi/3),s*1.294,.475+.213*sin(a)+.038*sin(t*pi/3))) for t in range(6)],'graphite',rev=s>0)
    box((1.144,1.089*s,.567),(8.364,.24,.48),'zinc',.034)
    for j in range(8):box((-2.351+j*1.003,s*1.223,.568),(.148,.045,.478),'iron')
for z in (.981,3.095):
    box((0,0,z),(15.974,2.69,.159),'iron')
    for s in (-1,1):
        box((0,s*1.354,z+.051),(16.073,.131,.261),'paint')
        box((0,s*.861,z+.089),(15.922,.554,.027),'zinc')
        for u in (-1,1):
            dash((-7.891,s*.861+u*.161),(7.891,s*.861+u*.161),z+.1033,.054,'iron',.314,.43)
        for slot in (-5.25,0,5.25):
            for axle in (-1,1):
                # A chock behind the rear wheels and ahead of the fronts, outside the tyre patch.
                q=slot+axle*1.861
                prism([(q-.091,z+.103),(q+.091,z+.103),(q+.062,z+.212),(q-.062,z+.212)],.328,s*.862,'safety')
        for j in range(24):
            face([vertex((-7.667+j*.666+a,s*1.421,z+.071+b)) for a,b in ((-.16,-.035),(.16,-.035),(.16,.035),(-.16,.035))],'white' if j%2 else 'red',rev=s>0)
    for x in (-7.966,-2.634,2.634,7.966):
        for s in (-1,1):
            box((x,s*1.33,z+1.018),(.119,.138,2.107 if z<2 else 1.939),'paint')
            beam((x,s*1.336,z+1.753),(x+.918*int(1 if x<0 else -1),s*1.336,z+.122),.094,.092,'paint')
for s in (-1,1):
    box((0,s*1.347,5.032),(16.112,.127,.137),'paint')
    for j in (-1,1):
        # Hydraulic lifting jacks on the outboard faces of the load-bearing posts.
        p=Vector((4.997*j,s*1.506,1.173))
        q=Vector((2.623*j,s*1.506,3.069))
        rod(p,p.lerp(q,.622),.092,'paint',10)
        rod(p.lerp(q,.607),p.lerp(q,.666),.102,'graphite',10)
        rod(p.lerp(q,.666),q,.054,'chrome',10)
        for end in (p,q):
            rod((end.x,s*1.356,end.z),(end.x,s*1.619,end.z),.129,'iron',10)
            rod((end.x,s*1.615,end.z),(end.x,s*1.647,end.z),.069,'yellow',8)
        for z in (1.617,2.719,3.713,4.796):
            box((j*2.634,s*1.414,z),(.099,.044,.204),'amber')
    # Stowed ramp rails remain inside the small inter-carrier gap on the dispatch lane.
    box((-8.119,s*1.145,1.917),(.196,.212,1.599),'iron')
    box((-8.237,s*1.145,1.987),(.067,.159,1.469),'zinc')
    for i in range(4):
        box((-8.284,s*1.144,1.466+i*.344),(.047,.171,.142),'red')
    box((-4.877,s*1.399,.379),(.926,.096,.248),'graphite')
    box((-4.877,s*1.462,.382),(.677,.041,.073),'amber')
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
    box((9.228,s*1.258,1.944),(.341,.081,.083),'graphite')
    box((9.478,s*1.217,2.867),(.109,.056,.909),'enamel')
    box((10.923,s*1.122,1.462),(.079,.168,.129),'amber')
    box((8.337,s*1.22,2.825),(.211,.126,1.831),'paint')
    box((9.851,s*.953,3.698),(.426,.176,.091),'amber')
    beam((10.805,s*1.059,2.478),(10.818,s*.194,2.943),.041,.039,'black')
    box((10.83,s*.629,2.756),(.041,.037,.517),'black',rot=Matrix.Rotation(-s*1.065,3,'X'))
    for z in (.751,.982):
        box((10.354,s*1.224,z),(.552,.201,.084),'zinc')
box((9.307,0,3.773),(1.336,1.436,.209),'zinc')
for j in range(7):box((8.841+j*.151,0,3.886),(.069,1.061,.029),'iron')
for j in range(6):box((10.913,0,1.331+j*.128),(.111,1.243,.078),'navy')
box((10.972,0,.804),(.192,2.447,.332),'iron')
box((11.078,0,.849),(.051,.587,.181),'yellow')
group('Hauler')
export_parts('campus_transport')
