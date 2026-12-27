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
# Transformer cheeks, coolant unions and laminated copper shunts. The upper actuator is fixed.
for s in (-1,1):
    for x in (.271,.409):
        for z in (-.043,.086):rod((x,s*.087,z),(x,s*.105,z),.012,'nickel',6)
    box((.337,s*.104,.079),(.095,.025,.037),'graphite')
    for j in range(5):
        box((.302+j*.017,s*.119,.079),(.007,.009,.03),'satin')
    for j in range(3):
        y=s*(.036+j*.011)
        pipe([(.333,y,-.054),(.362,y,-.114),(.417,y,-.142),(.47,y,-.126),(.499,y,-.102)],.0055,'copper',5)
    # Each service enters through a screwed bulkhead; neither hose is attached to the travelling tip.
    pipe([(.254,s*.083,.039),(.241,s*.138,.054),(.286,s*.144,.151),
          (.441,s*.119,.187),(.521,s*.064,.231),(.581,s*.038,.25)],.009,'blue' if s<0 else 'red',6)
    for x,y,z in ((.256,.11,.046),(.439,.112,.183)):
        rod((x,s*(y-.017),z),(x,s*(y+.016),z),.017,'satin',6)
    box((.503,s*.048,.252),(.139,.011,.046),'iron')
    for q in (.451,.52,.559):rod((q,s*.051,.252),(q,s*.059,.252),.009,'nickel',6)
    rod((.372,s*.116,.026),(.372,s*.135,.026),.016,'graphite',6)
rod((.508,0,.307),(.508,0,.369),.04,'titanium',10)
box((.508,0,.387),(.081,.071,.062),'navy')
box((.508,-.037,.389),(.047,.006,.021),'green')
pipe([(.479,0,.394),(.437,0,.399),(.407,0,.381),(.407,0,.279)],.012,'graphite',6)
for x in (.438,.59):
    rod((x-.017,0,-.112),(x+.017,0,-.112),.037,'titanium',10)
