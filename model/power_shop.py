# North halls. The datum for every product is the pallet face, z = 1.04 m.
# Moving tools and products are separate meshes. No baked motion in these GLBs.
palette({'varnish':('bc551e',.26,.48),'bus':('ea923f',.24,.72),
    'dielectric':('408790',.36,.2),'cast':('8d9ba1',.44,.62),
    'phosphate':('304056',.33,.67),'laser':('48fdd7',.17,.08,1,2)})
up=(0,0,1)
def pin(x,y,z,r=.025):
    rod((x,y,z),(x,y,z+r*.33),r*1.18,'titanium',10)
    rod((x,y,z+r*.33),(x,y,z+r),r,'chrome',6)

# A dual-chain conveyor with independent pilot rollers and geared servo units.
for s in (-1,1):
    y=s*.84
    box((0,y,.636),(7.985,.307,.291),'iron')
    box((0,y+s*.155,.646),(7.981,.018,.073),'safety')
    for i in range(24):
        x=(i-11.5)/3
        rod((x,y-.13,.794),(x,y+.13,.794),.066,'satin',10)
        rod((x,y+s*.131,.794),(x,y+s*.177,.794),.032,'nickel',6)
    for x in (-3.668,-1.33,1.33,3.668):
        box((x,y,.262),(.141,.178,.505),'zinc')
        box((x,y,.063),(.364,.316,.091),'iron')
        box((x,y+s*.187,.571),(.203,.09,.222),'paint')
    box((-2.92,y+s*.235,.535),(.371,.174,.386),'graphite',.024)
    rod((-3.019,y+s*.364,.538),(-2.49,y+s*.364,.538),.132,'blue',14)
    for j in range(5):
        x=-2.81+j*.051
        rod((x,y+s*.364,.538),(x+.018,y+s*.364,.538),.142,'navy',12)
    box((-2.47,y+s*.364,.538),(.056,.211,.237),'black')
for x in (-3.668,-1.33,1.33,3.668):box((x,0,.343),(.132,1.652,.131),'iron')
group('PowerRolls')
for s in (-1,1):
    box((0,.84*s,.905),(3.51,.204,.09),'iron',.026)
box((0,0,.985),(3.61,2.04,.099),'graphite',.056)
box((0,0,1.032),(3.443,1.963,.016),'zinc')
for s in (-1,1):
    for x in (-1.618,1.618):
        box((x,s*.858,1.053),(.135,.191,.068),'yellow')
        pin(x,s*.858,1.087,.031)
    box((0,s*1.025,.989),(.55,.019,.075),'enamel')
    for i in range(12):box((-.206+i*.037,s*1.036,.989),(.012+(i%4)*.004,.007,.06),'black')
group('PowerPallet')

# Liquid-cooled case, module locating webs and HV connectors.
box((0,0,.026),(2.968,1.754,.052),'cast',.058)
for s in (-1,1):
    box((0,.828*s,.185),(2.956,.097,.278),'aluminium',.019)
    box((0,s*.878,.178),(2.866,.019,.079),'titanium')
    box((s*1.442,0,.184),(.091,1.609,.278),'satin',.014)
    for i in range(8):
        x=(i-3.5)*.375
        box((x,.88*s,.172),(.124,.056,.287),'cast',.016)
        rod((x,.882*s,.293),(x,.882*s,.328),.038,'chrome',12)
        rod((x,.882*s,.328),(x,.882*s,.33),.022,'black',10)
    y=-.465+s*.075
    rod((1.476,y,.159),(1.605,y,.159),.055,'nickel',12)
    rod((1.597,y,.159),(1.608,y,.159),.039,'shadow',10)
    box((1.511,.32+s*.11,.183),(.125,.179,.143),'orangeHV',.021)
    rod((1.572,.32+s*.11,.18),(1.603,.32+s*.11,.18),.048,'black',10)
    box((0,.828*s,.326),(2.884,.051,.006),'gasket')
    box((s*1.435,0,.326),(.05,1.655,.006),'gasket')
for x in (-.682,0,.682):
    box((x,0,.145),(.028,1.568,.184),'cast')
box((0,0,.166),(2.79,.055,.226),'aluminium')
for j in range(20):box(((j-9.5)*.135,0,.054),(.074,1.5,.004),'dielectric')
group('PackTray')
for s in (-1,1):
    for j in range(4):
        x=(j-1.5)*.682
        y=s*.408
        box((x,y,.161),(.637,.693,.208),'cell',.019)
        box((x,y,.263),(.637,.693,.026),'navy')
        for d in (-1,1):
            box((x+d*.315,y,.169),(.021,.687,.222),'aluminium')
            box((x,y+d*.209,.277),(.591,.083,.012),'bus')
