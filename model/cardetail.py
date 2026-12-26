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
        xs=series(1.073 if sign>0 else 1.941,2.448,18)
        # Close the panel seam between the quarter panel and the bonnet.
        us=[x*sign for x in xs if sign<0 or x>=1.28]
        surf([[(x,side*(width(x)-.085),belt(x)+.024),(x,side*(width(x)-.057),belt(x)+.012)] for x in us],'paint',False,False,True,side*sign<0)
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
            box((sign*1.036,side*.915,z),(.079,.03,.075),'titanium',.009,1)
            rod((sign*1.016,side*.932,z-.043),(sign*1.016,side*.932,z+.043),.012,'nickel',10)
            for d in (-1,1):bolt((sign*1.055,side*.932,z+.024*d),(0,side,0),.005)
    box((-.12,side*.888,.873),(.078,.024,.128),'gasket',.009)
    box((-.12,side*.904,.728),(.031,.014,.045),'satin',.005)
    box((0,side*.949,.185),(2.138,.019,.04),'carbon',.012)
    box((-.014,side*.961,.194),(2.066,.008,.008),'aluminium')
    for x in (-.569,.479):
        box((x,side*.883,.312),(.772,.042,.011),'nickel',.005)
        for j in range(4):
            box((x-.12+.074*j,side*.882,.318),(.034,.027,.002),'iron')
    # Wiper recess and hidden hinge.
    pipe([(x,side*(roofW(x)-.011),top(x)-.082) for x in series(-.963,1.29,21)],.012,'rubber')
    pipe(ripple(series(1.94,2.436,15),side,-.001,-.072),.013,'graphite')
    # Individually lensed matrix headlight segments running round the corner.
    for j in range(10):
        x=1.976+.044*j
        u=.019
        beam((x-u,side*(width(x-u)+.007),belt(x-u)-.067),(x+u,side*(width(x+u)+.007),belt(x+u)-.067),.008,.015,'lens' if j<4 else 'led')
    for j in range(9):
        x=-2.425+j*.044
        beam((x-.016,side*(width(x-.016)+.003),belt(x-.016)-.097),(x+.016,side*(width(x+.016)+.003),belt(x+.016)-.097),.009,.025,'ruby')
    # Recessed side camera under the body shoulder.
    box((1.19,side*(width(1.19)+.005),.816),(.116,.014,.028),'carbon',.01,1)
    rod((1.165,side*(width(1.19)+.011),.816),(1.165,side*(width(1.19)+.018),.816),.011,'lens',14)
    # Front bumper outboard blades, recessed optical modules and rear reflectors.
    box((2.411,side*.666,.424),(.031,.171,.208),'carbon',.036,0)
    for k in range(3):
        box((2.427,side*.656,.371+.047*k),(.016,.134,.022),'titanium',.008,0)
    rod((2.422,side*.651,.492),(2.443,side*.651,.492),.031,'gasket',14)
    rod((2.444,side*.651,.492),(2.448,side*.651,.492),.019,'lens',14)
    box((-2.412,side*.624,.294),(.023,.167,.036),'ruby',.014,0)
    pipe([(2.06,side*.842,.18),(2.282,side*.786,.179),(2.434,side*.724,.173),(2.466,side*.527,.167)],.018,'carbon')
    pipe([(-2.06,side*.832,.18),(-2.278,side*.794,.169),(-2.439,side*.694,.165)],.021,'carbon')
    for x in (2.453,-2.454):
        for y in (.342,.522):
            xx=x+(.009-.061*(y/.684)**2)*(1 if x>0 else -1)
            rod((xx,side*y,.527),(xx+(.006 if x>0 else -.006),side*y,.527),.014,'gasket',14)
    # Trailing door jamb and latch.
    beam((-.135,side*.847,1.014),(-.151,side*.686,1.472),.038,.061,'graphite')
for sign in (-1,1):
    x=sign*2.454
    ks=series(-1,1,28)
    surf([[(2.451*sign,(width(x)-.071)*k,skin_level(x,k)-.003),((2.445-.057*k*k)*sign,.684*k,belt(x)+.022-.008*k*k),((2.435-.061*k*k)*sign,.684*k,belt(x)-.013)] for k in ks],'paint',False,False,True,sign<0)
    pipe([((2.462-.057*k*k)*sign,.674*k,belt(x)-.005-.006*k*k) for k in ks],.005,'gasket')
    for j in range(25):
        y=(j-12)*.041
        box((sign*2.478,y,.347),(.012,.007,.142),'graphite')
    box((sign*2.473,0,.224),(.024,1.087,.012),'titanium')
    for y in (-.216,.216):
        bolt((sign*2.505,y,.448),(sign,0,0),.006)
    # Body-coloured shoulders of the bumper.
    for side in (-1,1):
        xx=series(2.318,2.46,9)
        surf([[(u*sign,side*(width(u*sign)-.039),.197),(sign*(2.427-.031*(2.46-u)/.14),side*(.67+.065*(2.46-u)/.14),.213),(sign*(2.447-.031*(2.46-u)/.14),side*.594,.219)] for u in xx],'carbon',False,False,True,side*sign<0)
    for k in (-.497,-.24,.24,.497):
        box((sign*2.379,k,.151),(.172,.013,.06),'carbon',.006)
# Charge-port recess with a segment in the body colour.
for side in (-1,):
    p=rect(.107,.081,.023,4)
    pts=[(-1.986+dx,side*(width(-1.986+dx)+.001),.699+dz) for dx,dz in p]
    pipe(pts+[pts[0]],.0047,'gasket')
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
