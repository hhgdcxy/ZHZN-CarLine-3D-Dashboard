# Moving metrology, changeover and material handling equipment.
palette({'scanner':('31e5d7',.23,.09,1,2.6),'meter':('58c3fc',.18,.25,1,1.4)})
for s in (-1,1):
    box((0,.803*s,.014),(67.84,.221,.022),'nickel')
    box((0,.946*s,.063),(67.84,.037,.089),'iron')
    for i in range(28):
        x=(i-13.5)*2.392
        box((x,1.023*s,.041),(.222,.144,.056),'satin')
        if not i%5:box((x,1.195*s,.031),(.271,.129,.013),'yellow')
    for x in (-33.94,33.94):
        box((x,.803*s,.209),(.386,.434,.404),'safety')
        rod((x,.803*s,.227),(x*.991,.803*s,.227),.129,'rubber')
group('RackTracks')
for j,name in enumerate(('ForkGuide','ForkSlide','ForkTongue')):
    for s in (-1,1):
        x=s*1.556
        if j<2:
            z,width=(-.03475,.39) if j==0 else (-.027,.25)
            box((x,0,z),(width,2.012,.0075 if j==0 else .008),'nickel' if j else 'yellow')
        else:
            box((x,0,-.0115),(.16,2.02,.023),'satin',.008)
            for a in (-1,1):
                box((x,.922*a,-.007),(.167,.142,.014),'safety')
    group(name)

# Moving line-scan carriage in the paint inspection tunnel.
for s in (-1,1):
    box((0,1.374*s,2.535),(6.052,.119,.111),'navy')
    rod((-3.01,1.374*s,2.603),(3.01,1.374*s,2.603),.025,'chrome',10)
    for x in (-2.906,2.906):
        box((x,1.374*s,2.778),(.128,.144,.419),'satin')
        box((x,1.374*s,2.651),(.164,.177,.123),'yellow')
group('OpticTracks')
box((0,0,2.689),(.112,2.862,.181),'yellow')
for s in (-1,1):
    box((0,s*1.372,2.659),(.386,.278,.143),'iron',.019)
    for j in range(3):
        y=(j+.5)*.394*s
        box((0,y,2.504),(.181,.262,.198),'cobalt')
        lathe((0,y,2.389),(0,0,-1),[(-.04,.068),(.015,.084),(.07,.064)],'graphite',12)
        rod((0,y,2.327),(0,y,2.309),.052,'lens',12)
group('OpticBar')
for s in (-1,1):
    for j in range(3):rod((0,(j+.5)*.394*s,2.309),(0,(j+.5)*.394*s,2.303),.047,'scanner',10)
    box((0,1.303*s,1.472),(.019,.016,1.753),'scanner')
box((0,0,2.248),(.019,2.618,.016),'scanner')
group('OpticScan')

# Twin height verification portals. The scanner moves on two longitudinal rails.
for s in (-1,1):
    x=2.16*s
    box((x,0,5.564),(.161,16.631,.172),'zinc')
    box((x,0,5.676),(.092,16.577,.064),'chrome')
    box((x+s*.091,0,5.558),(.036,16.62,.09),'yellow')
    for y in (-8.24,8.24):
        pilaster(x,y,.012,5.573,.19)
        box((x,y,5.684),(.231,.245,.226),'iron')
        beam((x,y,4.59),(x,.899*y,5.516),.107,.113,'iron')
    for i in range(16):
        box((x,7.5-i,5.474),(.164,.11,.026),'amber')
box((0,-8.24,5.525),(4.428,.261,.541),'iron')
box((0,-8.24,5.167),(4.294,.221,.104),'yellow')
group('DispatchRail')
box((0,0,5.853),(4.631,.284,.22),'yellow',.043)
box((0,0,5.562),(3.221,.149,.099),'iron')
for s in (-1,1):
    box((s*2.161,0,5.829),(.361,.511,.228),'iron',.033)
    box((s*2.16,0,5.7115),(.149,.411,.007),'titanium')
    box((s*1.79,0,3.469),(.117,.119,4.633),'iron')
    box((s*1.79,0,5.759),(.215,.189,.202),'satin')
    for z in (1.799,3.984):
        box((s*1.769,0,z),(.228,.231,.254),'blue',.019)
        rod((s*1.667,0,z),(s*1.551,0,z),.072,'graphite',12)
        rod((s*1.551,0,z),(s*1.544,0,z),.053,'lens',10)