group('PackModules')
for s in (-1,1):
    for j in range(4):
        x=(j-1.5)*.682
        y=s*.408
        for k in range(10):
            a=x+(k-4.5)*.058
            box((a,y,.278),(.052,.269,.007),'phosphate')
            for d in (-1,1):
                box((a,y+d*.21,.284),(.033,.041,.002),'nickel')
        box((x,y,.283),(.147,.069,.003),'enamel')
        for d in (-1,1):
            box((x+d*.208,y,.1785),(.024,.707,.213),'satin')
group('D_PackModules')
for s in (-1,1):
    for y in (.204,.618):
        box((0,s*y,.293),(2.642,.072,.016),'bus',.007)
        for j in range(4):
            x=(j-1.5)*.682
            box((x,s*y,.308),(.529,.089,.018),'orangeHV')
            pin(x+.287,s*y,.302,.017)
        box((1.253,s*y,.311),(.068,.103,.019),'graphite')
    for x in (-1.31,1.31):
        box((x,.41*s,.291),(.054,.431,.012),'bus')
box((0,0,.304),(2.52,.097,.031),'black')
for i in range(7):
    x=(i-3)*.337
    box((x,0,.316),(.086,.103,.019),'cast')
    for s in (-1,1):
        pipe([(x,0,.316),(x-.051,s*.054,.31),(x-.084,s*.17,.3)],.009,'rubber')
box((-1.284,0,.303),(.057,.415,.019),'bus')
group('PackLinks')
box((0,0,.348),(2.941,1.731,.037),'satin',.034)
box((0,0,.366),(2.653,1.422,.031),'cast',.063)
for i in range(12):
    x=(i-5.5)*.199
    box((x,0,.385),(.094,1.314,.015),'aluminium',.007)
for x in (-1.264,-.632,0,.632,1.264):
    for s in (-1,1):
        lathe((x,s*.819,.3665),up,[(0,.029),(.001,.031),(.007,.031),(.0085,.0295),(.0085,.013),(0,.013)],'titanium',24,False,False)
box((.019,0,.395),(.59,.376,.005),'dark')
box((.019,0,.399),(.527,.326,.004),'orangeHV')
flat([(-.207,-.13),(.207,-.13),(0,.148)],.403,'black')
flat([(-.12,-.1),(.12,-.1),(0,.074)],.405,'yellow')
group('PackLid')

# Electric machine, radial fins and hollow castings. Keep each mating bore open.
def ring(z0,z1,outside,inside,material,segments=48):
    lathe((0,0,0),up,[(z0,inside),(z0,outside),(z1,outside),(z1,inside),(z0,inside)],material,segments,False,False)
def radial(a,r,z,sizes,m):
    box((r*cos(a),r*sin(a),z),sizes,m,rot=Matrix.Rotation(a,3,'Z'))
ring(0,.118,.529,.121,'titanium')
ring(.077,.124,.122,.081,'phosphate')
ring(.118,.137,.169,.119,'nickel')
ring(.118,.719,.508,.476,'cast')
for z in (.109,.684):ring(z,z+.036,.559,.476,'aluminium')
for j in range(40):
    a=j*pi/20
    radial(a,.527,.422,(.046,.022,.543),'satin')
    if j%5==0:
        x,y=.515*cos(a),.515*sin(a)
        rod((x,y,.143),(x,y,.685),.037,'cast',12)
        rod((x,y,.72),(x,y,.721),.019,'shadow',10)
for s in (-1,1):
    box((s*.532,0,.058),(.283,.815,.116),'cast',.042)
    for y in (-.314,.314):pin(s*.602,y,.116,.038)
box((0,-.602,.392),(.455,.237,.337),'navy',.027)
for i in (-1,0,1):
    x=i*.125
    rod((x,-.677,.383),(x,-.786,.383),.053,'orangeHV',14)
    rod((x,-.775,.383),(x,-.795,.383),.037,'black',12)
group('DriveHousing')
ring(.118,.677,.466,.294,'phosphate')
for j in range(24):
    a=j*pi/12
    radial(a,.397,.681,(.121,.079,.047),'varnish')
    radial(a,.304,.393,(.026,.054,.543),'satin')
