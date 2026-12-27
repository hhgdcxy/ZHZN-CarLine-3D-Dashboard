# Cutaway, recirculating downdraft booth. The visitor side remains optically open.
palette({'spray':('b6dce8',.43,.01,.16),'enclosure':('dbe8e9',.34,.17),'cyan':('198789',.33,.37)})
def pressure_dial(x,y,z,r):
    rod((x,y+.084,z),(x,y,z),r,'graphite',12)
    rod((x,y-.002,z),(x,y-.018,z),r*.848,'enamel',12)
    beam((x,y-.021,z),(x+r*.418,y-.021,z+r*.446),.013,.012,'red')
    rod((x,y-.021,z),(x,y-.029,z),r*.137,'iron',7)

def ceiling_filter(x,s):
    # A service panel lifts off the filter tray. Stainless bevel, latches and outlet louvres face up.
    y=s*2.158
    box((x,y,4.865),(1.278,1.379,.138),'zinc')
    box((x,y,4.942),(1.157,1.201,.038),'iron')
    for k in range(8):
        box((x,y-.511+k*.146,4.994),(1.099,.104,.034),'satin',rot=Matrix.Rotation(.458,3,'X'))
    for k in (-1,1):
        box((x+.562*k,y,4.999),(.057,1.211,.077),'enamel')
        box((x,y+k*.642,4.947),(.242,.069,.029),'graphite')

box((0,0,.079),(12.231,6.337,.158),'iron')
for s in (-1,1):
    box((0,s*2.212,.206),(12.055,1.635,.171),'enclosure')
    box((0,s*1.386,.298),(12.105,.107,.142),'cyan')
    for j in range(77):
        x=-5.945+j*.1565
        pad(x,s*2.146,.301,.052,1.254,'titanium')
    for j in range(9):box(((j-4)*1.448,s*2.146,.31),(.049,1.269,.019),'zinc')
    for k in (-1,1):
        box((0,s*2.146+k*.638,.307),(11.982,.042,.049),'zinc')
        box((k*4.743,s*2.962,2.374),(.163,.247,3.196),'cyan')
        box((k*4.743,s*2.824,2.377),(.094,.066,2.952),'ice')
        box((k*4.731,s*3.084,2.379),(.098,.071,3.189),'zinc')
    # Narrow return plenums and grilles stay below the visitor's line of sight.
    for k in range(8):
        x=(k-3.5)*1.476
        box((x,s*3.096,.487),(1.287,.093,.194),'iron')
        for j in range(3):box((x,s*3.151,.429+j*.054),(1.24,.042,.017),'satin')
    for x in (-4.081,4.081):
        box((x,s*3.058,.651),(.088,.238,.747),'cyan')
        box((x,s*3.186,.763),(.114,.059,.157),'graphite')
        box((x,s*3.221,.764),(.074,.016,.081),'green')
    for x in (-5.994,5.994):
        pilaster(x,s*2.889,.149,4.376,.338)
        box((x,s*2.889,3.221),(.367,.389,1.751),'aluminium')
        box((x,s*2.884,2.083),(.396,.413,.184),'paint')
    box((0,s*2.942,.534),(12.107,.29,.42),'facade')
    box((0,s*3.097,.607),(12.115,.055,.097),'paint')
    box((0,s*2.927,4.205),(12.342,.38,.629),'enamel')
    box((0,s*3.131,4.103),(12.188,.043,.154),'paint')
    for j in (-1,1):
        y=s*(2.482+.083*j)
        rod((-5.935,y,3.28),(5.935,y,3.28),.054,'chrome',10)
    box((0,s*2.489,3.376),(11.828,.192,.101),'iron')
    box((0,s*2.632,3.569),(11.807,.188,.131),'zinc')
    for i in range(11):
        box(((i-5)*1.071,s*2.671,3.663),(.083,.193,.176),'cyan')
    for i,m in enumerate(('blue','red','satin')):
        y=s*(2.612+.076*i)
        rod((-5.747,y,3.644),(5.747,y,3.644),.028,m,7)
    for x in (-5.532,-4.227,4.227,5.532):
        box((x,s*2.476,3.254),(.133,.376,.247),'zinc')
        box((x,s*2.461,3.114),(.171,.295,.096),'cyan')
    for x in (-4.561,4.561):
        beam((x,2.87*s,3.952),(x,1.823*s,3.49),.187,.173,'enamel')
        box((x,2.433*s,3.414),(.248,.68,.12),'iron')