group('DispatchBar')
for s in (-1,1):box((s*1.558,0,3.284),(.024,.034,4.541),'scanner')
box((0,0,5.536),(3.131,.032,.034),'scanner')
group('DispatchScan')
# Visual flow indicators along the real cable route and the electrical distribution bus.
ball((0,0,0),(.05,.05,.05),'scanner',9,5)
group('ChargePulse')
for s in (-1,1):
    box((0,s*.273,.424),(49.52,.331,.194),'iron')
    rod((-24.74,s*.273,.593),(24.74,s*.273,.593),.081,'orangeHV' if s<0 else 'cobalt',12)
    for x in range(-24,25,2):
        box((x,s*.273,.234),(.17,.401,.388),'satin')
        box((x,s*.273,.591),(.049,.229,.215),'zinc')
for i in range(4):
    x=(i-1.5)*13.569
    box((x,0,.694),(1.487,1.09,1.322),'enamel',.09)
    box((x,-.55,.846),(1.167,.049,.628),'iron')
    for j in range(3):box((x-.29+.29*j,-.579,.847),(.182,.033,.317),'meter' if j else 'green')
    for s in (-1,1):
        pipe([(x+.37*s,0,.21),(x+.37*s,-.473,.133),(x+.37*s,-1.043,.133),
              (x+.37*s,-1.322,.194),(x+.37*s,-6.062,.194)],.053,'iron')
group('SubstationBus')
for s in (-1,1):
    box((0,.27*s,.799),(.812,.124,.041),'scanner' if s<0 else 'meter')
    for d in (-1,1):beam((.349,.27*s,.799),(.085,.27*s+d*.218,.799),.104,.048,'scanner' if s<0 else 'meter')
group('CurrentMark')
# A bank of interlocked timing lights embedded in the south gantry.
for i in range(3):
    box((0,(i-1)*.233,0),(.079,.211,.146),'paint',.019)
group('LapGateSignal')

# Material receiving pads in the two north courtyards. A partial roof shelters
# receiving, the service apron in front remains open to vehicle traffic.
box((0,0,.034),(69.546,51.091,.062),'asphalt',.415)
for y in (-24.781,24.781):pad(0,y,.068,67.45,.121,'stripe')
for s in (-1,1):
    pad(33.857*s,0,.068,.169,49.62,'stripe')
    pad(31.919*s,-.513,.069,2.058,48.78,'aisle')
    for y in (-16,0,16):arrow(s*31.91,y,-s*pi/2,2.051,.071)
for x in range(-30,31,10):
    pad(x,-8.71,.069,.14,21.085,'stripe')
    for y in (4.13,21.84):
        pilaster(x,y,.049,7.899,.381)
        for d in (-1,1):
            beam((x,y,6.243),(x+d*1.617,y,7.803),.146,.167,'iron')
    box((x,12.994,7.814),(.231,18.734,.321),'iron')
for i in range(6):
    x=-25+i*10
    pad(x,-18.837,.068,9.622,.146,'stripe')
    chevrons(x,3.924,.224,8.917,.233)
    arrow(x,-15.661,pi/2,3.112,.071)
    box((x,2.916,7.172),(9.721,.143,.69),'iron')
    box((x,2.836,6.893),(9.648,.117,.092),'paint')
    for y in (5,13,20):box((x,y,7.704),(6.764,.134,.116),'ice')
box((0,12.95,8.132),(62.675,20.452,.359),'facade')
for i in range(44):box(((i-21.5)*1.415,12.941,8.359),(.122,20.392,.102),'zinc')
for y in (2.781,23.077):
    box((0,y,8.161),(62.817,.283,.684),'paint')
    box((0,y,7.814),(62.782,.295,.144),'iron')
for s in (-1,1):
    box((s*31.268,12.977,8.167),(.249,20.41,.611),'paint')
    for y in (5.11,12.991,20.84):handrail(s*30.11,y,.037,7.112,1)
group('ReceivingCanopy')

# Four-metre modular skid track. Its local origin is the roller contact plane.
for s in (-1,1):
    box((0,1.203*s,-.276),(4,.184,.447),'iron')
    box((0,1.286*s,-.116),(4,.034,.086),'yellow')
    for x in (-1.833,0,1.833):
        box((x,1.345*s,-.232),(.146,.16,.211),'satin')
        rod((x,1.345*s,-.164),(x,1.345*s,.029),.055,'chrome',8)
        rod((x,1.345*s,.021),(x,1.345*s,.123),.083,'safety',8)
for x in (-1.666,0,1.666):box((x,0,-.39),(.144,2.398,.136),'zinc')
for j in range(10):
    x=(j-4.5)*.4
    rod((x,-1.135,-.105),(x,1.135,-.105),.105,'satin',10)
    for s in (-1,1):rod((x,.784*s,-.105),(x,.929*s,-.105),.107,'iron',10)