for z in (.136,.649):ring(z,z+.019,.469,.319,'cast')
group('DriveStator')
for j in range(24):
    a=j*pi/12
    for i in (0,1):
        r=.365+.048*i
        pts=[(r*cos(a+b),r*sin(a+b),z) for b,z in ((-.09,.654),(-.069,.683),(-.026,.689),(.029,.689),(.067,.683),(.09,.654))]
        pipe(pts,.015,'bus',7)
for j in range(12):ring(.173+j*.039,.181+j*.039,.468,.456,'iron',32)
group('D_DriveStator')
lathe((0,0,0),up,[(.042,.077),(.124,.077),(.152,.117),(.69,.117),(.73,.093),(.981,.093),(.992,.076),(1.106,.076),(1.123,.063)],'chrome',40)
ring(.157,.657,.267,.115,'titanium')
for z in (.137,.659):ring(z,z+.023,.255,.114,'aluminium')
for j in range(12):
    a=j*pi/6
    radial(a,.265,.404,(.009,.058,.464),'nickel')
    radial(a,.189,.683,(.064,.035,.004),'iron')
    radial(a,.077,1.052,(.008,.013,.108),'iron')
box((.087,0,.92),(.014,.034,.109),'orangeHV')
group('DriveRotor')
ring(.721,.781,.553,.118,'cast')
lathe((0,0,0),up,[(.781,.461),(.818,.344),(.862,.207),(.862,.118),(.781,.118)],'aluminium',48,True,False)
ring(.861,.895,.18,.115,'iron')
ring(.801,.89,.119,.096,'nickel')
for j in range(8):
    a=j*pi/4
    lathe((.515*cos(a),.515*sin(a),.781),up,[(0,.031),(.002,.033),(.0115,.033),(.013,.0315),(.013,.013),(0,.013)],'titanium',24,False,False)
    beam((.189*cos(a),.189*sin(a),.859),(.458*cos(a),.458*sin(a),.791),.027,.034,'cast')
group('DriveEndCap')

# Linear gantries. Twin rails leave an unobstructed transfer and inspection window.
for s in (-1,1):
    x=s*2.522
    for y in (-1.813,4.449):
        pilaster(x,y,.031,4.656,.233)
        for j in (-1,1):
            for k in (-1,1):pin(x+j*.158,y+k*.158,.115,.024)
        box((x,y,4.539),(.53,.352,.287),'black')
        beam((x,y,3.82),(x,y+(.81 if y<0 else -.81),4.521),.098,.112,'iron')
    box((x,1.314,4.652),(.36,6.764,.293),'paint')
    box((x,1.314,4.834),(.188,6.617,.085),'nickel')
    box((x,1.314,4.477),(.187,6.617,.051),'led')
    box((x+s*.317,1.315,4.283),(.242,6.571,.146),'iron')
    for i,m in enumerate(('orangeHV','black','statusBlue')):
        y=4.449+i*.031
        pipe([(x+s*.17+i*s*.03,y,.643),(x+s*.17+i*s*.03,y,4.032),(x+s*.238,y-.06,4.098),(x+s*.317,y-.243,4.248),(x+s*.317,-1.78,4.248)],.026,m)
    # Light curtains outside the moving pallet.
    for t in (-1,1):
        box((x,t*1.286,1.676),(.103,.117,3.342),'yellow')
        box((x,t*1.216,1.676),(.06,.03,2.987),'black')
        for j in range(8):box((x,t*1.192,.568+.306*j),(.041,.023,.034),'green')
    # Side screens around the parts feeder.
    box((x,2.79,1.438),(.049,2.99,2.702),'laminated')
    for z in (.134,2.829):box((x,2.799,z),(.086,3.123,.093),'paint')
    box((x,1.213,1.485),(.084,.097,2.769),'iron')
    box((x,-1.796,1.339),(.284,.317,.354),'paint')
    box((x,-1.962,1.391),(.126,.019,.106),'safety')
