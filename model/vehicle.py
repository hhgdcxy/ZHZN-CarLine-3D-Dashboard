# Uses the shared body contours from profiles.py
def panels(xs,m,sign,offset=0):
    surf([side_row(x,sign,offset) for x in xs],m,False,False,True,sign<0)
def hood(xs,glass=False):
    rows=[]
    for x in xs:
        h=top(x);edge=(h-.056 if glass else belt(x)+.025)
        w=roofW(x) if glass else width(x)-.071
        rows.append([(x,w*k,h-(h-edge)*abs(k)**2.7) for k in [-1,-.91,-.75,-.45,0,.45,.75,.91,1]])
    surf(rows,'window' if glass else 'paint',False,False,True,True)
for sign in (-1,1):
    for s in (-1,1):
        xs=series(1.071,1.082,1)+[1.48-.397*cos(i*pi/32) for i in range(33)]+series(1.878,2.46,20)
        panels(sorted(x*s for x in xs),'paint',sign)
        arc=[(s*(1.48-.395*cos(i*pi/32)),sign*.938,.365+.395*sin(i*pi/32)) for i in range(33)]
        surf([[(x,y,z),(x,sign*.635,z)] for x,y,z in arc],'black',False,False,True,s*sign<0)
        pipe(arc,.009,'graphite',6)
        box((s*1.079,sign*.889,.573),(.034,.099,.758),'paint',.014)
    box((0,sign*.887,.211),(2.157,.115,.119),'paint',.025)
    box((.01,sign*.887,.16),(2.21,.125,.047),'graphite',.014)
    box((.0,sign*.872,.291),(2.159,.071,.037),'satin',.01)
    box((-.119,sign*.853,.642),(.08,.068,.73),'black',.013)
    beam((-.12,sign*.853,.97),(-.154,sign*.679,1.493),.059,.052,'black')
    for g,h in [(-1.982,-1.07),(1.066,1.375)]:
        surf([[(x,sign*(width(x)-.074),belt(x)+.02),(x,sign*roofW(x),top(x)-.047)] for x in series(g,h,9)],'paint',False,False,True,sign<0)
    pts=[(x,sign*roofW(x),top(x)-.044) for x in series(-1.967,1.358,24)]
    pipe(pts,.037,'paint',12)
    for g,h in [(-1.671,-1.27),(.471,1.23)]:
        pipe([(x,sign*(roofW(x)+.009),top(x)-.058) for x in series(g,h,8)],.029,'paint',8)
hood(series(-2.46,-1.946,14));hood(series(1.282,2.46,24))
for s in (-1,1):
    bumper(s)
    # Keep the side members inside the wheel wells (tyre starts at |y| = .731).
    box((1.84*s,0,.526),(.925,1.366,.374),'black',.073)
    box((1.214*s,0,.559),(.348,1.356,.572),'graphite',.055)
    box((1.134*s,0,.269),(.164,1.364,.098),'iron',.026)
box((0,0,.267),(2.16,1.753,.092),'black',.041)
group('Shell')
for s in (-1,1):
    for j,(a,b) in enumerate([(-1.067,-.133),(-.119,1.064)]):
        panels(series(a,b,12),'paint',s,.005)
        xs=series(a,b,12)
        surf([[(x,s*(width(x)-.066),belt(x)+.021),(x,s*roofW(x),top(x)-.069)] for x in xs],'window',False,False,True,s<0)
        pipe([(x,s*(width(x)-.042),belt(x)+.012) for x in xs],.014,'chrome',6)
        box(((a+b)/2,s*.857,.612),(b-a-.012,.08,.638),'armrest',.04)
        box((a+.193,s*(width(a+.193)+.002),.801),(.171,.022,.029),'chrome',.014,1)
        if j==1:
            beam((.91,s*.86,.961),(.827,s*1.031,1.027),.044,.055,'black')
            ball((.812,s*1.039,1.036),(.102,.102,.05),'paint',20,10)
            ball((.76,s*1.046,1.032),(.042,.091,.042),'window')
        group('Door'+('L' if s>0 else 'R')+str(j))
