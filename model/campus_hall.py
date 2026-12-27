# North production halls, removable facades, roof lighting, rooftop equipment and assembly visitor entrance.
def entrance(x,y,w=6,h=4.793,open_gate=False):
    box((x,y-.143,h+.321),(w+.871,.42,.64),'iron')
    for s in (-1,1):
        pilaster(x+s*(w*.5+.174),y-.153,0,h+.184,.328)
        for i in range(2):
            q=x+s*(w*.5+.35+i*.4)
            rod((q,y-.799,.013),(q,y-.799,1.185),.11,'safety',8)
            for k in range(2):rod((q,y-.799,.31+k*.45),(q,y-.799,.496+k*.45),.114,'graphite',8)
    if not open_gate:
        box((x,y-.182,h*.5),(w,.161,h),'zinc')
        for j in range(15):box((x,y-.273,.19+j*(h-.34)/14),(w,.052,.035),'satin')
        for i in range(4):box((x+(i-1.5)*w*.21,y-.296,h*.617),(w*.169,.062,.531),'spandrel',.067,1)
    else:
        for i in range(2):box((x,y-.174,h-.166-i*.351),(w,.187,.326),'zinc')
    box((x,y-1.122,h+.817),(w+1.063,2.256,.199),'iron')
    box((x,y-2.26,h+.833),(w+1.123,.119,.226),'paint')
    for k in (-1,1):
        beam((x+k*w*.458,y-.251,h+.128),(x+k*w*.458,y-1.89,h+.725),.101,.09,'satin')
        # Suspended canopy stays, loading lights and a dock bumper either side of the shutter.
        beam((x+k*w*.376,y-.043,h+1.922),(x+k*w*.376,y-2.133,h+.908),.061,.061,'satin')
        box((x+k*w*.228,y-1.902,h+.691),(w*.307,.112,.079),'ice')
        box((x+k*(w*.5+.176),y-.359,.693),(.228,.172,1.064),'tread')
    box((x-w*.34,y-.37,h+.299),(w*.194,.05,.15),'green' if open_gate else 'ruby')
    q=x+w*.5+.176
    box((q,y-.357,2.193),(.259,.192,.619),'graphite')
    for k,m in enumerate(('green' if open_gate else 'seal','seal' if open_gate else 'ruby')):
        rod((q,y-.449,2.06+k*.256),(q,y-.493,2.06+k*.256),.083,m,8)

def curtain(x,y,z,w,h,side=-1):
    box((x,y,z),(w,.29,h),'spandrel')
    for t in (-1,1):
        box((x,y+side*.177,z+t*(h-.184)*.5),(w+.355,.36,.224),'enamel')
    for k in range(1,4):
        box((x,y+side*.159,z+h*(k/4-.5)),(w,.121,.098),'mullion')
    n=max(2,round(w/2.4))
    for j in range(n+1):
        box((x+w*(j/n-.5),y+side*.238,z),(.126,.246,h),'zinc')

def northlight(x,y,z,w):
    # A pitched monitor roof on a raised curb. Keep the two cap flashings proud of the glass.
    box((x,y,z+.156),(w,2.958,.359),'iron')
    box((x,y,z+.45),(w-.236,2.772,.279),'mullion')
    n=round(w/2.55)
    for s in (-1,1):
        r=Matrix.Rotation(-s*.352,3,'X')
        box((x,y+s*.712,z+.781),(w-.148,1.53,.091),'spandrel',rot=r)
        for j in range(n+1):
            box((x+(j/n-.5)*(w-.154),y+s*.729,z+.852),(.108,1.57,.089),'enamel',rot=r)
        box((x,y+s*1.442,z+.518),(w,.111,.168),'zinc')
        # The end gable closes the otherwise open cavity below the two pitched panels.
        face([vertex((x+s*(w*.5-.064),y+t,z+h)) for t,h in ((-1.415,.557),(1.415,.557),(0,1.076))],'facade',rev=s<0)
    box((x,y,z+1.086),(w,.184,.126),'enamel')