box((0,-1.82,4.661),(5.066,.32,.619),'iron')
box((0,-1.987,4.399),(4.878,.038,.078),'paint')
box((0,4.461,4.693),(5.056,.282,.288),'iron')
box((0,4.461,2.277),(5.056,.063,4.249),'laminated')
for x in (-1.31,0,1.31):box((x,4.461,2.259),(.097,.114,4.331),'zinc')
# Console and circuit isolator.
box((2.977,-1.732,1.017),(.723,.446,1.949),'enamel',.031)
box((2.978,-1.966,1.464),(.615,.044,.567),'graphite',.032)
box((2.978,-1.994,1.478),(.54,.018,.397),'screen')
for j in range(3):
    box((2.901,-2.006,1.57-j*.087),(.304,.01,.021),'fog')
    box((3.144,-2.006,1.57-j*.087),(.083,.01,.033),'laser')
box((2.978,-1.987,1.081),(.674,.147,.13),'iron')
for j,m in enumerate(('ruby','safety','ice','green')):
    x=2.776+j*.126
    rod((x,-2.052,1.084),(x,-2.09,1.084),.042 if j==0 else .032,m)
for i in range(6):box((2.974,-1.967,.313+.049*i),(.518,.022,.022),'iron')
rod((3.146,-1.757,1.971),(3.146,-1.757,2.351),.039,'graphite')
group('PowerFrame')
rod((0,0,0),(0,0,.238),.079,'paint',12)
for z in (0,.119,.238):rod((0,0,z),(0,0,z+.022),.087,'iron',12)
group('PowerSignal')

# Return racks and staging flutes: top surface is the datum plus the mating offset.
for s in (-1,1):
    for x in (-1.71,1.71):
        box((x,s*.992,-1.148),(.119,.144,2.287),'iron')
        box((x,s*.992,-2.251),(.358,.321,.087),'safety')
    box((s*1.71,0,-.172),(.167,2.029,.211),'paint')
    box((0,s*1.013,-1.378),(3.42,.078,.074),'iron')
    beam((-1.66,s*.997,-2.16),(1.66,s*.997,-.35),.082,.068,'zinc')
    box((0,s*1.084,-1.169),(3.393,.054,1.956),'facade')
    box((s*1.762,0,-1.169),(.039,2.144,1.956),'zinc')
    box((0,s*1.115,-.364),(3.412,.02,.174),'paint')
box((0,0,-1.673),(3.082,1.776,.152),'iron')
rod((0,0,-1.597),(0,0,-1.188),.221,'paint',20)
group('ComponentFeed')
# An interlocked two-leaf shutter covers the exchange below the work surface.
for s in (-1,1):
    box((0,1.064*s,-.045),(3.33,.055,.537),'satin')
    box((1.652*s,0,-.045),(.055,2.12,.537),'iron')
    box((0,1.095*s,.146),(3.324,.018,.089),'paint')
    box((1.702*s,0,.223),(.154,2.25,.145),'paint',.023)
    for j in range(8):box(((j-3.5)*.387,1.097*s,-.027),(.254,.021,.093),'graphite')
group('FeedCowl')
box((.815,0,0),(1.63,2.1,.012),'iron')
for j in range(12):
    box(((j+.5)*1.63/12,0,.012),(.126,2.083,.013),'satin')
box((1.59,0,.017),(.076,2.1,.024),'yellow')
group('FeedShutter')
rod((0,0,0),(0,0,1),.168,'chrome',20)
group('FeedPiston')
box((0,0,-.107),(3.191,1.861,.066),'satin')
box((0,0,-.011),(3.038,1.815,.022),'iron')
for j in range(12):
    x=(j-5.5)*.282
    rod((x,-.896,-.048),(x,.896,-.048),.026,'nickel',8)
group('FeedLift')
ring(0,.033,.112,.08,'nickel',24)
group('RotorStand')
# Moving overhead bridge, driven by two independent linear motors.
for s in (-1,1):
    box((s*2.523,0,4.958),(.521,.842,.164),'iron',.029)
    rod((s*2.419,-.31,5.158),(s*2.419,.34,5.158),.13,'blue',16)
    rod((s*2.419,-.34,5.158),(s*2.419,-.314,5.158),.083,'nickel',10)
    box((0,.235*s,5.131),(4.824,.219,.266),'paint')
    box((0,.235*s,4.988),(4.822,.191,.044),'satin')
    box((s*.473,0,5.114),(.343,.803,.371),'iron')
    rod((s*.473,0,4.25),(s*.473,0,5.735),.129,'iron',16)
    rod((s*.473,0,4.195),(s*.473,0,4.307),.158,'yellow',16)
    box((s*.473,0,5.825),(.258,.31,.531),'blue',.036)