for x in (-5.88,5.88):
    box((x,0,4.28),(.512,6.148,.747),'enamel')
    box((x,0,3.853),(.264,5.483,.111),'led')
    box((x,0,3.701),(.311,5.844,.133),'paint')
    for s in (-1,1):
        box((x,2.123*s,2.047),(.401,.18,3.254),'cyan')
        box((x,2.027*s,2.048),(.218,.125,3.127),'ice')
        # Photoelectric presence sensors at the booth entrance and exit.
        for z in (1.181,2.458):
            box((x+.162,s*2.137,z),(.178,.246,.163),'iron')
            rod((x+.162,s*2.048,z),(x+.162,s*1.941,z),.049,'lens',9)
            box((x+.162,s*2.054,z+.088),(.159,.121,.029),'yellow')
        pipe([(x-.064,s*2.28,.703),(x-.064,s*2.313,3.32),
              (x-.064,s*2.526,3.637),(x-.064,s*2.75,3.637)],.044,'satin',7)
box((0,2.989,2.329),(11.772,.138,3.164),'laminated')
for x in (-4.378,-2.189,0,2.189,4.378):
    box((x,2.968,2.347),(.19,.133,3.342),'white')
    box((x,2.871,2.353),(.091,.091,3.141),'ice')
for j in range(6):
    x=(j-2.5)*1.843
    box((x,2.873,1.101),(1.583,.104,.642),'enclosure')
    for k in range(6):box((x,2.801,.884+k*.089),(1.433,.075,.034),'titanium')
    box((x,2.811,3.668),(1.758,.132,.138),'enamel',rot=Matrix.Rotation(.64,3,'X'))
    box((x,2.707,3.595),(1.561,.076,.068),'ice',rot=Matrix.Rotation(.64,3,'X'))
for s in (-1,1):
    # Air return risers are set against the back wall so the process remains visible from the front.
    x=s*5.296
    box((x,3.16,2.427),(.675,.359,3.949),'zinc')
    for j in range(5):box((x,3.157,.759+j*.823),(.741,.421,.081),'iron')
    box((x,3.156,4.473),(.728,.412,.591),'cyan')
    box((x,3.133,4.953),(.531,.376,.412),'zinc')
    box((x,3.02,5.171),(.554,.589,.261),'zinc')
    box((x,2.978,5.316),(.432,.396,.083),'cyan')
    for q in (1.748,3.492):
        box((s*q,3.031,4.973),(.123,.376,.392),'iron')
        box((s*q,3.031,5.217),(.147,.393,.048),'zinc')
for i,m in enumerate(('blue','satin','cyan')):
    y=2.924+.118*i
    rod((-5.326,y,5.176),(5.327,y,5.176),.041,m,8)
# Filters and per-stage airflow plenums
for s in (-1,1):
    box((0,s*2.069,4.641),(12.233,2.008,.346),'enclosure')
    for j in range(8):ceiling_filter((j-3.5)*1.467,s)
    box((0,s*1.003,4.301),(11.641,.099,.096),'led')
    box((0,s*1.239,4.861),(11.963,.21,.097),'cyan')
    for j in range(11):
        box(((j-5)*1.133,s*1.239,4.949),(.102,.241,.133),'iron')
        box(((j-5)*1.133,s*1.239,5.06),(.19,.227,.073),'zinc')
    for k,m in enumerate(('satin','blue')):
        y=s*(1.192+k*.094)
        rod((-5.901,y,5.012),(5.901,y,5.012),.035,m,7)