rod((.68,0,-.064),(.68,0,-.052),.032,'iron',12)
rod((.68,0,-.031),(.68,0,-.024),.021,'copper',10)
rod((.68,0,.174),(.68,0,.204),.043,'satin',12)
rod((.68,0,.415),(.68,0,.435),.057,'safety',12)
group('SpotGun')
rod((.68,0,.092),(.68,0,.266),.027,'chrome',16)
lathe((.68,0,.008),(0,0,1),[(0,.009),(.019,.015),(.034,.021),(.069,.023),(.081,.032),(.097,.029)],'copper',16)
rod((.68,0,.104),(.68,0,.127),.036,'yellow',14)
for z in (.049,.065):rod((.68,0,z),(.68,0,z+.005),.024,'oxide',10)
rod((.68,0,.13),(.68,0,.142),.032,'iron',10)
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
def weld_power(x,s):
    # One isolated water-cooled transformer and local pneumatic manifold per weld cell corner.
    y=s*3.199
    box((x,y,.099),(1.14,.729,.184),'iron')
    box((x,y,.776),(1.032,.671,1.243),'enamel')
    box((x,y,1.413),(1.079,.723,.071),'navy')
    box((x,y+s*.342,.789),(.887,.045,1.063),'zinc')
    box((x,y+s*.367,1.099),(.652,.039,.293),'graphite')
    box((x,y+s*.39,1.094),(.49,.016,.181),'screen')
    for j in range(4):
        box((x-.158+j*.105,y+s*.403,1.09),(.067,.011,.077),'green' if j!=3 else 'amber')
    for j in range(6):box((x,y+s*.372,.383+j*.079),(.633,.071,.037),'iron')
    box((x+.378,y+s*.388,.861),(.052,.058,.238),'iron')
    for j in range(4):
        q=x+(j-1.5)*.183
        box((q,y-s*.354,1.102),(.139,.108,.277),'satin')
        box((q,y-s*.415,1.178),(.081,.041,.083),'blue' if j%2==0 else 'red')
        pipe([(q,y-s*.388,.997),(q,y-s*.486,.873),(q,y-s*.489,.319),
              (q,y-s*.411,.113)],.031,'blue' if j%2==0 else 'black',6)
    box((x,y-s*.381,.961),(.897,.123,.064),'iron')
    pipe([(x-.213,y,1.392),(x-.213,y,1.59),(x+.213,y,1.59),(x+.213,y,1.392)],.036,'iron',6)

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
        # Braced locator stand with a filtered air line and valve block behind the pivot.
        box((x,y+s*.137,.429),(.243,.093,.349),'graphite')
        for j in (-1,1):
            u=x+j*.085
            rod((u,y+s*.194,.292),(u,y+s*.194,.547),.035,'satin',8)
            rod((u,y+s*.194,.543),(u,y+s*.194,.602),.043,'blue',8)
            pipe([(u,y+s*.194,.314),(u,y+s*.316,.242),
                  (u,y+s*.465,.112),(u,y+s*.538,.086)],.019,'blue' if j<0 else 'black',6)
        for j in (-1,1):
            rod((x+j*.243,y,.831),(x+j*.271,y,.831),.041,'graphite',6)
            box((x+j*.134,y,.609),(.042,.187,.152),'safety')
        q=1 if x>0 else -1
        for k,m in ((0,'blue'),(.078,'black')):
            pipe([(x,y+s*.519,.088+k),(x+q*.618,y+s*.727,.082+k),
                  (x+q*.618,s*2.585,.085+k),(x+q*.671,s*2.835,.313+k)],.029,m,6)
    for x in (-.621,.621):
        box((x,2.713*s,.021),(1.142,1.097,.042),'graphite')
        for v in (-1,1):box((x+.529*v,2.711*s,.049),(.046,1.094,.021),'safety')
    for k in (-1,1):
        x=3.838*k
        weld_power(k*2.645,s)
        pilaster(x,s*2.839,.023,3.759,.186)
        box((x,s*2.839,3.514),(.83,.338,.384),'iron')
        box((x,s*2.839,3.68),(.939,.454,.097),'yellow')
        for t in (-1,1):
            box((x+.184*t,2.627*s,3.49),(.19,.194,.214),'navy')
            rod((x+.184*t,2.654*s,3.49),(x+.184*t,2.48*s,3.49),.069,'lens',12)
        box((x,2.839*s,1.927),(.24,.235,1.536),'orange')
        box((x,2.701*s,1.958),(.12,.061,1.324),'ice')
        box((x,s*2.971,2.226),(.129,.088,2.087),'iron')
        for i in range(6):box((x,s*2.714,1.313+i*.215),(.163,.083,.029),'graphite')
        for q in (-1,1):
            rod((x+q*.184,s*2.482,3.49),(x+q*.184,s*2.456,3.49),.074,'graphite',12)
            rod((x+q*.184,s*2.451,3.49),(x+q*.184,s*2.438,3.49),.057,'lens',10)
            box((x+q*.184,s*2.529,3.618),(.23,.277,.035),'satin')
        beam((x,s*2.803,3.014),(x,s*2.049,3.878),.094,.103,'iron')
        pipe([(x,s*2.943,3.462),(x,s*3.061,3.266),(x,s*3.074,.722),
              (x,s*3.224,.408),(x,s*3.753,.313)],.047,'black',7)
    box((0,s*3.747,.081),(9.211,.192,.162),'iron')
    for j in range(7):box((0,s*3.747,.189+j*.031),(9.213,.093,.025),'blue' if j%2 else 'orange')
    for j in range(11):box(((j-5)*.882,s*3.747,.245),(.079,.143,.302),'zinc')
for x in (-3.84,3.84):
    box((x,0,3.883),(.292,6.428,.243),'zinc')
    for y in (-1,1):box((x,y,3.732),(.191,1.691,.068),'led')
    for s in (-1,1):
        box((x+s*.165,0,3.903),(.083,6.344,.053),'iron')
        for j in range(5):
            box((x+s*.204,(j-2)*1.38,3.903),(.032,.128,.186),'yellow')
group('WeldNest')
# Movable positioning clamps on the four nests. Local +Y points inboard.
box((0,.176,.042),(.148,.386,.13),'safety',.023)
box((0,.367,.074),(.143,.103,.21),'yellow',.022)
box((0,.421,.037),(.114,.075,.117),'iron',.015)
rod((-.111,.316,.036),(.111,.316,.036),.048,'satin',12)
box((0,-.074,-.068),(.158,.173,.247),'satin',.029)
for s in (-1,1):
    rod((s*.091,.316,.036),(s*.119,.316,.036),.037,'iron',8)
    rod((s*.116,.316,.036),(s*.129,.316,.036),.024,'nickel',6)
    beam((s*.074,.061,.119),(s*.074,.301,.168),.035,.046,'iron')
    rod((s*.075,.264,.083),(s*.114,.264,.083),.021,'graphite',7)
