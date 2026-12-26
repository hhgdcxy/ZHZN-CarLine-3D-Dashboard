# Uses the shared body contours from profiles.py
def panels(xs,m,sign,offset=0):
    rows=[]
    for x in xs:
        w=width(x)+offset;z=belt(x);h=arch(x)
        rows.append([(x,sign*(w+dy),h+(z-h)*k) for k,dy in [(0,-.05),(.055,-.032),(.21,-.021),(.56,-.006),(.83,.003),(.91,0),(1,-.031),(1.029,-.077)]])
    surf(rows,m,False,False,True,sign<0)
def hood(xs,glass=False):
    rows=[]
    for x in xs:
        h=top(x);edge=(h-.056 if glass else belt(x)+.025)
        w=roofW(x) if glass else width(x)-.071
        rows.append([(x,w*k,h-(h-edge)*abs(k)**2.7) for k in [-1,-.91,-.75,-.45,0,.45,.75,.91,1]])
    surf(rows,'window' if glass else 'paint',False,False,True,True)
for sign in (-1,1):
    for s in (-1,1):
        xs=series(1.071,1.082,1)+[1.48-.397*cos(i*pi/22) for i in range(23)]+series(1.878,2.46,10)
        panels(sorted(x*s for x in xs),'paint',sign)
        arc=[(s*(1.48-.391*cos(i*pi/22)),sign*.938,.358+.391*sin(i*pi/22)) for i in range(23)]
        surf([[(x,y,z),(x,sign*.635,z)] for x,y,z in arc],'black',False,False,True,s*sign<0)
        cable(arc,.011,'graphite',6)
        box((s*1.079,sign*.889,.573),(.034,.099,.758),'paint',.014)
    box((0,sign*.887,.211),(2.157,.115,.119),'paint',.025)
    box((.01,sign*.887,.16),(2.21,.125,.047),'graphite',.014)
    box((.0,sign*.872,.291),(2.159,.071,.037),'satin',.01)
    box((-.119,sign*.853,.642),(.08,.068,.73),'black',.013)
    beam((-.12,sign*.853,.97),(-.154,sign*.679,1.493),.059,.052,'black')
    for g,h in [(-1.982,-1.07),(1.066,1.375)]:
        surf([[(x,sign*(width(x)-.074),belt(x)+.02),(x,sign*roofW(x),top(x)-.047)] for x in series(g,h,9)],'paint',False,False,True,sign<0)
    pts=[(x,sign*roofW(x),top(x)-.044) for x in series(-1.967,1.358,24)]
    cable(pts,.037,'paint',8)
    for g,h in [(-1.671,-1.27),(.471,1.23)]:
        cable([(x,sign*(roofW(x)+.009),top(x)-.058) for x in series(g,h,8)],.029,'paint',8)
    # narrow LED strips with return into the quarter panels
    cable([(x,sign*(width(x)-.008),belt(x)-.051) for x in series(1.973,2.446,8)],.021,'black',8)
    cable([(x,sign*(width(x)+.002),belt(x)-.048) for x in series(2.043,2.449,8)],.011,'ice',8)
    cable([(x,sign*(width(x)-.004),belt(x)-.089) for x in series(-2.46,-2.025,8)],.018,'ruby',8)
    box((2.338,sign*.66,.4),(.13,.197,.243),'black',.062,0)
    for j in range(4):box((2.404,sign*.66,.327+.044*j),(.015,.156,.008),'iron')