hood(series(-1.955,1.31,34),True)
for x in (-.941,.395):box((x,0,top(x)-.06),(.051,1.337,.025),'black')
group('Glass')
# High voltage harness and dashboard
for s in (-1,1):
    pipe([(-1.11,s*.537,.335),(-.613,s*.418,.33),(.66,s*.418,.332),(.873,s*.471,.64),(.884,s*.74,.703)],.017,'amber')
    pipe([(-1.12,s*.594,.335),(-.613,s*.488,.33),(.618,s*.497,.332),(.861,s*.569,.64)],.012,'cobalt')
# Formed instrument carrier swept between the A pillars. Smooth turnover at the
# windscreen, recessed face for the outlets, wrapped lower valance.
rows=[]
for u in series(-1,1,22):
    offset=.034*u*u
    rows.append([(x+offset,u*.832,z-.026*u*u) for x,z in
                 ((.798,.65),(.755,.675),(.732,.725),(.723,.808),(.719,.862),
                  (.728,.902),(.76,.924),(.875,.95),(1.068,.972),(1.174,.973),
                  (1.223,.941),(1.214,.752),(1.151,.682))])
surf(rows,'graphite',True,True,True)
# Permanent toe board screens the forward run of the underfloor harness.
for s in (-1,1):
    surf([[(x,y*s,z) for x,z in ((.46,.351),(.578,.358),(.623,.412),
          (.654,.521),(.686,.634),(.743,.711),(.852,.714))]
          for y in (.109,.189,.413,.622,.792)],'backing',False,False,True,s<0)
    box((.358,s*.454,.354),(.54,.628,.03),'backing',.045)
    box((-.541,s*.457,.354),(.435,.662,.03),'backing',.039)
box((.759,0,.823),(.096,1.613,.059),'armrest',.021)
box((.707,0,.89),(.04,.383,.232),'black',.012,0)
box((.684,0,.89),(.012,.361,.209),'black',.009,0)
box((.687,.397,.915),(.077,.314,.129),'black',.024,0)
box((.642,.397,.915),(.019,.281,.083),'black',.018,0)
rod((.846,.402,.733),(.507,.402,.867),.043,'black')
lathe((.506,.407,.878),(1,0,-.265),[(.016*cos(i*pi/5),.154+.016*sin(i*pi/5)) for i in range(11)],'black',48,True,False)
for i in range(3):
    t=i*2*pi/3-.5*pi
    beam((.508,.407,.878),(.509+.038*sin(t),.407+.151*cos(t),.878+.148*sin(t)),.029,.034,'graphite')
box((.51,.407,.885),(.051,.149,.089),'black',.026,0)
box((.217,0,.512),(.954,.264,.212),'backing',.062,2,None,5)
box((.207,0,.618),(.66,.21,.033),'black',.041)
prism([(.505,.614),(.517,.63),(.682,.797),(.744,.798),(.749,.507),(.624,.434)],.226,0,'backing')
group('Cockpit')
for x in (-.796,.031):
    for side in (-1,1):
        seat(x,side*.437,side)
group('Seats')
# 245/45 R20. Crown diameter 730 mm, 245 mm section. Axle +Y faces out.
profile=[(.0,.364),(.049,.363),(.075,.362),(.09,.359),(.101,.353),
         (.11,.344),(.117,.332),(.121,.316),(.121,.278),(.118,.264),(.108,.247)]