box((0,0,5.189),(.618,.741,.223),'zinc')
group('PowerBridge')
for s in (-1,1):
    rod((s*.473,0,0),(s*.473,0,1),.081,'chrome',14)
group('ToolGuides')
# Base of head is referenced to product datum and returns independently after delivery.
box((0,0,1.338),(1.542,.572,.137),'iron',.047)
box((0,0,1.447),(1.323,.348,.091),'paint')
for s in (-1,1):
    rod((.473*s,0,1.422),(.473*s,0,1.549),.124,'nickel',16)
    pin(.634*s,-.196,1.406,.033)
    box((.499*s,-.293,1.333),(.161,.059,.093),'safety')
group('ToolHead')
# Suction yoke. The eight cups meet the tops of eight modules, z=.285.
for s in (-1,1):
    y=s*.409
    box((0,y,.681),(2.396,.104,.147),'yellow',.018)
    for j in range(4):
        x=(j-1.5)*.682
        rod((x,y,.307),(x,y,.813),.048,'satin',12)
        rod((x,y,.29),(x,y,.366),.086,'gasket',12,.039)
        rod((x,y,.285),(x,y,.309),.097,'rubber',14)
        pipe([(x,y,.813),(x,y,.89),(x*.9,y,.934),(x*.7,y*.74,.979),(x*.59,0,1.122)],.017,'blue')
    box((s*.499,0,.806),(.137,1.036,.132),'iron')
    box((s*.499,0,1.079),(.121,.136,.556),'paint')
group('ModuleYoke')
# Narrow vacuum runners clear the HV links.
for s in (-1,1):
    x=.55*s
    box((x,0,.714),(.12,1.419,.149),'iron')
    box((x,0,1.036),(.099,.132,.558),'paint')
    for y in (-.618,-.204,.204,.618):
        rod((x,y,.337),(x,y,.838),.031,'chrome')
        rod((x,y,.317),(x,y,.353),.039,'black',10)
        rod((x,y,.511),(x,y,.623),.046,'yellow')
group('LinkYoke')
for s in (-1,1):
    box((0,s*.819,.953),(2.921,.217,.197),'yellow',.019)
    box((s*.582,0,1.105),(.161,1.846,.163),'iron')
    box((s*.582,0,1.224),(.133,.123,.19),'paint')
    for x in (-1.264,-.632,0,.632,1.264):
        rod((x,s*.819,.726),(x,s*.819,1.149),.078,'iron',12)
        rod((x,s*.819,1.054),(x,s*.819,1.168),.071,'blue',10)
        pipe([(x,s*.819,1.161),(x,s*.819,1.214),(x*.84,s*.762,1.246),(x*.5,s*.179,1.258)],.014,'gasket')
group('PackRunner')
# Hollow grippers and bearing press.
for z in (.849,1.19):ring(z,z+.043,.405,.254,'cast',32)
for j in range(4):
    a=(j+.5)*pi/2
    radial(a,.357,.948,(.106,.087,.476),'paint')
    radial(a,.357,.7325,(.124,.105,.056),'gasket')
    radial(a,.35,1.247,(.095,.091,.073),'iron')
group('StatorPress')
rod((0,0,1.123),(0,0,1.285),.12,'anodised',20)
ring(1.002,1.123,.124,.083,'iron',24)
ring(1.071,1.107,.129,.118,'yellow',24)
group('RotorChuck')
ring(1.067,1.173,.624,.224,'paint')
ring(1.173,1.289,.391,.227,'iron')
for j in range(8):
    a=j*pi/4
    x,y=.515*cos(a),.515*sin(a)
    rod((x,y,1.028),(x,y,1.222),.083,'iron',12)
    rod((x,y,1.217),(x,y,1.263),.067,'blue',12)
group('CapRunner')
# Both fastener and socket use the same local zero at the head's top plane.
# The socket leaves the cylindrical washer stationary as the hex descends.
rod((0,0,-.044),(0,0,-.019),.01145,'iron',18)
# A triangular 1.5 mm pitch thread winds into the washer bore. The surface
# advances one turn with each pitch of movement in powerPose.
thread=[]
for j in range(8*20+1):
    a=j*pi/10
    z=-.0317+.0015*j/20
    thread.append([(r*cos(a),r*sin(a),z+d) for r,d in ((.0114,-.00068),(.01275,0),(.0114,.00068))])
