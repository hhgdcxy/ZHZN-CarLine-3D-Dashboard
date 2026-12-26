# A servo spot-welding gun aligned with local +X. The centre of the opposing caps is 680 mm from the wrist.
lathe((0,0,0),(1,0,0),[(0,.077),(.054,.092),(.151,.092),(.176,.107),(.191,.111)],'robot',20)
rod((.183,0,0),(.226,0,0),.105,'iron',20)
rivet_ring((.227,0,0),(1,0,0),.086,8,.009)
box((.307,0,.02),(.169,.18,.196),'titanium',.028)
box((.364,0,.023),(.117,.193,.224),'safety',.021)
for s in (-1,1):
    box((.35,s*.102,.024),(.067,.014,.118),'iron',.019,1)
    rod((.357,.106*s,.027),(.357,.124*s,.027),.029,'satin',10)
    pipe(bez((.021,.069*s,.061),(.069,.191*s,.193),(.386,.171*s,.223),(.447,.071*s,.209)),.013,'blue' if s>0 else 'orange',7)
    pipe(bez((.032,.069*s,-.037),(.093,.148*s,-.147),(.338,.173*s,-.166),(.423,.029*s,-.097)),.011,'black',7)
# The forged lower arm stays above the roller train. A sliding upper electrode closes onto it.
pipe([(.389,0,-.045),(.424,0,-.096),(.49,0,-.114),(.638,0,-.114),(.681,0,-.076)],.032,'oxide',12)
lathe((.68,0,-.094),(0,0,1),[(0,.029),(.032,.03),(.058,.018),(.07,.015),(.086,.008)],'copper',16)
box((.421,0,.144),(.096,.143,.267),'satin',.027)
beam((.427,0,.257),(.68,0,.257),.087,.093,'titanium')
lathe((.68,0,.194),(0,0,1),[(0,.043),(.118,.064),(.226,.064),(.251,.05)],'iron',16)
for j in range(4):rod((.68,0,.329+j*.023),(.68,0,.337+j*.023),.068,'aluminium',14)
pipe(bez((.425,.042,.205),(.38,.144,.543),(.674,.019,.581),(.68,0,.435)),.016,'black',8)
box((.47,-.053,.252),(.084,.029,.048),'green')
group('SpotGun')
rod((.68,0,.092),(.68,0,.266),.027,'chrome',16)
lathe((.68,0,.008),(0,0,1),[(0,.009),(.019,.015),(.034,.021),(.069,.023),(.081,.032),(.097,.029)],'copper',16)
rod((.68,0,.104),(.68,0,.127),.036,'yellow',14)
group('SpotTip')
# Short-lived electrode flash. Its visibility is controlled by the actual squeeze phase.
ball((0,0,0),(.028,.028,.022),'ice',8,5)
for j in range(16):
    a=j*2.399
    u=.024+j*.0049;d=.073+(j*13%17)*.0121
    dz=sin(j*11.11)*.123
    rod((u*cos(a),u*sin(a),dz*u/d),(d*cos(a),d*sin(a),dz),.0042,'ice' if j%4==0 else 'amber',5,.0016)