def roof_access(x,y,z):
    # Access bulkhead with a service door, weather louvre, walkway and parapet guard.
    box((x,y,z+.143),(4.386,4.856,.358),'iron')
    box((x,y,z+1.387),(4.179,4.622,2.568),'facade')
    box((x,y,z+2.701),(4.457,4.928,.222),'iron')
    box((x,y,z+2.813),(4.21,4.717,.047),'zinc')
    box((x-.997,y-2.333,z+1.314),(1.251,.09,2.184),'graphite')
    box((x-.997,y-2.391,z+1.316),(1.086,.071,2.065),'paint')
    box((x-.624,y-2.453,z+1.277),(.171,.076,.063),'chrome')
    box((x-.997,y-2.511,z+2.449),(.622,.247,.08),'ice')
    box((x+.957,y-2.341,z+1.788),(1.459,.117,1.116),'graphite')
    for j in range(6):
        box((x+.957,y-2.427,z+1.341+j*.18),(1.37,.139,.08),'zinc')
    box((x,y-3.004,z+.112),(4.341,1.176,.166),'fog')
    handrail(x+2.087,y-3.004,z+.196,1.175,1)
    handrail(x+.832,y-3.554,z+.196,2.51)

def air_handler(x,y):
    # Rooftop air handling equipment, with two insulated ducts ending in raised roof penetrations.
    box((x,y,14.547),(8.963,2.688,.251),'iron')
    box((x,y,15.53),(8.618,2.512,1.742),'facade')
    box((x,y,16.446),(8.858,2.677,.092),'zinc')
    box((x,y-1.276,16.195),(8.624,.073,.154),'paint')
    for k in range(7):
        q=x-4.23+k*1.41
        box((q,y-1.287,15.506),(.072,.083,1.722),'satin')
        box((q,y,16.516),(.077,2.649,.052),'enamel')
        if 0<k<5:box((q+.154,y-1.309,15.411),(.056,.074,.264),'iron')
    for s in (-1,1):
        q=x+s*3.521
        box((q,y-1.295,15.438),(1.177,.101,1.119),'iron')
        for j in range(5):box((q,y-1.377,14.965+j*.227),(1.116,.104,.089),'satin')
        q=x+s*8.089
        box((q,y,14.589),(1.902,1.748,.416),'iron')
        box((q,y,14.739),(1.614,1.442,.491),'zinc')
        box((x+s*6.051,y,15.385),(3.611,1.433,.822),'zinc')
        # 45-degree mitred sheet metal bend and compression bands.
        prism([(q+s*u,15.388+h) for u,h in ((-.241,-.411),(.801,-.411),(.801,-.142),(.207,.41),(-.241,.41))][::s],1.432,y,'zinc')
        for dx in (4.613,6.263,7.849):box((x+s*dx,y,15.39),(.089,1.491,.913),'satin')
        box((x+s*6.263,y,14.722),(.161,1.273,.644),'iron')

# Interior shell and grid on either side of the process conveyor.
box((0,0,-.202),(88.436,54.532,.4),'concrete')
for i in range(-10,11):pad(i*4,0,.002,.022,54,'epoxy')
for j in range(-6,7):pad(0,j*4,.002,88,.022,'epoxy')
for sy in (-1,1):
    pad(0,sy*8,.008,87.2,11.94,'epoxy')
    for side in (-1,1):
        pad(0,sy*8+side*5.966,.017,86.91,.094,'marking')
        dash((-43.6,sy*8+side*4.782),(43.6,sy*8+side*4.782),.022,.072,'stripe',3.2)
    pad(0,sy*15.475,.003,87,2.22,'aisle')
    for side in (-1,1):pad(0,sy*15.475+side*1.138,.014,87,.088,'safety')
    for dx in (-32,-11,11,32):
        for j in range(6):pad(dx-1.01+j*.383,sy*15.475,.013,.194,1.893,'stripe')
    for sx in (-1,1):
        pad(sx*23,sy*21.3,.008,37.75,7.628,'workzone')
        for j in (-1,1):
            pad(sx*23,sy*21.3+3.824*j,.014,37.82,.083,'yellow')
            pad(sx*23+18.9*j,sy*21.3,.014,.098,7.7,'yellow')
        for j in range(3):arrow(sx*23+j*7.65-7.65,sy*.618,0 if sy>0 else pi,2.584)