surf(thread,'nickel',False,False,False,True)
lathe((0,0,0),up,[(-.019,.024),(-.002,.024),(0,.021)],'chrome',6,False)
box((.011,0,.00008),(.018,.004,.00016),'cobalt')
group('PowerFastener')
lathe((0,0,0),up,[(.001,.0248),(-.012,.0248),(-.014,.027),(-.014,.040),(-.011,.043),(.008,.047),(.071,.047),(.082,.031),(.348,.031)],'chrome',6,False)
lathe((0,0,0),up,[(.001,.042),(.004,.047),(.009,.047),(.010,.046),(.061,.046),(.063,.047),(.068,.047),(.071,.042)],'nickel',32,False)
for z in (.008,.059):ring(z,z+.0027,.0475,.044,'phosphate',32)
for j in range(24):
    a=pi*j/12
    if j not in (0,1,23):radial(a,.0461,.0345,(.0018,.0029,.036),'titanium')
box((.046,0,.034),(.006,.023,.044),'yellow',.001)
for z in (.088,.095,.102):ring(z,z+.0035,.033,.026,'iron',24)
lathe((0,0,0),up,[(.118,.032),(.122,.039),(.205,.039),(.212,.032)],'cobalt',24,False)
for z in (.126,.193):ring(z,z+.006,.0405,.035,'aluminium',24)
box((.0385,0,.162),(.004,.021,.051),'safety',.001)
group('PowerSocket')
# Retractable battery contacts and low-speed end tester.
box((0,0,.946),(2.943,1.063,.121),'paint',.051)
for x in (-.56,.56):box((x,0,1.13),(.129,.129,.271),'iron')
for s in (-1,1):
    for x in (-1.264,1.264):
        box((x,s*.819,.978),(.17,.162,.151),'iron')
        box((x,s*.633,.939),(.151,.428,.104),'iron')
        rod((x,s*.819,.394),(x,s*.819,.947),.032,'bus')
        rod((x,s*.819,.532),(x,s*.819,.854),.061,'gasket')
        rod((x,s*.819,.432),(x,s*.819,.512),.046,'orangeHV')
    pipe([(-1.264,.819*s,1.03),(-1.129,.819*s,1.17),(-.937,.669*s,1.218),(-.424,.146*s,1.258)],.023,'orangeHV')
group('ContactHead')
ring(.971,1.124,.168,.097,'cobalt')
rod((0,0,1.124),(0,0,1.271),.206,'iron',32)
ring(1.103,1.159,.217,.166,'chrome',32)
for j in range(4):
    a=j*pi/2
    radial(a,.169,1.032,(.008,.049,.121),'yellow')
    radial(a,.207,1.207,(.009,.059,.095),'safety')
group('DriveCoupler')
# Datum pins, infeed identification portal and moving laser head.
for x in (-1.348,1.348):
    box((x,0,.879),(.22,.393,.199),'iron',.021)
    box((x,-.18,.96),(.147,.053,.125),'yellow')
    rod((x,-.209,.966),(x,-.229,.966),.049,'rubber')
    box((x,.24,.655),(.112,.122,.398),'blue')
box((0,.242,.479),(2.839,.122,.136),'iron')
group('PowerLocator')
for s in (-1,1):
    box((0,s*1.564,2.207),(4.283,.181,.176),'iron')
    for x in (-2.067,2.067):
        box((x,s*1.564,1.179),(.138,.136,2.113),'zinc')
        box((x,s*1.564,.076),(.291,.284,.093),'iron')
        for k in (-1,1):pin(x+.097*k,s*1.47,.123,.018)
    for x in (-.77,.77):
        box((x,s*1.63,.175),(.174,.451,.3),'iron')
        box((x,s*1.63,.342),(.231,.648,.081),'paint')
        box((x,s*1.63,.397),(.156,.666,.028),'chrome')
        box((x,s*1.63,.053),(.338,.537,.06),'graphite')
    box((0,s*1.564,2.321),(4.218,.059,.052),'chrome')
group('ScanTracks')
for s in (-1,1):
    box((0,s*1.564,2.41),(.442,.224,.146),'paint')
    box((0,s*.468,2.267),(.223,.323,.202),'graphite')
    rod((0,s*.468,2.179),(0,s*.468,2.09),.09,'lens',14)
box((0,0,2.451),(.167,3.197,.147),'paint',.026)
box((0,0,2.366),(.075,2.541,.049),'laser')
group('ScanBar')
box((0,0,0),(.021,1.706,.008),'laser')
group('ScanTrace')
export_parts('power_shop')
