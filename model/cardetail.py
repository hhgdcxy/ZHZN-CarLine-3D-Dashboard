# Refer to profiles.py for continuous shoulder, roof-rail and wheel-arch curves.
def ripple(xs,side,shift,dz):
    return [(x,side*(width(x)+shift),belt(x)+dz) for x in xs]
def glass_edge(x):
    return top(x)-.06
def skin_level(x,k):
    return top(x)-(top(x)-belt(x)-.025)*abs(k)**2.7
def shoulder(x):
    return belt(x)-.039
def dooredge(x,side):
    return [(x,side*(width(x)+.004+dy),.188+(belt(x)-.188)*k) for k,dy in ((.024,-.038),(.062,-.025),(.21,-.018),(.56,0),(.83,.007),(.91,.005),(1,-.026))]
for side in (-1,1):
    # EPDM windscreen and quarter-window seals, hatch and bonnet shut lines
    pipe([(x,side*(roofW(x)+.009),glass_edge(x)-.011) for x in series(-1.976,1.345,36)],.016,'rubber')
    pipe([(x,side*(roofW(x)+.021),top(x)-.036) for x in series(-1.925,1.312,32)],.008,'nickel')
    for sign in (-1,1):
        xs=series(1.291 if sign>0 else 1.96,2.453,20)
        pipe([(x*sign,(width(x*sign)-.071)*side*.928,skin_level(sign*x,.928)+.002) for x in xs],.004,'gasket')
        a=sign*1.48
        arc=[(a-.396*cos(i*pi/34),side*(width(a-.396*cos(i*pi/34))-.046),.362+.396*sin(i*pi/34)) for i in range(35)]
        pipe(arc,.009,'carbon')
        # Formed wheel liner and a turned-in painted lip.
        surf([[(x,y,z+.005),(x,.939*side,z-.003),(x,.91*side,z-.011)] for x,y,z in arc],'gasket',False,False,True,side<0)
        for x in (a-.398,a+.398):
            pipe([(x,side*(width(x)-.046),.359),(x,side*(width(x)-.044),.241),(x,side*(width(x)-.058),.182)],.009,'gasket')
        for i in range(1,7):
            phi=i*pi/7
            bolt((a-.388*cos(phi),side*.943,.361+.388*sin(phi)),(0,side,0),.006)
        pipe(dooredge(sign*1.069,side),.006,'shadow')
        box((sign*1.044,side*.891,.64),(.037,.074,.589),'gasket',.016)
        for z in (.423,.753):
            box((sign*1.036,side*.904,z),(.079,.03,.075),'titanium',.009,1)
            rod((sign*1.016,side*.919,z-.043),(sign*1.016,side*.932,z+.043),.012,'nickel',10)
            for d in (-1,1):bolt((sign*1.055,side*.932,z+.024*d),(0,side,0),.005)
    box((-.12,side*.888,.873),(.078,.024,.128),'gasket',.009)
    box((-.12,side*.904,.728),(.031,.014,.045),'satin',.005)
    # Belt guide, webbing and tongue on the inboard B pillar.
    beam((-.139,side*.67,1.401),(-.115,side*.816,.955),.042,.005,'gasket')
    box((-.134,side*.677,1.393),(.062,.026,.037),'carbon',.009,1)
    box((-.118,side*.811,.642),(.043,.01,.651),'carbon')
    box((-.113,side*.8,.822),(.067,.022,.041),'titanium',.009,1)
    box((0,side*.949,.185),(2.138,.019,.04),'carbon',.012)
    box((-.014,side*.961,.194),(2.066,.008,.008),'aluminium')
    for x in (-.569,.479):
        box((x,side*.883,.312),(.772,.042,.011),'nickel',.005)
        for j in range(4):
            box((x-.12+.074*j,side*.882,.318),(.034,.027,.002),'iron')
    # Roof flange visible with the doors removed.
    pipe([(x,side*(roofW(x)-.011),top(x)-.082) for x in series(-.963,1.29,21)],.012,'rubber')
    # Individually lensed corner pixels follow both the belt line and its return.
    for sign in (-1,1):
        for j in range(10):
            u=2.047+j*.041
            pts=[]
            for x in (u-.016,u+.016):
                xx,yy,zz=mark(sign,side,sign*x)
                pts.append((xx,yy+side*.017,zz-.013))
            beam(*pts,.008,.013,'lens' if sign>0 else 'ruby')
    # Recessed side camera under the body shoulder.
    box((1.19,side*(width(1.19)+.005),.816),(.116,.014,.028),'carbon',.01,1)
    rod((1.165,side*(width(1.19)+.011),.816),(1.165,side*(width(1.19)+.018),.816),.011,'lens',14)
    beam((-.135,side*.847,1.014),(-.151,side*.686,1.472),.038,.061,'graphite')
    for sign in (-1,1):
        # Lower aero blade sweeps from bumper into the sill.
        ys=series(2.456,1.898,16)
        surf([[(sign*x,side*(width(sign*x)-.055),.197),
               (sign*x,side*(width(sign*x)-.028),.167),
               (sign*x,side*(width(sign*x)-.039),.15),
               (sign*x,side*(width(sign*x)-.197),.142)] for x in ys],
             'carbon',False,False,True,side*sign>0)
        for y in (.307,.478):
            p=Vector(fascia(sign,side*y,.485 if sign>0 else .445,.003))
            d=Vector((sign,side*y**3,0)).normalized()
            rod(p,p+d*.004,.014,'gasket',16)
            rod(p+d*.004,p+d*.005,.011,'paint',16)
    # Curved air curtains in the front fascia, recessed three-projector pods.
    v=side
    path=[(.525,.258),(.575,.238),(.619,.256),(.643,.394),(.648,.515),
          (.627,.546),(.472,.55),(.454,.51),(.491,.412)]
    outlines=[]
    for depth,f in ((.002,1),(.009,.979),(.01,.874),(.006,.839)):
        outlines.append([fascia(1,v*(.557+(y-.557)*f),.4+(z-.4)*f,depth) for y,z in path])
    surf(outlines,'titanium',True,False,True,v<0)
    surf([outlines[-1],[fascia(1,v*.557+(p[1]-v*.557)*.9,.406+(p[2]-.406)*.931,.004) for p in outlines[-1]]],
         'black',True,True,False,v<0)
    for dz in (0,.038,.076):
        pts=[fascia(1,v*y,.289+dz+.021*(y-.534)/.073,.012) for y in (.536,.572,.606)]
        pipe(pts,.006,'titanium',6)
    for j in range(3):
        y=side*(.493+.052*j)
        p=Vector(fascia(1,y,.493+.006*j,.01))
        d=Vector((1,.11*side,0))
        lathe(p,d,[(-.002,.026),(.005,.025),(.006,.021),(.001,.019)],
              'nickel',20,True,False)
        lathe(p,d,[(0,.019),(.004,.018),(.007,.015),(.009,.009),(.01,.003)],'lens',20)
        rod(p+d*.01,p+d*.011,.006,'ice',12)
    # Thin lens filaments and the rear light blade, each segment optically separate.
    for j in range(16):
        y=.167+j*.031
        band(-1,series(v*(y-.011),v*(y+.011),2),lambda t:(lamp_level(-1,t)-.016,.005+.014*(t/.64)**2),'ruby',.0077)
        if j>6:
            band(1,series(v*(y-.012),v*(y+.012),2),lambda t:(lamp_level(1,t)-.014,.0065),'lens',.008)
    band(-1,series(v*.426,v*.606,13),lambda y:(.316+.028*(y/.61)**4,.011),'ruby',.013)
    for x in (.199,.339,.479):
        # Rear diffuser strakes taper below the lower bumper.
        prism([(-2.516,.173),(-2.502,.119),(-2.388,.134),(-2.298,.164)],.015,v*x,'carbon')