box((0,0,4.507),(11.988,2.147,.151),'laminated')
for j in range(9):box((j*1.39-5.55,0,4.641),(.107,2.239,.176),'iron')
box((0,-3.153,4.367),(7.492,.151,.991),'midnight')
box((0,-3.237,3.904),(7.493,.167,.092),'paint')
for i in (-1,1):
    x=5.382*i
    box((x,-3.167,1.57),(.674,.312,1.964),'enamel',.063)
    box((x,-3.341,1.979),(.557,.063,.481),'screen',.035)
    for j in range(3):
        box((x-.151+j*.148,-3.396,1.426),(.107,.079,.137),['green','amber','ruby'][j])
    for k in range(5):box((x,-3.334,.763+.087*k),(.491,.043,.029),'navy')
    box((x,-3.378,2.083),(.421,.019,.044),'turquoise')
    for j in range(6):
        box((x-.166+.065*j,-3.381,1.924),(.041,.018,.069+.137*abs(sin(j*.93))),'blue')
    rod((x,-3.339,1.204),(x,-3.401,1.204),.089,'safety',8)
    rod((x,-3.4,1.204),(x,-3.449,1.204),.053,'red',8)
    box((x,-3.183,2.555),(.349,.223,.096),'zinc')
    rod((x,-3.183,2.575),(x,-3.183,3.184),.037,'iron',8)
    for k,m in enumerate(('green','amber','red')):
        rod((x,-3.183,2.908+k*.122),(x,-3.183,3.018+k*.122),.073,m,9)
    box((x-i*.317,-3.186,1.697),(.081,.241,.849),'iron')
    for k in range(2):pressure_dial(x-i*.379,-3.308,1.947-k*.312,.117)
    pipe([(x,-3.214,.572),(x,-3.231,.299),(x-i*.307,-3.231,.26),(x-i*.481,-3.064,.23)],.039,'black',7)
group('PaintBooth')

# A moving U-shaped carriage over the car. Lateral atomisers and a top manifold share its X coordinate.
box((0,0,3.241),(.29,4.376,.264),'cyan',.053)
for k,m in enumerate(('blue','satin','copper')):
    rod((-.101+k*.101,-2.116,3.412),(-.101+k*.101,2.116,3.412),.034,m,7)