# The contact roller is centred on the hinge plane so both mirrored clamps retract from the tab.
rod((-.043,.46,0),(.043,.46,0),.034,'satin',12)
box((0,.374,.183),(.113,.078,.026),'graphite')
box((0,.163,.127),(.096,.137,.031),'navy')
box((0,.164,.149),(.064,.051,.014),'green')
group('BodyClamp')
# Locating beams and racks at the untrimmed-body transfer line. Two continuous slots in every level
# admit both telescopic fork stages at |x|=1.556. End posts clear the 5.53 m loaded skid, not just the shell.
rack_end=2.903
fork_x=1.556
slot_half=.24
for x in (-rack_end,rack_end):
    for y in (-1.287,1.287):
        pilaster(x,y,0,6.94,.167)
        box((x,y,.151),(.499,.449,.302),'blue',.047)
        box((x,y,.036),(.548,.494,.072),'iron')
        box((x,y,6.939),(.274,.279,.094),'safety')
        for k in (-1,1):box((x+.082*k,y,4.292),(.047,.226,5.205),'titanium')
        for j in range(3):
            z=.3+j*2.189
            s=1 if y>0 else -1
            box((x,y+s*.099,z+.129),(.229,.067,.527),'blue')
            for h in (z+.079,z+.28):box((x,y+s*.139,h),(.092,.027,.059),'zinc')
for z in (.298,2.487,4.676,6.865):
    for s in (-1,1):
        box((rack_end*s,0,z),(.169,2.658,.18),'iron')
        if z>6:
            box((0,1.259*s,z),(5.946,.163,.213),'blue')
            continue
        box((0,1.259*s,z-.072),(5.973,.168,.091),'blue')
        box((0,.715*s,z-.066),(5.614,.165,.087),'iron')
        for a,b in ((-2.876,-fork_x-slot_half),(-fork_x+slot_half,fork_x-slot_half),(fork_x+slot_half,2.876)):
            q=(a+b)*.5
            box((q,1.259*s,z+.034),(b-a,.163,.132),'blue')
            box((q,.715*s,z+.034),(b-a,.174,.132),'aluminium')
            box((q,.715*s,z+.096),(b-a-.016,.118,.012),'iron')
        for v in (-1,1):
            # Rectangular locating pockets, approach chevrons and a reflector under each slot.
            q=v*fork_x
            box((q,1.259*s,z-.059),(.474,.172,.054),'yellow')
            box((q,1.35*s,z-.059),(.097,.019,.039),'graphite')
            box((v*2.362,s*1.364,z),(.498,.047,.139),'marking')
            box((v*2.362,s*1.393,z),(.309,.021,.058),'graphite')
            box((v*2.655,s*.997,z+.053),(.083,.463,.079),'iron')
        box((0,1.361*s,z),(.738,.044,.183),'enamel')
        for j in range(9):
            x=-.248+j*.062
            face([vertex((x+u,1.386*s,z+h)) for u,h in ((-.014,-.055),(.014,-.055),(.014,.055),(-.014,.055))],'graphite',rev=s>0)
for s in (-1,1):
    for j in range(3):
        for d in (-1,1):
            beam((s*rack_end,d*1.219,.357+j*2.189),(s*rack_end,-d*1.219,2.454+j*2.189),.063,.066,'zinc')
        box((s*rack_end,0,1.405+j*2.189),(.079,.211,.211),'iron')
group('BodyRack')

# Rail-mounted storage and retrieval mast, fork platform kept independent for vertical travel.
box((0,0,.054),(6.529,1.671,.1),'iron')
for k in (-1,1):
    box((0,k*.838,.054),(6.482,.093,.099),'yellow')
    for j in range(9):box(((j-4)*.639,k*.891,.052),(.236,.021,.077),'graphite')