for i in range(8):dash((-43+i*11,0),(-33+i*11,0),.018,.092,'safety',2.821)
# Permanent north wall and light shelf.
box((0,26.951,4.306),(88.021,.265,8.612),'enamel')
box((0,26.951,12.791),(88.021,.265,.897),'enamel')
box((0,26.701,6.34),(87.98,.212,2.116),'spandrel')
box((0,26.643,4.912),(87.99,.272,.346),'paint')
box((0,26.401,8.438),(87.874,.194,.371),'paint')
box((0,27.151,7.94),(88,.219,1.256),'spandrel')
for j in range(23):
    x=-43.78+3.98*j
    box((x,26.489,4.079),(.228,.35,8.159),'facade')
    box((x,27.266,4.287),(.21,.29,8.574),'facade')
    if j%2==0:pilaster(x,26.31,.005,8.12,.24)
for x in (-36,-20,20,36):entrance(x,26.27,5,3.892)
# The north service gallery remains in the cutaway. Keep its lower edge above all loaded racks.
for i,m in enumerate(('blue','red','satin')):
    y=25.617+i*.253
    rod((-43.023,y,7.841),(43.023,y,7.841),.092,m,8)
    for s in (-1,1):
        q=s*(43.196+i*.231)
        pipe([(43.019*s,y,7.841),(q,y,7.698),(q,y,7.497),(q,y,.347)],.092,m,8)
        box((q,y,.318),(.241,.239,.323),'iron')
        for h in (1.791,4.936,7.218):
            rod((q,y,h),(q,y,h+.074),.132,'titanium',8)
for j in range(22):
    x=(j-10.5)*3.976
    box((x,25.917,7.694),(.151,1.209,.129),'iron')
    beam((x,26.602,7.132),(x,25.469,7.712),.087,.079,'satin')
    box((x,26.481,7.453),(.198,.206,.944),'zinc')
    if j%2:
        box((x,25.893,7.848),(.113,.963,.063),'titanium')
        box((x,25.89,7.997),(.117,.96,.068),'iron')