group('WeldFlash')
# Clamping nest. The robot base is 2.72 m from the conveyor axis.
for s in (-1,1):
    for x in (-1.827,1.827):
        y=s*1.447
        box((x,y,.061),(.571,.571,.122),'navy',.038)
        box((x,y,.483),(.268,.216,.841),'blue',.023)
        box((x,y,.814),(.378,.297,.217),'satin',.041)
        rod((x-.22,y,.831),(x+.22,y,.831),.131,'iron',12)
        rod((x-.25,y,.831),(x+.25,y,.831),.073,'satin',12)
        beam((x,y+s*.431,.084),(x,y,.51),.104,.157,'blue')
        for i in (-1,1):
            bolt((x+.191*i,y-.19,.129),(0,0,1),.035)
            bolt((x+.191*i,y+.19,.129),(0,0,1),.035)
    for x in (-.621,.621):
        box((x,2.713*s,.021),(1.142,1.097,.042),'graphite')
        for v in (-1,1):box((x+.529*v,2.711*s,.049),(.046,1.094,.021),'safety')
    for k in (-1,1):
        x=3.838*k
        pilaster(x,s*2.839,.023,3.759,.186)
        box((x,s*2.839,3.514),(.83,.338,.384),'iron')
        box((x,s*2.839,3.68),(.939,.454,.097),'yellow')
        for t in (-1,1):
            box((x+.184*t,2.627*s,3.49),(.19,.194,.214),'navy')
            rod((x+.184*t,2.654*s,3.49),(x+.184*t,2.48*s,3.49),.069,'lens',12)
        box((x,2.839*s,1.927),(.24,.235,1.536),'orange')
        box((x,2.701*s,1.958),(.12,.061,1.324),'ice')
    box((0,s*3.747,.081),(9.211,.192,.162),'iron')
    for j in range(7):box((0,s*3.747,.189+j*.031),(9.213,.093,.025),'blue' if j%2 else 'orange')
for x in (-3.84,3.84):
    box((x,0,3.883),(.292,6.428,.243),'zinc')
    for y in (-1,1):box((x,y,3.732),(.191,1.691,.068),'led')
group('WeldNest')
# Movable positioning clamps on the four nests. Local +Y points inboard.
box((0,.176,.042),(.148,.386,.13),'safety',.023)
box((0,.383,.089),(.156,.124,.23),'yellow',.024)
box((0,.454,.08),(.132,.067,.127),'iron',.018)
rod((-.111,.316,.036),(.111,.316,.036),.048,'satin',12)
box((0,-.074,-.068),(.158,.173,.247),'satin',.029)
group('BodyClamp')
# Locating beams and racks at the untrimmed-body transfer line.
for x in (-2.718,2.718):
    for y in (-1.287,1.287):
        pilaster(x,y,0,6.94,.167)
        box((x,y,.151),(.499,.449,.302),'blue',.047)
for z in (.298,2.487,4.676,6.865):
    for s in (-1,1):
        box((0,1.259*s,z),(5.721,.163,.213),'blue')
        box((2.721*s,0,z),(.169,2.658,.18),'iron')
        if z<6:
            box((0,.715*s,z+.041),(5.473,.16,.119),'aluminium')
            for v in (-1,1):box((2.362*v,s*1.364,z),(.498,.047,.139),'marking')
for s in (-1,1):
    for j in range(3):
        for d in (-1,1):
            beam((s*2.719,d*1.219,.357+j*2.189),(s*2.719,-d*1.219,2.454+j*2.189),.063,.066,'zinc')
group('BodyRack')

# Rail-mounted storage and retrieval mast, fork platform kept independent for vertical travel.
box((0,0,.188),(6.633,1.71,.377),'yellow',.081)
for s in (-1,1):
    x=s*2.986
    for k in (-1,1):
        box((x,.427*k,3.914),(.221,.216,7.487),'blue')
        box((x-s*.121,.427*k,3.96),(.107,.163,7.043),'iron')
    for j in range(11):beam((x,-.411,.477+j*.631),(x,.411,1.053+j*.631),.079,.084,'fog')
    box((x,0,7.673),(.82,1.496,.32),'yellow')
    for j in (-1,1):
        rod((x,.709*j,.268),(x,.909*j,.268),.262,'iron',14)
        rod((x,.899*j,.268),(x,.942*j,.268),.147,'satin',12)
box((0,0,7.94),(6.886,.488,.229),'blue')
box((0,0,8.08),(6.783,.383,.065),'safety')
group('BodyStacker')
box((0,0,-.138),(5.794,1.998,.217),'iron',.052)
for s in (-1,1):
    box((1.556*s,0,-.033),(.264,2.118,.064),'aluminium')
    box((s*2.788,0,.115),(.193,1.17,.56),'yellow')
    box((s*2.784,0,.425),(.221,.723,.149),'graphite')
group('BodyLift')
export_parts('campus_weld')