for i in range(7):box((0,(i-3)*.613,3.393),(.316,.064,.136),'iron')
for s in (-1,1):
    # Open trolley cheeks straddle the two fixed rails; lower follower rollers run underneath them.
    box((0,s*2.202,3.245),(.647,.228,.432),'paint',.034)
    box((0,s*2.673,3.184),(.659,.076,.334),'cyan')
    box((0,s*2.452,2.989),(.648,.494,.061),'iron')
    box((0,s*2.213,3.47),(.577,.231,.043),'enclosure')
    box((0,s*2.724,3.18),(.291,.039,.157),'iron')
    box((0,s*2.751,3.18),(.187,.029,.069),'green')
    for j in (-1,1):
        rod((.206*j,s*2.291,3.125),(.206*j,s*2.728,3.125),.052,'iron',12)
        for q in (2.399,2.565):
            rod((.206*j,s*(q-.046),3.125),(.206*j,s*(q+.046),3.125),.1,'satin',12)
        rod((.206*j,s*2.708,3.125),(.206*j,s*2.745,3.125),.061,'zinc',7)
    box((0,s*1.824,1.962),(.228,.281,2.487),'cyan',.037)
    box((.125,s*1.824,1.951),(.115,.167,2.288),'satin',.035)
    for k,m in enumerate(('blue','satin','red')):
        x=(k-1)*.062
        rod((x,s*1.994,.822),(x,s*1.994,2.917),.018,m,7)
    for z in (.843,1.246,1.662,2.108,2.581,2.88):
        box((0,s*1.992,z),(.225,.114,.049),'graphite')
    box((0,s*1.997,2.637),(.26,.131,.541),'enclosure')
    for q in (0,1,2):
        box((0,s*2.077,2.494+q*.137),(.182,.043,.082),'iron')
        box((.052,s*2.105,2.494+q*.137),(.049,.03,.043),'green')
    for k in (-1,1):
        beam((k*.134,s*1.836,2.798),(k*.134,s*1.411,3.153),.064,.073,'zinc')
        rod((k*.163,s*1.827,.809),(k*.163,s*1.827,2.851),.024,'chrome',7)
    box((0,s*1.858,.741),(.372,.333,.103),'iron')
    for j in range(3):
        z=1.043+j*.414
        box((0,s*1.767,z),(.317,.328,.283),'enamel',.033)
        lathe((0,s*1.641,z),(0,-s,0),[(0,.114),(.132,.119),(.19,.088),(.293,.062)],'satin',16)
        rod((0,s*1.348,z),(0,s*1.301,z),.072,'paint',16)
        rod((0,s*1.301,z),(0,s*1.275,z),.047,'iron',16)
        # Atomiser bell, retainer and paired air/paint feed at each lateral nozzle.
        rod((0,s*1.477,z),(0,s*1.442,z),.111,'iron',12)
        rod((0,s*1.312,z),(0,s*1.284,z),.078,'zinc',12)
        rod((0,s*1.282,z),(0,s*1.269,z),.049,'graphite',10)
        for k in (-1,1):
            box((k*.173,s*1.79,z),(.044,.193,.194),'iron')
            rod((k*.187,s*1.787,z),(k*.216,s*1.787,z),.052,'satin',8)
        q=(j-1)*.071
        pipe(bez((q,s*1.908,z),(q-.166,s*(2.461+.086*j),z+.269),
                 (q-.248,s*2.287,2.813),(q-.137,s*2.184,3.126))[::2],.024,['blue','red','copper'][j])
        rod((q,s*1.899,z),(q,s*1.997,z),.042,'iron',7)
    for i in (0,1):
        y=s*(.236+i*.461)
        rod((0,y,3.171),(0,y,2.807),.083,'satin',12)
        lathe((0,y,2.81),(0,0,-1),[(0,.123),(.113,.106),(.207,.06)],'enamel',14)
        rod((0,y,2.631),(0,y,2.565),.063,'paint',14)
        rod((0,y,2.593),(0,y,2.572),.072,'zinc',12)
        rod((0,y,2.566),(0,y,2.556),.043,'graphite',12)
        rod((0,y,2.754),(0,y,2.713),.122,'iron',12)
        rod((0,y,2.884),(0,y,2.924),.097,'cyan',12)
        pipe([(.068,y,2.851),(.197,y,2.854),(.254,y,2.912),
              (.254,y,3.166),(.177,y,3.228),(.123,y,3.228)],.017,'blue' if i else 'copper',7)
        for k in (-1,1):rod((k*.105,y,2.954),(k*.105,y,3.132),.019,'satin',7)
group('SprayBridge')
for s in (-1,1):
    for j in range(3):
        z=1.043+j*.414
        lathe((0,1.267*s,z),(0,-s,0),[(0,.015),(.167,.071),(.51,.219)],'spray',12,True,False)
    for y in (.238,.699):
        lathe((0,s*y,2.561),(0,0,-1),[(0,.021),(.307,.122),(.781,.301)],'spray',12,True,False)
group('SprayFan')
# Colour inspection tunnel, with a continuous field of reflected light bands.
for i in range(9):
    x=(i-4)*1.238
    # The viewing side is a separate removable guard for the inspection close-up.
    for s in (-1,):
        box((x,s*2.642,1.842),(.208,.21,3.684),'graphite')
        box((x,s*2.529,1.814),(.107,.069,3.372),'led')
        beam((x,s*2.54,2.993),(x,s*1.946,3.519),.128,.109,'ice')
        box((x,s*2.649,.366),(.322,.319,.732),'paint')
        box((x,s*2.693,3.533),(.298,.267,.264),'titanium')
        box((x,s*2.825,3.531),(.179,.064,.107),'zinc')
        for z in (.211,.562):
            rod((x,s*2.797,z),(x,s*2.844,z),.046,'iron',6)