for s in (-1,1):
    # A grated inspection ledge under the return-air louvers and a fixed ladder at the end.
    box((s*32.123,25.943,8.196),(20.975,1.362,.163),'iron')
    box((s*32.123,25.943,8.298),(20.926,1.323,.047),'satin')
    handrail(s*31.52,25.319,8.321,19.437,0,.982)
    handrail(s*21.783,25.906,8.322,1.139,1,.982)
    box((s*32.123,25.254,8.384),(20.92,.047,.118),'safety')
    for j in range(18):pad(s*(22.289+j*1.157),25.919,8.328,.062,1.218,'iron')
    for x in (21.923,25.893,29.863,33.833,37.803,41.773):
        box((s*x,25.799,7.468),(1.933,.403,.216),'iron')
        box((s*x,25.784,7.346),(1.788,.264,.068),'ice')
        for q in (-1,1):box((s*x+q*.667,25.591,7.6),(.086,.13,.19),'zinc')
    for x in (24.796,31.898,38.966):
        q=s*x
        box((q,26.325,10.936),(5.574,.186,2.182),'paint')
        box((q,26.201,10.938),(5.379,.132,1.981),'iron')
        for i in range(8):
            box((q,26.086,10.143+i*.226),(5.177,.198,.102),'satin',rot=Matrix.Rotation(.378,3,'X'))
        for k in (-1,1):
            box((q+k*1.057,26.023,10.941),(.098,.237,1.963),'zinc')
        box((q,26.019,11.961),(5.493,.316,.092),'enamel')
    for x in (41.579,42.332):
        rod((x*s,25.264,.061),(x*s,25.264,9.271),.046,'safety',7)
        box((x*s,25.264,.054),(.223,.208,.113),'iron')
        for z in (1.308,3.479,5.65,7.19):
            box((x*s,25.89,z),(.083,1.207,.087),'iron')
    for j in range(25):
        z=.386+j*.318
        box((s*41.956,25.261,z),(.786,.061,.046),'safety')
    # Material-coded service drops, wall cabinets and supply isolation valves.
    for x in (11.133,28.026):
        q=s*x
        box((q,26.388,1.487),(1.844,.498,2.838),'iron')
        box((q,26.083,1.496),(1.725,.177,2.682),'enamel')
        box((q,25.98,1.502),(.051,.074,2.631),'iron')
        box((q,26.088,2.909),(1.875,.418,.103),'paint')
        for k in (-1,1):
            box((q+k*.144,25.947,1.387),(.056,.111,.327),'graphite')
            box((q+k*.455,25.974,2.163),(.482,.097,.244),'navy')
            box((q+k*.455,25.913,2.166),(.324,.043,.121),'turquoise')
            for j in range(4):box((q+k*.445,25.965,.563+j*.097),(.549,.068,.042),'satin')
            rod((q+k*.481,26.219,2.917),(q+k*.481,26.219,4.444),.038,'satin',7)
        for k,m in enumerate(('blue','red')):
            a=q+s*(1.144+k*.277)
            y=25.721+k*.219
            pipe([(a,y,7.836),(a,y,7.127),(a,26.002,6.845),(a,26.002,.25)],.066,m,8)
            for h in (1.188,1.509,3.282,5.789):
                rod((a,26.002,h),(a,26.002,h+.098),.095,'iron',8)
            rod((a,26.014,1.394),(a,25.762,1.394),.044,'iron',7)
            box((a,25.744,1.394),(.192,.059,.064),'safety')
            box((a,26.002,.216),(.191,.192,.266),'iron')
    for x in (20,36):
        # Gate number plaques, status lights and paired overhead cameras.
        q=x*s
        box((q,25.996,5.201),(2.077,.326,.46),'iron')
        box((q,25.806,5.218),(1.891,.069,.304),'paint')
        for k in (-1,1):
            box((q+k*.731,25.743,5.219),(.228,.063,.133),'ice')
        box((q,25.716,5.21),(.664,.217,.163),'navy')
        box((q,25.581,5.217),(.411,.064,.079),'green')
        box((q-2.299,25.861,5.392),(.132,.914,.137),'zinc')
        box((q-2.299,25.452,5.267),(.317,.384,.218),'enamel')
        rod((q-2.299,25.289,5.267),(q-2.299,25.153,5.227),.092,'lens',9)
for j in range(23):
    x=(j-11)*3.893
    box((x,26.346,12.735),(.098,.221,.616),'zinc')
    if j%2==0:
        box((x,26.143,12.453),(2.724,.496,.133),'iron')
        box((x,26.109,12.371),(2.531,.331,.061),'ice')
box((0,26.432,13.026),(87.649,.271,.274),'iron')
box((0,26.281,12.887),(87.617,.159,.107),'paint')
for x in (-43.857,43.857):
    for y in (-23,-15.7,0,15.7,23):
        pilaster(x,y,0,3.5,.218)
group('ShopShell')