group('ElevatedRolls')

# Rotary transfer tables. Fixed bearings support a driven roller cassette.
lathe((0,0,0),(0,0,1),[(-.762,2.576),(-.652,2.695),(-.571,2.695),(-.549,2.463)],'iron',40)
rod((0,0,-.549),(0,0,-.483),2.209,'satin',40)
for j in range(24):
    a=j*pi/12
    box((2.64*cos(a),2.64*sin(a),-.583),(.174,.322,.083),'safety',rot=Matrix.Rotation(a,3,'Z'))
group('TurnBearing')
for s in (-1,1):
    box((0,1.202*s,-.254),(4.94,.181,.435),'iron')
    box((0,1.294*s,-.178),(4.846,.027,.168),'yellow')
    for j in range(6):box(((j-2.5)*.826,1.312*s,-.178),(.298,.024,.175),'graphite')
for x in (-1.87,0,1.87):box((x,0,-.382),(.184,2.367,.203),'iron')
for i in range(14):
    x=(i-6.5)*.366
    rod((x,-1.164,-.11),(x,1.164,-.11),.11,'nickel',10)
    for s in (-1,1):rod((x,.724*s,-.11),(x,.861*s,-.11),.112,'graphite',10)
group('TurnCassette')

# Top-running gallery with twin return beams and roof ties.
for s in (-1,1):
    box((0,1.436*s,-.59),(4,.175,.275),'iron')
    box((0,1.436*s,-.738),(4,.292,.079),'zinc')
    rod((0,1.436*s,-.662),(0,1.436*s,3.967),.054,'zinc',8)
    for z in (-.43,3.667):box((0,1.436*s,z),(.194,.274,.134),'yellow')
    rod((-1.99,1.436*s,.81),(1.99,1.436*s,.81),.032,'safety',7)
    rod((-1.99,1.436*s,.33),(1.99,1.436*s,.33),.022,'satin',7)
box((0,0,-.583),(.216,2.7,.167),'iron')
box((0,0,3.938),(.231,3.488,.154),'iron')
group('GalleryTies')
for s in (-1,1):
    box((0,1.452*s,-.59),(4,.194,.289),'iron')
    box((0,1.452*s,-.738),(4,.244,.079),'zinc')
    box((0,1.754*s,-3.52),(.166,.172,6.188),'iron')
    box((0,1.754*s,-6.515),(.301,.268,.192),'zinc')
    for j in range(4):box((0,1.754*s,-5.086+j*.262),(.185,.186,.149),'yellow')
box((0,0,-.583),(.216,3.48,.161),'iron')
group('GalleryPiers')
box((0,0,5.182),(3.817,3.819,.281),'iron')
for s in (-1,1):
    for k in (-1,1):
        x,y=s*1.581,k*1.581
        pilaster(x,y,.014,5.14,.173)
        rod((x,y,5.318),(x,y,5.787),.215,'blue',12)
        rod((x,y,5.717),(x,y,5.787),.246,'yellow',12)
        beam((x,y,4.18),(x*.284,y,5.085),.119,.097,'iron')
        beam((x,y,4.18),(x,y*.284,5.085),.119,.097,'iron')
group('TurnStand')
for s in (-1,1):
    box((2.112*s,0,3.886),(.247,4.746,.29),'iron')
    box((0,s*2.112,-.864),(4.584,.192,.204),'iron')
    box((s*2.112,0,-.864),(.191,4.591,.204),'iron')
    for k in (-1,1):
        x,y=s*2.112,k*2.112
        rod((x,y,-.86),(x,y,3.817),.079,'zinc',10)
        for z in (-.819,3.677):box((x,y,z),(.337,.356,.139),'safety')
        beam((x,y,2.875),(x,.533*y,3.806),.089,.097,'iron')
group('TurnSuspension')
for s in (-1,1):
    for k in (-1,1):rod((s*1.581,k*1.581,0),(s*1.581,k*1.581,1),.142,'chrome',12)
group('TurnRams')

# Side pocket for short-cycle stamped panels before batch dispatch.
for s in (-1,1):
    box((2.351*s,0,.848),(.138,4.162,1.65),'iron')
    box((2.349*s,0,1.651),(.156,4.162,.076),'safety')
    for j in range(7):
        box((2.437*s,(j-3)*.566,.81),(.072,.135,1.462),'zinc')
for j in range(11):
    y=(j-5)*.363
    rod((-2.258,y,1.672),(2.258,y,1.672),.08,'satin',8)