group('OpticWindow')
for i in range(9):
    x=(i-4)*1.238
    box((x,0,3.671),(.207,5.523,.241),'iron')
    box((x,0,3.539),(.109,4.456,.061),'ice')
    box((x,2.642,1.842),(.208,.21,3.684),'graphite')
    box((x,2.529,1.814),(.107,.069,3.372),'led')
    beam((x,2.54,2.993),(x,1.946,3.519),.128,.109,'ice')
    box((x,2.649,.366),(.322,.319,.732),'paint')
    box((x,2.693,3.533),(.298,.267,.264),'titanium')
    box((x,2.825,3.531),(.179,.064,.107),'zinc')
    for z in (.211,.562):rod((x,2.797,z),(x,2.844,z),.046,'iron',6)
for s in (-1,1):
    for z in (3.76,.108):box((0,s*2.62,z),(10.491,.393,.201),'iron')
    box((0,2.821*s,3.782),(10.136,.104,.133),'paint')
box((0,-2.965,3.816),(6.128,.213,.733),'graphite')
box((0,2.833,1.989),(10.364,.051,3.464),'midnight')
for s in (-1,1):
    box((0,s*2.254,.139),(10.319,.197,.159),'titanium')
    box((0,s*2.254,.232),(10.309,.131,.038),'ice')
    for j in range(8):
        x=(j-3.5)*1.238
        box((x,s*2.645,3.942),(1.16,.522,.189),'iron')
        box((x,s*2.645,4.051),(1.077,.454,.052),'zinc')
        for k in range(5):pad(x-.371+k*.181,s*2.645,4.082,.078,.348,'titanium')
    for j,m in enumerate(('satin','blue')):
        y=s*(2.468+.194*j)
        rod((-4.886,y,4.179),(4.886,y,4.179),.036,m,7)
    for x in (-4.827,-2.493,0,2.493,4.827):box((x,s*2.563,4.138),(.08,.384,.18),'iron')
    for q in (-1,1):
        # OpticTracks ends at z=2.987. Carry both ends from a beam above the scanner stroke.
        box((q*2.906,s*1.374,3.252),(.143,.156,.547),'satin')
        box((q*2.906,s*1.374,3.028),(.196,.195,.104),'iron')
        box((q*2.906,s*1.374,3.48),(.223,.219,.111),'yellow')
        beam((q*2.906,s*1.374,3.142),(q*2.906,s*1.891,3.518),.066,.076,'iron')
        # Line-scan optics at either portal. Leave the central scanner path and sightline unobstructed.
        x=q*4.513
        y=s*2.021
        beam((x,s*2.598,3.727),(x,y,3.023),.079,.099,'iron')
        box((x,y,3.018),(.484,.374,.257),'enamel')
        box((x,y,2.881),(.499,.398,.091),'titanium')
        for k in (-1,1):
            p=x+k*.131
            rod((p,y,2.853),(p,y-s*.135,2.699),.091,'graphite',11)
            rod((p,y-s*.131,2.703),(p,y-s*.164,2.665),.066,'lens',11)
        box((x,y-s*.202,3.034),(.224,.051,.078),'green')
        pipe([(x+.114,y,3.111),(x+.236,y,3.348),(x+.236,s*2.481,3.733)],.037,'black',7)
for x in (-2.906,2.906):
    box((x,0,3.581),(.193,5.255,.147),'titanium')
    for s in (-1,1):
        box((x,s*2.524,3.54),(.214,.339,.269),'iron')
for j in range(8):
    x=(j-3.5)*1.238
    box((x,2.784,1.978),(1.044,.069,3.108),'iron')
    for s in (-1,1):
        box((x+s*.331,2.739,1.96),(.081,.066,2.988),'ice')
    box((x,2.719,1.966),(.064,.079,2.931),'enamel')
    for y in (-1.799,1.799):
        box((x,y,3.691),(.979,1.326,.042),'midnight')
        for k in (-1,1):box((x+k*.296,y,3.647),(.056,1.171,.063),'ice')