# Two clear openings in the PBS wall accommodate the elevated paint conveyors.
for openings in (False,True):
    panels=[(-44,-17.31),(-12.69,5.69),(10.31,44)] if openings else [(-44,44)]
    for start,end in panels:
        x=(start+end)*.5
        box((x,26.951,10.477),(end-start,.265,3.731),'enamel')
        box((x,26.606,10.477),(end-start,.384,3.731),'midnight')
        box((x,27.151,9.002),(end-start,.219,.868),'spandrel')
        for j in range(23):
            q=-43.78+3.98*j
            if start+.11<q<end-.11:box((q,27.266,10.822),(.21,.29,4.494),'facade')
    if openings:
        for x in (-15,8):
            for s in (-1,1):
                box((x+s*2.355,26.487,10.488),(.167,.426,3.78),'safety')
                for j in range(6):box((x+s*2.355,26.265,8.863+j*.595),(.171,.042,.214),'iron')
            box((x,26.508,12.428),(4.915,.419,.219),'safety')
    group('BufferLintel' if openings else 'NorthLintel')

# Detachable south elevation, end walls and roof with standing seams.
for x in (-43.932,43.932):
    side=1 if x>0 else -1
    box((x,0,9.319),(.247,54.127,7.828),'facade')
    for y,w in ((-19.132,15.75),(0,9.522),(19.132,15.75)):
        box((x,y,2.7),(.255,w,5.4),'facade')
    for y in (-8,8):
        for s in (-1,1):pilaster(x+side*.114,y+s*3.13,0,5.637)
        box((x+side*.135,y,5.593),(.257,6.57,.395),'paint')
    box((x+side*.155,0,8.425),(.12,54.1,2.021),'spandrel')
    box((x+side*.157,0,10.366),(.143,54.11,.521),'paint')
    for i in range(15):
        y=(i-7)*3.825
        # Stop the exterior mullions at the lintel where the conveyor crosses the wall.
        z0=5.79 if abs(abs(y)-8)<3.34 else 0
        box((x+side*.23,y,6.482+z0/2),(.194,.147,12.964-z0),'enamel')
    for y in (-21.04,-9.56,9.56,21.04):
        box((x+side*.168,y,11.81),(.142,3.172,1.371),'iron')
        for j in range(6):
            box((x+side*.275,y,11.273+j*.219),(.186,3.116,.086),'zinc')
    for y in (-25.34,25.34):
        rod((x+side*.362,y,.221),(x+side*.362,y,13.542),.14,'zinc',8)
        for j in range(4):
            box((x+side*.229,y,.517+j*4.238),(.531,.353,.128),'iron')
for x,w in ((-23.5,41),(23.5,41)):box((x,-26.909,2.48),(w,.276,4.962),'enamel')
box((0,-26.909,9.075),(88,.269,8.235),'enamel')
box((0,-27.014,12.99),(88.332,.321,.369),'paint')
for i in range(23):
    x=(i-11)*3.966
    if abs(x)>3:
        box((x,-27.082,3.646),(.095,.163,7.292),'facade')
for s in (-1,1):
    curtain(s*31.101,-27.167,8.835,24.908,2.93)
    entrance(s*33,-27.171,6,4.6)
    box((s*15.113,-27.347,4.18),(22.932,.914,8.36),'iron')
    curtain(s*15.112,-27.91,3.991,21.751,6.734)
    for j in range(4):
        box((s*(6.153+2.44*j),-28.232,3.981),(.244,.401,6.729),'paint')
    for j in range(9):
        box((s*(29.482+j*1.671),-27.289,11.236),(.671,.512,1.211),'facade')
    # Solar screens project from the curtain wall. Small connections tie the fins to the mullions.
    for z in (4.391,6.902):
        box((s*15.086,-28.314,z),(21.945,.318,.127),'zinc')
        for j in range(5):
            box((s*(15.118+j*2.412),-28.462,z),(.168,.223,.186),'iron')
    for j in range(5):
        box((s*(15.118+j*2.412),-28.421,5.647),(.147,.223,2.529),'enamel')
    for z in (7.433,10.307):
        box((s*32.082,-27.642,z),(22.463,.586,.101),'zinc')
        for j in range(7):
            beam((s*(21.691+j*3.389),-27.3,z-.267),(s*(21.691+j*3.389),-27.853,z),.081,.074,'iron')
    for q in (27.711,41.747):
        x=s*q
        rod((x,-27.671,.24),(x,-27.671,7.319),.137,'zinc',9)
        for z in (.523,3.713,7.162):box((x,-27.393,z),(.348,.799,.112),'iron')
        box((x,-27.578,.196),(.502,.632,.38),'graphite')
        box((x,-27.849,3.69),(.392,.181,.249),'iron')
        box((x,-27.953,3.694),(.276,.063,.146),'ice')