lathe((0,0,0),(0,1,0),[(-y,r) for y,r in profile[:0:-1]]+profile,'tyre',64,True,False)
lathe((0,0,0),(0,1,0),[(-.11,.255),(.111,.255),(.121,.25),(.119,.232),(.092,.221),(-.11,.226),(-.11,.255)],'titanium',56,True,False)
lathe((0,0,0),(0,1,0),[(.118,.255),(.123,.25),(.124,.242),(.121,.239)],'chrome',56,True,False)
lathe((0,0,0),(0,1,0),[(.061,.061),(.081,.075),(.109,.075),(.118,.068)],'iron',32)
rod((0,.118,0),(0,.127,0),.035,'chrome',28)
# Clear the five sockets at r=57.15 mm. Forked blades meet behind their faces.
for j in range(10):
    a=pi*j/5
    def spoke(r,da,axial):
        return (r*cos(a+da),axial,r*sin(a+da))
    rows=[]
    for r,da,wd,z in [(.067,-.018,.188,.11),(.088,.026,.168,.114),
                      (.144,.082,.104,.115),(.199,.113,.083,.126),(.233,.112,.124,.127)]:
        rows.append([spoke(r,da-wd,z-.005),spoke(r,da-wd+.026,z),spoke(r,da+wd-.02,z),
                     spoke(r,da+wd,z-.003),spoke(r,da+wd,z-.019),spoke(r,da-wd,z-.019)])
    surf(rows,'iron',True,True,False,True)
    surf([[spoke(r,d-w,z+.0007),spoke(r,d+w,z+.0007)] for r,d,w,z in
          [(.074,.011,.084,.112),(.088,.033,.081,.114),(.144,.082,.06,.115),
           (.199,.113,.051,.126),(.233,.112,.069,.127)]],'chrome',False,False,True,True)
    beam(spoke(.132,.079,.105),spoke(.229,-.149,.117),.014,.016,'titanium')
    if j%2==0:
        rod((.05715*cos(a),.118,.05715*sin(a)),(.05715*cos(a),.121,.05715*sin(a)),.013,'black',16)
group('Wheel')
# Tray, cold plate, modules, bus bars.
box((0,0,.117),(2.286,1.648,.044),'graphite',.055)
for s in (-1,1):
    box((0,s*.788,.148),(2.238,.065,.07),'satin',.018)
    for j in range(8):
        rod((-1.018+j*.291,s*.788,.173),(-1.018+j*.291,s*.788,.19),.021,'chrome',6)
group('Shield')
box((0,0,.148),(2.234,1.513,.031),'satin',.028)
for j in range(13): box((0,-.671+j*.111,.166),(2.125,.048,.02),'cell',.008)
group('Cooler')
for j in range(4):
    for s in (-1,1):
        x=(j-1.5)*.546;y=s*.39
        box((x,y,.213),(.512,.64,.092),'blue',.017)
        for k in range(7):
            box((x-.206+k*.069,y,.266),(.06,.62,.028),'cell')
        for t in (-1,1):box((x,y+t*.233,.286),(.494,.024,.02),'chrome')
        box((x,s*.087,.287),(.422,.042,.033),'copper')
box((0,0,.243),(2.14,.086,.092),'orange',.021)
box((.807,0,.274),(.374,.239,.083),'iron',.024)
group('Pack')
for s in (-1,1):
    x=1.48*s
    rod((x,-.84,.365),(x,.84,.365),.035,'iron',12)
    lathe((x,0,.343),(0,1,0),[(-.313,.151),(-.262,.186),(.158,.186),(.236,.14),(.315,.116)],'satin',16)
    for t in (-1,1):
        rod((x,t*.69,.365),(x,t*.787,.365),.121,'graphite',16)
        beam((x-.204,t*.29,.175),(x,t*.704,.333),.051,.055,'iron')
        beam((x+.204,t*.29,.175),(x,t*.704,.333),.051,.055,'iron')
    for j in range(6):
        lathe((x,-.241+j*.067,.343),(0,1,0),[(-.012,.201),(.012,.201)],'chrome',16,True,False)
    box((x,0,.539),(.335,.45,.12),'iron',.028)
    box((x,0,.605),(.293,.386,.025),'blue',.012)
    cable([(1.049*s,.094,.23),(1.204*s,.094,.309),(1.224*s,.094,.52),(x,.1,.54)],.027,'orange')
    group('Drive'+('F' if s==1 else 'R'))
export_parts('vehicle')