hood(series(-2.46,-1.946,9));hood(series(1.282,2.46,16))
for s in (-1,1):
    x=2.454*s
    h=belt(x)
    rows=[]
    for k in series(-1,1,24):
        rows.append([(x+s*(v-.061*k*k),.684*k,.174+(h-.149)*(q-.012*k*k)) for q,v in [(0,-.045),(.15,.001),(.66,.008),(.91,.009),(1,-.013)]])
    surf(rows,'paint',False,False,True,s<0)
    box((2.326*s,0,.176),(.255,1.531,.075),'graphite',.075)
    box((2.454*s,0,.352),(.041,1.15,.216),'black',.084,0)
    for j in range(4):box((2.479*s,0,.29+.039*j),(.014,1.035,.009),'iron')
    box((2.491*s,0,.415),(.026,.501,.123),'graphite',.019,0)
    for j in range(4):box((2.506*s,(j-1.5)*.052,.414),(.005,.033,.038),'satin')
    cable([(s*(2.47-.054*k*k),.69*k,h-(.088 if s<0 else .057)+.016*k*k) for k in series(-1,1,12)],.023,'black',8)
    cable([(s*(2.478-.054*k*k),.69*k,h-(.088 if s<0 else .057)+.016*k*k) for k in series(-1,1,12)],.012,'ruby' if s<0 else 'ice',8)
    box((1.84*s,0,.536),(.925,1.38,.432),'black',.08)
    box((1.24*s,0,.587),(.325,1.713,.66),'graphite',.04)
box((0,0,.267),(2.41,1.753,.092),'black',.041)
box((2.276,0,.801),(.074,.101,.014),'chrome')
group('Shell')
for s in (-1,1):
    for j,(a,b) in enumerate([(-1.067,-.133),(-.119,1.064)]):
        panels(series(a,b,12),'paint',s,.005)
        xs=series(a,b,12)
        surf([[(x,s*(width(x)-.066),belt(x)+.021),(x,s*roofW(x),top(x)-.069)] for x in xs],'window',False,False,True,s<0)
        cable([(x,s*(width(x)-.042),belt(x)+.012) for x in xs],.014,'chrome',6)
        box(((a+b)/2,s*.857,.612),(b-a-.012,.08,.638),'armrest',.04)
        box((a+.193,s*(width(a+.193)+.002),.801),(.171,.022,.029),'chrome',.014,1)
        if j==1:
            beam((.91,s*.86,.961),(.827,s*1.031,1.027),.044,.055,'black')
            ball((.812,s*1.039,1.036),(.102,.102,.05),'paint')
            ball((.76,s*1.046,1.032),(.042,.091,.042),'window')
        group('Door'+('L' if s>0 else 'R')+str(j))
hood(series(-1.955,1.31,34),True)
for x in (-.941,.395):box((x,0,top(x)-.06),(.051,1.337,.025),'black')
group('Glass')
# High voltage harness and dashboard
for s in (-1,1):
    cable([(-1.11,s*.537,.335),(-.613,s*.418,.33),(.66,s*.418,.332),(.873,s*.471,.64),(.884,s*.74,.703)],.017,'amber')
    cable([(-1.12,s*.594,.335),(-.613,s*.488,.33),(.618,s*.497,.332),(.861,s*.569,.64)],.012,'cobalt')
box((.93,0,.792),(.446,1.665,.258),'graphite',.098)
box((.756,0,.823),(.092,1.613,.051),'armrest',.021)
box((.707,0,.89),(.04,.383,.232),'black',.012,0)
box((.684,0,.89),(.012,.361,.209),'screen',.009,0)
for i in range(5):box((.675,-.132+i*.061,.917),(.009,.032,.04),'cell')
box((.687,.397,.915),(.077,.314,.129),'black',.024,0)
box((.642,.397,.915),(.019,.281,.083),'screen',.018,0)
rod((.846,.402,.733),(.507,.402,.867),.043,'black')
lathe((.506,.407,.878),(1,0,-.265),[(-.016,.158),(0,.171),(.018,.158),(.012,.14),(-.012,.14),(-.016,.158)],'black',24,True,False)
for i in range(3):
    t=i*2*pi/3-.5*pi
    beam((.508,.407,.878),(.509+.033*sin(t),.407+.141*cos(t),.878+.14*sin(t)),.026,.033,'graphite')