# Bonnet return / trunk seams, plate hardware and unbranded model code.
for sign in (-1,1):
    pipe([fascia(sign,y,belt(sign*2.46)-.002,.002) for y in series(-.624,.624,42)],.0035,'gasket')
    z=.412 if sign>0 else .502
    for y in (-.201,.201):
        bolt((sign*2.554,y,z+.033),(sign,0,0),.005)
    lettering('EV   04',lambda u,v,t:(sign*(2.554+t),sign*u,z+v),.24,.059,'aluminium',.0015)
# Lower active grille and chamfered leading edge.
for j in range(-15,16):
    y=j*.033
    h=.058*(1-.416*(y/.51)**6)
    a=.307-.012*(y/.53)**2
    beam(fascia(1,y,a-h,.009),fascia(1,y+.006,a+h,.009),.005,.007,'iron')
for z in (.259,.287,.315,.343,.38):
    w=.412 if z<.27 or z>.34 else .512
    pipe([fascia(1,y,z-.011*(y/.532)**2,.008) for y in series(-w,w,28)],.0034,'iron',5)
pipe([fascia(1,y,.229-.006*(y/.538)**2,.009) for y in series(-.532,.532,36)],.005,'nickel',6)
# Polished marque and camera in the nose. Stamped tailgate, spoiler and stop lamp.
for s in (-1,1):
    beam(fascia(1,.033*s,.565,.005),fascia(1,0,.519,.005),.007,.009,'aluminium')