for s in (-1,1):
    box((2.34*s,3.344,.836),(.187,2.622,1.651),'iron')
    box((2.34*s,3.344,1.631),(.221,2.622,.086),'yellow')
box((0,3.35,.32),(4.791,2.635,.458),'iron')
box((0,4.557,1.181),(4.72,.168,1.451),'iron')
box((0,4.557,1.881),(4.75,.184,.13),'safety')
group('SheetPocket')

# Freestanding 16 m utility galleries. Air, power and water stop at labelled
# isolation manifolds. Portals are behind the cells, never over the operator.
box((0,0,6.436),(16,.326,.318),'iron')
for h in (6.239,6.617):box((0,0,h),(16,.649,.093),'zinc')
box((0,-.184,6.438),(16,.059,.177),'paint')
for s in (-1,1):
    box((0,s*.483,6.893),(16,.051,.211),'iron')
    for x in (-6,-2,2,6):
        box((x,s*.368,6.073),(3.366,.278,.177),'midnight')
        box((x,s*.368,5.974),(3.216,.231,.037),'ice')
        for t in (-1,1):box((x+t*1.312,s*.246,6.156),(.083,.461,.113),'iron')
for j,m in enumerate(('blue','safety','turquoise')):
    y=(j-1)*.283
    rod((-8,y,6.93),(8,y,6.93),.112,m,10)
    for x in (-6.88,-3.24,0,3.24,6.88):
        rod((x-.059,y,6.93),(x+.059,y,6.93),.142,'satin',8)
for j in range(15):
    x=(j-7)*1.063
    box((x,0,6.754),(.096,1.076,.135),'zinc')
    for s in (-1,1):
        box((x,.324*s,6.508),(.076,.084,.432),'iron')
for s in (-1,1):
    x=6.37*s
    box((x,0,5.906),(.996,.39,.464),'enamel',.035)
    box((x,-.211,5.944),(.685,.04,.247),'iron')
    for j in range(4):box((x-.242+j*.159,-.238,5.979),(.091,.022,.094),'green' if j<3 else 'amber')
    rod((x-.404,0,5.957),(x-.404,-.29,5.957),.062,'red',10)
    for j in range(3):
        y=(j-1)*.21
        rod((x-.289+j*.273,y,5.503),(x-.289+j*.273,y,5.677),.054,'iron',8)
        rod((x-.289+j*.273,y,5.51),(x-.289+j*.273,y,5.572),.087,'safety',8)
group('ServiceGrid')
pilaster(0,0,.034,6.233,.194)
box((0,0,6.115),(.371,.991,.184),'iron')
for s in (-1,1):
    beam((0,0,5.004),(s*1.17,0,6.204),.12,.136,'iron')
    rod((s*.184,0,.165),(s*.184,0,5.78),.043,'satin',8)
    for z in (.65,1.21,2.617,4.12,5.08):
        box((s*.184,0,z),(.157,.179,.072),'iron')
box((0,0,.202),(.431,.331,.357),'iron')
box((0,0,2.219),(.499,.346,.573),'paint',.039)
box((0,-.178,2.306),(.421,.028,.168),'nickel')
for j in range(3):
    rod((-.135+j*.135,-.166,2.108),(-.135+j*.135,-.231,2.108),.049,('green','yellow','red')[j],10)
group('ServicePost')

# Tool supply trunk from the gallery to the rear of each gantry.
box((0,.176,5.52),(.579,.604,1.373),'midnight')
for j,m in enumerate(('orangeHV','blue','turquoise')):
    x=(j-1)*.154
    rod((x,-.183,4.824),(x,-.183,6.198),.043,m,8)
for h in (5.022,5.386,5.981):
    box((0,-.207,h),(.53,.139,.07),'zinc')
group('PowerDrop')

# Returnable kitting trolleys. The top datum is 0.742 m above the shop floor.
for s in (-1,1):
    box((0,.891*s,.525),(3.12,.124,.317),'paint')
    box((0,.958*s,.578),(2.941,.026,.057),'yellow')
    box((1.513*s,0,.579),(.119,1.697,.206),'iron')
    for k in (-1,1):
        x,y=1.196*s,.761*k
        rod((x,y,.269),(x,y,.451),.054,'iron',8)
        rod((x,y-.063,.161),(x,y+.063,.161),.158,'tyre',12)
        rod((x,y-.072,.161),(x,y+.072,.161),.092,'zinc',12)
        box((x,y,.34),(.342,.221,.037),'zinc')
        box((1.49*s,.878*k,.838),(.086,.107,.354),'yellow')