box((.51,.407,.885),(.051,.149,.089),'black',.017)
box((.217,0,.512),(.894,.254,.198),'armrest',.066)
box((.207,0,.618),(.636,.191,.033),'black',.039)
group('Cockpit')
for x in (-.796,.031):
    for s in (-1,1):
        y=s*.437
        box((x+.092,y,.462),(.534,.526,.176),'leather',.079,1)
        for v in (-1,1):box((x+.06,y+v*.218,.517),(.493,.09,.128),'leather',.041,1)
        box((x-.157,y,.827),(.161,.515,.67),'leather',.07,1,Matrix.Rotation(-.18,3,'Y'))
        box((x-.066,y,.838),(.094,.372,.55),'leather',.039,1,Matrix.Rotation(-.18,3,'Y'))
        box((x-.236,y,1.205),(.166,.265,.185),'leather',.062,1)
        box((x-.229,y,1.109),(.055,.151,.087),'satin')
        box((x+.022,y-s*.263,.521),(.079,.044,.098),'black')
        box((x+.022,y-s*.263,.57),(.064,.042,.013),'red')
group('Seats')
# 20-inch performance wheel, rim flange, slotted rotor, spoke pairs and lugs. Local axle +Y.
lathe((0,0,0),(0,1,0),[(-.107,.244),(-.119,.275),(-.12,.318),(-.102,.352),(-.077,.365),(.079,.365),(.101,.355),(.119,.324),(.12,.268),(.107,.244)],'tyre',40,True,False)
for y in (-.059,-.02,.02,.059):lathe((0,y,0),(0,1,0),[(-.015,.364),(-.014,.368),(.014,.368),(.015,.364)],'tread',32,True,False)
lathe((0,0,0),(0,1,0),[(-.11,.261),(.109,.261),(.121,.253),(.119,.23),(.092,.221),(-.11,.226),(-.11,.261)],'chrome',36,True,False)
rod((0,.066,0),(0,.122,0),.068,'iron',24)
rod((0,.122,0),(0,.127,0),.037,'chrome',20)
# Calipers are independent of wheel rotation.
for j in range(10):
    a=pi*j/5
    for k in (-1,1):
        beam((.071*cos(a),.102,.071*sin(a)),(.236*cos(a+.092*k),.111,.236*sin(a+.092*k)),.015,.016,'chrome' if k==1 else 'iron')
    if j%2==0:
        rod((.05715*cos(a),.12,.05715*sin(a)),(.05715*cos(a),.1221,.05715*sin(a)),.0129,'black',12)
group('Wheel')
# Tray, cold plate, modules, bus bars.
box((0,0,.117),(2.362,1.648,.044),'graphite',.055)
for s in (-1,1):
    box((0,s*.788,.148),(2.31,.065,.07),'satin',.018)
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
    rod((x,-.84,.357),(x,.84,.357),.035,'iron',12)
    lathe((x,0,.343),(0,1,0),[(-.313,.151),(-.262,.186),(.158,.186),(.236,.14),(.315,.116)],'satin',16)
    for t in (-1,1):
        rod((x,t*.69,.357),(x,t*.787,.357),.121,'graphite',16)
        beam((x-.204,t*.29,.175),(x,t*.704,.333),.051,.055,'iron')
        beam((x+.204,t*.29,.175),(x,t*.704,.333),.051,.055,'iron')
    for j in range(6):
        lathe((x,-.241+j*.067,.343),(0,1,0),[(-.012,.201),(.012,.201)],'chrome',16,True,False)
    box((x,0,.539),(.335,.45,.12),'iron',.028)
    box((x,0,.605),(.293,.386,.025),'blue',.012)
    cable([(1.049*s,.094,.23),(1.204*s,.094,.309),(1.224*s,.094,.52),(x,.1,.54)],.027,'orange')
    group('Drive'+('F' if s==1 else 'R'))
export_parts('vehicle')