rod(fascia(1,0,.566,.003),fascia(1,0,.566,.008),.011,'gasket',16)
rod(fascia(1,0,.566,.008),fascia(1,0,.566,.01),.006,'lens',14)
lettering('E  V     0  4',lambda u,v,t:fascia(-1,-u,.692+v,.003+t),.456,.045,'nickel',.002)
surf([[(-2.288+.043*k*k,k*.702,.981-.034*k*k),
       (-2.414+.052*k*k,k*.711,.979-.022*k*k),
       (-2.516+.069*k*k,k*.692,.986-.027*k*k),
       (-2.508+.065*k*k,k*.691,.969-.027*k*k),
       (-2.34+.035*k*k,k*.672,.924-.019*k*k)] for k in series(-1,1,28)],'paint',True,True,True)
pipe([(-2.509+.066*k*k,k*.689,.969-.026*k*k) for k in series(-.517,.517,18)],.005,'ruby')
# Charge-port recess with a segment in the body colour.
for side in (-1,):
    p=rect(.107,.081,.023,4)
    pts=[(-1.986+dx,side*(width(-1.986+dx)+.001),.699+dz) for dx,dz in p]
    pipe(pts+[pts[0]],.003,'gasket')
    box((-1.986,side*(width(-1.986)+.003),.699),(.064,.005,.008),'titanium',.003,1)
# Rain channel, stamped floor, transverse seat beams.
for x in (-.896,-.544,-.111,.32,.78):
    box((x,0,.319),(.067,1.53,.033),'iron',.012)
    for y in (-.672,-.204,.204,.672):bolt((x,y,.338),(0,0,1),.012)
for s in (-1,1):
    box((.02,s*.731,.327),(2.037,.055,.051),'graphite',.009)
    for j in range(12):
        box((-.974+j*.17,s*.731,.354),(.079,.043,.004),'iron')
group('D_Shell')