box((0,0,.712),(3.079,1.88,.06),'satin')
box((.561,-.991,.525),(.551,.041,.192),'enamel')
for j in range(11):box((.349+.041*j,-1.015,.526),(.014+.013*(j%3==0),.012,.154),'iron')
for y in (-.794,.794):rod((-1.616,y,.551),(-1.616,y,1.232),.032,'chrome',8)
rod((-1.616,-.81,1.232),(-1.616,.81,1.232),.041,'iron',10)
group('KitCart')

# Three-level return racks with segregated modules or machined motor cores.
for s in (-1,1):
    for k in (-1,1):
        x,y=s*4.609,k*1.077
        box((x,y,2.309),(.153,.156,4.603),'midnight')
        box((x,y,.209),(.271,.273,.354),'yellow')
        box((x,y,.066),(.329,.335,.117),'iron')
    for j in range(3):
        beam((s*4.609,-1.026,.316+j*1.445),(s*4.609,1.026,1.736+j*1.445),.074,.068,'zinc')
        beam((s*4.609,1.026,.316+j*1.445),(s*4.609,-1.026,1.736+j*1.445),.074,.068,'zinc')
    box((0,1.103*s,4.432),(9.332,.162,.183),'midnight')
for j in range(3):
    h=.382+j*1.445
    box((0,0,h-.076),(9.162,2.08,.152),'zinc')
    for s in (-1,1):box((0,1.086*s,h-.106),(9.21,.156,.226),'paint')
    for x in (-3,0,3):
        box((x,-1.17,h-.095),(.601,.025,.151),'enamel')
        for k in range(8):box((x-.184+.045*k,-1.185,h-.093),(.014*(1+k%2),.018,.114),'graphite')
group('KittingRack')
for kind in ('Motor','Module'):
    for j in range(3):
        for i in range(3):
            x=(i-1)*3
            h=.382+j*1.445
            if j==2 or i==2 and j==0:
                # Sealed, stackable totes for harnesses and accessory kits.
                for d in (-1,1):
                    box((x+d*.71,0,h+.441),(1.299,1.66,.879),'cobalt' if kind=='Motor' else 'turquoise')
                    box((x+d*.71,0,h+.903),(1.358,1.706,.089),'navy')
                    box((x+d*.71,-.834,h+.539),(.481,.027,.228),'enamel')
                    for a in (-1,1):
                        box((x+d*.71+a*.508,-.855,h+.462),(.056,.048,.816),'satin')
                continue
            box((x,0,h+.062),(2.839,1.865,.124),'iron')
            for k in (-1,1):
                box((x,.899*k,h+.131),(2.839,.094,.194),'satin')
                for s in (-1,1):box((x+1.374*s,.864*k,h+.5),(.066,.08,.908),'yellow')
            if kind=='Module':
                for n in range(4):
                    c=x+(n-1.5)*.654
                    box((c,0,h+.401),(.616,1.53,.55),'aluminium')
                    box((c,0,h+.693),(.636,1.554,.055),'navy')
                    for a in (-1,1):
                        box((c,a*.619,h+.751),(.398,.07,.063),'orangeHV')
                        box((c+a*.186,-.774,h+.476),(.048,.035,.448),'iron')
                    box((c,-.781,h+.443),(.237,.046,.092),'midnight')
            else:
                for d in (-1,1):
                    c=x+d*.659
                    lathe((c,0,h+.124),(0,0,1),[(0,.49),(.069,.531),(.581,.531),(.641,.493),(.641,.294),(0,.294)],'satin',20,True,False)
                    for z in (.126,.252,.378,.514):
                        rod((c,0,h+.124+z),(c,0,h+.163+z),.541,'iron',16)
                    for n in range(12):
                        a=n*pi/6
                        box((c+.397*cos(a),.397*sin(a),h+.784),(.164,.154,.091),'orangeHV',rot=Matrix.Rotation(a,3,'Z'))
    group(kind+'Stock')
# Container HVAC rotors turn in the clearance between the motor and grating.
for j in range(5):
    a=j*2*pi/5
    box((.312*cos(a),.312*sin(a),0),(.38,.116,.028),'zinc',rot=Matrix.Rotation(a+.276,3,'Z'))
    box((.473*cos(a),.473*sin(a),.004),(.044,.154,.036),'yellow',rot=Matrix.Rotation(a+.276,3,'Z'))
group('ContainerFan')
box((.228,0,0),(.456,.019,.055),'scanner')
group('StorageLevel')
export_parts('plant_tools')