entrance(0,-27.22,5.771,4.592,True)
box((0,-27.535,10.16),(39.44,.817,4.91),'midnight')
box((0,-28.036,7.714),(40.197,.61,.476),'paint')
box((-16.195,-28.031,10.23),(6.519,.266,4.421),'paint')
for i in range(5):
    x=13.887+i*1.126
    beam((x,-27.995,8.627),(x+1.222,-27.995,11.733),.41,.479,'paint')
for j in range(5):
    x=(j-2)*17.6
    for z in (11.52,12.95):box((x,0,z),(.209,53.8,.197),'zinc')
    for k in range(18):
        y=-27+k*3
        beam((x,y,11.54 if k%2 else 12.95),(x,y+3,12.95 if k%2 else 11.54),.129,.131,'iron')
    for y in (-16,-8,0,8,16):box((x,y,11.336),(6.141,.296,.102),'ice')
box((0,0,13.19),(88.955,54.812,.419),'zinc')
for x in (-44.16,44.16):box((x,0,13.647),(.392,54.874,.651),'enamel')
for y in (-27.12,27.12):box((0,y,13.647),(88.816,.431,.651),'enamel')
for i in range(83):box((i*1.06-43.46,0,13.442),(.052,53.881,.109),'facade')
for y in (-17.9,0,17.9):
    for x in (-31.88,-10.63,10.63,31.88):
        northlight(x,y,13.469,19.317)
for s in (-1,1):
    # Paired supply/return manifolds sit between the fan banks and the parapet.
    for i,m in enumerate(('blue','zinc')):
        y=s*(25.528+i*.488)
        rod((-37.843,y,14.034),(37.843,y,14.034),.147,m,8)
        for x in (-33,-17,0,17,33):
            q=x+(i-.5)*1.535
            # Outer-tube takeoffs dive under the nearer header.
            z=14.034-i*.326
            rod((q,s*24.906,z),(q,y,z),.099,m,8)
            if i:rod((q,y,z),(q,y,14.041),.111,m,8)
            rod((q,s*25.123,z),(q,s*25.205,z),.157,'iron',8)
        for q in (-37.843,37.843):
            rod((q,y,13.46),(q,y,14.052),.154,m,8)
    for j in range(11):
        box(((j-5)*7.494,s*25.776,13.676),(.213,1.086,.462),'iron')
    # Paver strips provide access to the equipment and the array edges.
    for u in (-1,1):
        box((u*42.92,s*13.386,13.51),(1.329,25.942,.073),'epoxy')
        dash((u*43.462,s*.429),(u*43.462,s*26.408),13.561,.089,'safety',2.583)
    box((0,s*20.139,13.511),(84.611,.936,.076),'epoxy')
roof_access(-25,23.035,13.49)
group('ShopCover')

# PV modules, silver frames and bus bars. Each instance is 15.6 m by 5.22 m.
tilt=Matrix.Rotation(.133,3,'X')
for s in (-1,1):
    # Spread the rack loads to the roof or the canopy beams beneath the mounting datum.
    box((0,s*2.144,-.039),(15.219,.253,.139),'satin')
for x in (-7.38,-3.69,0,3.69,7.38):
    for s in (-1,1):
        # Stop at the underside of the inclined support beam, below the silicon surface.
        h=.439+s*.292
        box((x,s*2.144,h*.5+.028),(.143,.183,h),'iron')
    beam((x,-2.544,.166),(x,2.544,.862),.124,.179,'aluminium')