for side in (-1,1):
    for j,(a,b) in enumerate([(-1.067,-.133),(-.119,1.064)]):
        mid=(a+b)*.5
        xs=series(a,b,24)
        pipe(ripple(xs,side,-.04,.013),.017,'gasket')
        pipe(ripple(xs,side,-.033,.022),.008,'aluminium')
        pipe([(x,side*roofW(x),top(x)-.069) for x in xs],.011,'carbon')
        for x in (a,b):
            pipe(dooredge(x,side),.0047,'rubber')
            pipe([(x,side*(width(x)-.064),belt(x)+.016),(x,side*roofW(x),top(x)-.068)],.019 if abs(x)<.23 else .011,'rubber')
            surf([dooredge(x,side),[(xx,side*.837,zz) for xx,yy,zz in dooredge(x,side)]],'carbon',False,False,False)
        # A pulled shoulder crease and black acoustic strip.
        surf([[(x,side*(width(x)+.0082),belt(x)-.14),(x,side*(width(x)+.0099),belt(x)-.152),(x,side*(width(x)+.0071),belt(x)-.191)] for x in xs],'paint',False,False,True,side<0)
        pipe([(x,side*(width(x)-.019),.297) for x in xs],.004,'titanium')
        # Flush handle, thumb recess and proximity sensor.
        x=a+.193
        box((x,side*(width(x)+.01),.8),(.187,.016,.038),'gasket',.016,1)
        box((x,side*(width(x)+.019),.804),(.162,.012,.025),'paint',.011,1)
        box((x-.059,side*(width(x)+.026),.804),(.009,.003,.014),'aluminium')
        # Inner door panel, speaker grille, armrest, lock and window switches.
        box((mid,side*.814,.744),(b-a-.044,.042,.326),'leather',.054,1)
        box((mid,side*.786,.627),(b-a-.132,.106,.064),'carbon',.022)
        box((mid+.116,side*.789,.426),((b-a)*.556,.068,.113),'gasket',.029,1)
        pipe([(a+.061,side*.791,.837),(mid+.038,side*.791,.837),(b-.058,side*.791,.804)],.008,'nickel')
        box((mid+.109,side*.779,.746),(.167,.035,.047),'gasket',.018,1)
        box((mid+.108,side*.759,.753),(.132,.021,.02),'satin',.008,1)
        for h in range(2):box((mid+.064*h,side*.767,.665),(.048,.039,.011),'satin',.005)
        rod((a+.171,side*.819,.451),(a+.171,side*.771,.451),.089,'carbon',24)
        rod((a+.171,side*.771,.451),(a+.171,side*.765,.451),.078,'iron',24)
        for n in range(-3,4):
            k=.071*sqrt(1-(n/4)**2)
            box((a+.171,side*.763,.451+n*.017),(2*k,.005,.006),'gasket')
        if j==1:
            pipe(bez((.86,side*.941,1.018),(.871,side*1.035,1.008),(.872,side*1.122,1.023),(.803,side*1.136,1.036)),.006,'led')
            ball((.755,side*1.052,1.03),(.03,.088,.036),'lens',18,9)
        group('D_Door'+('L' if side>0 else 'R')+str(j))
# Laminated roof panel perimeter, glass joints, wipers, front camera block.
for x in (-1.914,-.943,.392,1.264):
    pipe([(x,k*roofW(x),top(x)-.056*abs(k)**2.7+.002) for k in series(-1,1,28)],.009,'rubber')
for s in (-1,1):
    pipe([(x,s*roofW(x),top(x)-.057) for x in series(-1.95,1.303,28)],.009,'gasket')
    k=s*.46
    pipe([(1.241,.021+k,top(1.241)-.021),(1.198,.172+k*.72,top(1.198)-.014),(1.19,.221+k*.72,top(1.19)-.012)],.009,'gasket')
    pipe([(1.19,.011+k*.738+.251*n,top(1.19)-.056*abs((.011+k*.738+.251*n)/.78)**2.7+.008) for n in series(-1,1,10)],.011,'rubber')
box((.481,0,1.37),(.211,.182,.073),'carbon',.024,0,Matrix.Rotation(.443,3,'Y'))
for s in (-1,1):
    rod((.555,s*.046,1.354),(.592,s*.046,1.354),.022,'lens')
group('D_Glass')
export_parts('car_detail')