for s in (-1,1):
    x=s*3.118
    box((x+s*.062,0,.211),(.396,1.71,.342),'yellow',.043)
    box((x+s*.062,0,.406),(.399,1.451,.129),'iron')
    for k in (-1,1):
        box((x,.427*k,3.914),(.217,.216,7.487),'blue')
        box((x-s*.111,.427*k,3.842),(.087,.166,7.522),'iron')
        box((x-s*.155,.427*k,3.842),(.025,.112,7.522),'chrome')
        box((x+s*.111,.427*k,3.962),(.053,.264,7.433),'anodised')
        box((x+s*.049,k*.538,3.958),(.061,.024,7.424),'satin')
        rod((x+s*.198,k*.233,.411),(x+s*.198,k*.233,7.77),.024,'graphite',7)
        # Survey marks on the fixed uprights provide a visual reference for the moving carriage.
        for j in range(21):
            z=.769+j*.313
            box((x-.032*s,k*.546,z),(.122 if j%4==0 else .058,.025,.024),'white')
    for j in range(11):beam((x,-.411,.477+j*.631),(x,.411,1.053+j*.631),.079,.084,'fog')
    for j in range(12):box((x,0,.442+j*.631),(.072,.842,.054),'satin')
    box((x-s*.098,0,7.673),(.793,1.496,.32),'yellow')
    box((x-s*.097,0,7.819),(.819,1.518,.086),'iron')
    for j in (-1,1):
        q=s*3.206
        rod((q,.703*j,.229),(q,.903*j,.229),.226,'iron',16)
        rod((q,.902*j,.229),(q,.921*j,.229),.179,'satin',14)
        rod((q,.919*j,.229),(q,.957*j,.229),.072,'graphite',10)
        for a in range(6):
            u=.116*cos(a*pi/3)
            h=.229+.116*sin(a*pi/3)
            rod((q+u,.919*j,h),(q+u,.943*j,h),.019,'iron',6)
        box((x,j*.624,.569),(.291,.221,.324),'blue')
        box((x,j*.742,.602),(.173,.035,.141),'midnight')
        box((x,j*.763,.602),(.121,.017,.056),'green')
        # Cable sheaves on each end of the overhead crossmember.
        rod((x-s*.139,j*.482,7.525),(x-s*.139,j*.784,7.525),.229,'graphite',14)
        rod((x-s*.139,j*.78,7.525),(x-s*.139,j*.809,7.525),.181,'zinc',14)
        rod((x-s*.139,j*.806,7.525),(x-s*.139,j*.842,7.525),.078,'iron',8)
        box((x+.126*s,.601*j,2.326),(.249,.198,1.043),'enamel')
        for m in range(5):box((x+.126*s,.714*j,2.437+m*.067),(.163,.029,.034),'iron')
        box((x+.126*s,.716*j,2.091),(.191,.057,.172),'navy')
        box((x+.126*s,.754*j,2.109),(.139,.026,.061),'green')
        pipe([(x+.142*s,j*.623,1.836),(x+.174*s,j*.64,1.682),
              (x+.186*s,j*.599,1.49),(x+.186*s,j*.567,.652)],.031,'graphite',6)
box((0,0,7.94),(6.886,.488,.229),'blue')
box((0,0,8.08),(6.783,.383,.065),'safety')
for s in (-1,1):
    box((0,s*.268,7.94),(6.619,.072,.112),'iron')
    for q in (-1,1):
        beam((s*3.112,q*.421,7.074),(s*2.193,q*.209,7.896),.139,.138,'satin')
        box((s*2.387,q*.307,7.951),(.613,.051,.127),'enamel')
    rod((s*1.471,0,7.672),(s*2.182,0,7.672),.167,'iron',12)
    for j in range(6):
        u=s*(1.52+j*.095)
        rod((u,0,7.672),(u+s*.041,0,7.672),.183,'satin',10)
    box((s*1.821,0,7.812),(.49,.383,.169),'iron')
box((0,0,7.756),(1.649,.342,.163),'graphite')
box((0,0,7.664),(1.524,.233,.059),'led')
group('BodyStacker')
box((0,0,-.181),(5.713,1.998,.131),'iron',.04)
for a,b in ((-2.81,-fork_x-slot_half),(-fork_x+slot_half,fork_x-slot_half),(fork_x+slot_half,2.81)):
    box(((a+b)/2,0,-.077),(b-a,1.959,.071),'titanium')
for s in (-1,1):
    box((fork_x*s,0,-.091),(.478,2.118,.105),'aluminium')
    for k in (-1,1):
        box((fork_x*s+k*.218,0,-.042),(.023,2.095,.015),'graphite')
        box((s*2.848,k*.424,.208),(.136,.284,.831),'yellow')
        for h in (.039,.462):
            rod((s*2.879,k*.343,h),(s*2.879,k*.547,h),.065,'chrome',10)
            rod((s*2.879,k*.547,h),(s*2.879,k*.589,h),.031,'iron',8)
        box((s*2.839,k*.628,.312),(.129,.219,.499),'blue')
        box((s*2.841,k*.745,.312),(.082,.038,.122),'amber')
        box((s*1.283,k*.998,-.171),(2.438,.061,.099),'safety')
    box((s*2.845,0,.592),(.139,.937,.119),'graphite')
    box((s*2.85,0,.218),(.127,.643,.387),'iron')
    box((s*2.841,0,.642),(.126,.521,.035),'zinc')
group('BodyLift')
export_parts('campus_weld')