box((0,0,.606),(15.63,5.214,.17),'zinc',rot=tilt)
def pv_line(x,y,w,h,z,m):
    # Cell printing sits on the inclined glass. One quad per stripe keeps all 124 tables affordable.
    face([vertex(Vector((0,0,.71))+tilt@Vector((x+u*w*.5,y+v*h*.5,z)))
          for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],m)
for i in range(10):
    for j in range(2):
        x=(i-4.5)*1.553;y=(j-.5)*2.594
        box(Vector((0,0,.71))+tilt@Vector((x,y,0)),(1.49,2.516,.063),'panel' if (i+j)%7 else 'solar',rot=tilt)
    # One longitudinal line covers both modules; horizontal cell rows use one strip per table.
    for k in range(-2,3):
        pv_line(x+.248*k,0,.015,5.107,.036,'mullion' if abs(k)==1 else 'spandrel')
for j in (-1,1):
    for k in range(-3,4):
        pv_line(0,j*1.297+.314*k,15.484,.014,.035,'spandrel')
for s in (-1,1):
    box((s*7.793,0,.687),(.081,5.217,.184),'aluminium',rot=tilt)
    beam((s*3.69,2.117,.774),(s*7.38,2.117,.146),.082,.091,'satin')
group('PVTable')
for side in (-1,1):
    box((0,side*1.563,.235),(7.79,.213,.472),'iron')
box((0,0,1.201),(7.437,3.863,1.686),'facade',.137)
for s in (-1,1):
    for i in range(9):
        box((0,s*1.944,.697+i*.128),(7.122,.064,.066),'iron')
    for j in range(6):box((-3.486+j*1.394,s*1.967,1.211),(.113,.083,1.491),'enamel')
for x in (-1.853,1.853):
    lathe((x,0,2.062),(0,0,1),[(0,1.559),(.25,1.516),(.39,1.37),(.39,1.303),(.102,1.277)],'zinc',24,True,False)
    rod((x,0,2.067),(x,0,2.221),1.313,'iron',24)
    for j in range(7):
        a=j*pi*2/7
        box((x+.644*cos(a),.644*sin(a),2.296),(1.123,.337,.074),'satin',rot=Matrix.Rotation(a+.283,3,'Z'))
    rod((x,0,2.219),(x,0,2.397),.276,'navy',16)
    for k in range(6):
        a=k*pi/6
        rod((x-cos(a)*1.387,-sin(a)*1.387,2.47),(x+cos(a)*1.387,sin(a)*1.387,2.47),.03,'satin',6)
group('RoofChiller')

# Outer envelope around the existing 172 m final assembly cutaway.
for x in (-85.963,85.963):
    s=1 if x>0 else -1
    spans=[(-38.877,-8.22),(-3.78,5.28),(9.72,38.877)] if s<0 else [(-38.877,38.877)]
    for a,b in spans:
        box((x,(a+b)/2,8.441),(.317,b-a,11.461),'enamel')
        for z,m,d in ((7.319,'spandrel',2.212),(9.621,'paint',.589),(13.964,'graphite',.553)):
            box((x+.223*s,(a+b)/2,z),(.166,b-a,d),m)
    if s<0:
        for y in (-6,7.5):
            box((x,y,4.219),(.317,4.441,3.04),'enamel')
            box((x,y,12.057),(.317,4.441,4.227),'enamel')
            for k in (-1,1):box((x-.14,y+k*2.224,7.893),(.348,.149,4.379),'iron')
    for k in range(17):
        y=(k-8)*4.833
        if s<0 and min(abs(y+6),abs(y-7.5))<2.412:continue
        box((x+s*.307,y,7.021),(.19,.199,14.046),'zinc')