group('LightTunnel')
# Sealed paint mixing skids and colour pots.
box((0,0,.116),(6.842,3.782,.232),'iron')
for x in (-2.22,0,2.22):
    lathe((x,0,0),(0,0,1),[(.246,.624),(.38,.887),(2.644,.891),(2.772,.741),(2.894,.337)],'chrome',22)
    rod((x,0,1.377),(x,0,2.021),.904,'paint',22)
    for z in (.603,2.371):rod((x,0,z),(x,0,z+.091),.923,'iron',22)
    rod((x,0,2.893),(x,0,3.379),.224,'blue',12)
    pipe([(x+.389,0,2.789),(x+.389,0,3.413),(x+.389,1.553,3.413)],.057,'satin')
    box((x,-.962,1.69),(.691,.104,.4),'white')
    box((x,-1.035,1.715),(.504,.059,.203),'screen')
    # Fin-cooled agitator, mixer head, fill tube and isolation valve.
    rod((x,0,2.874),(x,0,2.953),.314,'iron',12)
    rod((x,0,3.357),(x,0,3.423),.248,'enclosure',12)
    for i in range(8):
        a=i*pi/4
        box((x+.224*cos(a),.224*sin(a),3.141),(.066,.024,.351),'cyan',rot=Matrix.Rotation(a,3,'Z'))
    box((x,-.273,3.158),(.212,.157,.188),'navy')
    rod((x-.414,0,2.719),(x-.414,0,2.951),.167,'satin',12)
    rod((x-.414,0,2.934),(x-.414,0,2.993),.211,'iron',12)
    box((x-.414,0,3.012),(.246,.092,.065),'paint')
    pipe([(x,-.694,2.579),(x,-.883,2.717),(x,-1.097,2.723),
          (x,-1.239,2.868),(x,-1.239,3.379),(x,-1.553,3.581)],.044,'satin',7)
    for z in (2.958,3.128):rod((x,-1.24,z),(x,-1.24,z+.054),.079,'iron',8)
    rod((x,-1.219,3.074),(x,-1.423,3.074),.032,'satin',7)
    box((x,-1.431,3.074),(.296,.048,.059),'red')
    pressure_dial(x+.281,-1.016,2.244,.135)
    rod((x+.281,-.77,2.24),(x+.281,-.971,2.24),.045,'iron',7)
    for q in (-1,1):
        box((x+q*.331,-.907,1.181),(.064,.126,.432),'cyan')
        box((x+q*.331,-.973,1.181),(.04,.028,.309),'ice')
        box((x+q*.091,-1.075,1.715),(.111,.029,.069),'turquoise')
        box((x+q*.441,-.574,.377),(.172,.168,.316),'iron')
    # Bottom outlet, return elbow and flanged couplings terminate at a service tray.
    pipe([(x,-.718,.583),(x,-1.04,.583),(x,-1.153,.477),(x,-1.153,.267)],.072,'satin',8)
    rod((x,-.906,.583),(x,-.967,.583),.108,'navy',9)
    box((x,-1.159,.322),(.294,.361,.179),'graphite')
    for k in (-1,1):
        box((x+k*.843,-.596,.339),(.226,.241,.209),'zinc')
for s in (-1,1):
    for z in (3.393,3.61):rod((-3.269,1.554*s,z),(3.271,1.554*s,z),.064,'satin',10)
    for x in (-3.221,3.221):pilaster(x,s*1.581,0,3.778,.114)
    for x in (-3.222,3.222):
        box((x,s*1.554,3.502),(.228,.226,.394),'iron')
        rod((x,s*1.548,.117),(x,s*1.548,.333),.118,'cyan',8)
    box((0,s*1.826,.227),(6.749,.096,.166),'paint')
group('MixingPot')
export_parts('campus_paint')