box((0,-38.787,7.086),(172.264,.33,14.172),'facade')
box((0,-39.03,12.999),(172.477,.296,1.18),'enamel')
box((0,-39.015,13.993),(172.548,.321,.682),'iron')
box((0,-39.035,9.891),(172.333,.239,.559),'paint')
box((0,38.889,8.816),(171.978,.194,2.043),'spandrel')
box((0,38.961,6.713),(172.109,.249,.579),'paint')
for i in range(35):box(((i-17)*5.031,39.046,7.041),(.19,.232,14.082),'zinc')
for s in (-1,1):
    curtain(s*57.72,-39.066,7.269,54.682,3.399)
    for j in range(15):box((s*(28.764+j*3.897),-39.255,11.677),(.182,.421,2.448),'enamel')
    for x in (42,57,72):entrance(x*s,-39.127,6.585,4.548)
    for x in (26.4,31.2,80.2,85.03):box((s*x,-39.252,6.901),(.373,.574,13.798),'iron')
# Main hall glazed lobby and cantilevered marquee.
box((0,-40.311,5.715),(55.11,3.187,11.435),'midnight',.358)
curtain(0,-42.098,5.692,53.17,10.448)
for i in range(23):
    x=(i-11)*2.324
    if abs(x)>5.3:box((x,-42.659,4.632),(.236,1.141,8.449),'enamel')
box((0,-42.133,3.393),(16.821,5.331,.373),'iron')
box((0,-44.819,3.529),(16.917,.175,.309),'paint')
for i in range(5):
    x=(i-2)*2.286
    box((x,-42.388,1.587),(2.128,.339,3.174),'graphite')
    for s in (-1,1):
        box((x+s*.504,-42.603,1.594),(.931,.107,2.916),'spandrel')
        box((x+s*.138,-42.719,1.456),(.062,.126,.677),'satin')
for i in range(12):pad(0,-45.182-i*.321,.039,7.711,.155,'stripe')
box((0,-40.699,11.414),(58.451,4.807,4.628),'midnight')
box((0,-43.176,9.084),(58.881,.625,.491),'paint')
box((-24.314,-43.152,11.652),(8.944,.345,4.413),'paint')
for i in range(6):
    x=20.247+i*1.264
    beam((x,-43.211,9.709),(x+1.494,-43.211,13.247),.461,.473,'paint')
for y in (-38.615,38.615):box((0,y,14.396),(172.592,.348,.937),'enamel')
for x in (-86.061,86.061):box((x,0,14.394),(.331,77.637,.934),'enamel')
# Pair the visitor canopy with blade sunshades between its projecting mullions.
for s in (-1,1):
    for i in range(3):
        box((s*17.419,-42.808,6.618+i*.65),(18.861,.669,.092),'zinc',rot=Matrix.Rotation(.22,3,'X'))
    for i in (8.18,17.456,26.326):
        box((s*i,-43.122,7.304),(.119,.097,1.688),'iron')
    for x in (32.361,49.363,65.238,78.411):
        rod((s*x,-39.746,.181),(s*x,-39.746,14.343),.178,'zinc',8)
        box((s*x,-39.344,14.267),(.419,.91,.403),'zinc')
        for j in range(5):box((s*x,-39.48,.447+j*3.328),(.431,.832,.135),'iron')

# Alternate glazed monitors and air handlers in the service bays between the PV and twin fans.
for j in range(5):
    y=(j-2)*17.18
    for i in range(-2,3):
        x=i*28
        if (i+j)%2:air_handler(x,y)
        else:northlight(x,y,14.399,19.121)
    for s in (-1,1):
        # Keep the fan intakes and glazed strips clear of the maintenance walkway.
        box((0,y+s*2.542,14.451),(168.624,1.051,.053),'fog')
        box((0,y+s*3.012,14.487),(168.623,.075,.024),'marking')
        for i in range(33):pad((i-16)*5.129,y+s*2.542,14.489,.047,.974,'satin')
for s in (-1,1):
    roof_access(s*81.242,-25.782,14.422)
    roof_access(s*81.242,25.782,14.422)
    box((s*84.4,0,14.452),(1.062,74.323,.054),'epoxy')
    handrail(s*85.079,0,14.436,72.944,1)
group('AssemblyFront')
export_parts('campus_hall')
