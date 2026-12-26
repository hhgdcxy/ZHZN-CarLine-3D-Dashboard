# The crown rolls continuously into both shoulders. Slant the channels and
# vary their pitch in pairs so the tread reads as rubber, not exposed blocks.
def tyre_section(y):
    return .3662-.0036*(abs(y)/.088)**2-.013*max(0,(abs(y)-.082)/.026)**2
def skin_point(y,a,delta=0):
    r=tyre_section(y)+delta
    return (r*cos(a),y,r*sin(a))
for side in (-1,1):
    for k,band_ys in enumerate(((.002,.021,.041),(.045,.058,.071),(.074,.087,.099,.108))):
        n=52 if k<2 else 62
        pitch=2*pi/n
        for j in range(n):
            a=(j+k*.27+side*.097)*pitch
            rows=[]
            for y in band_ys:
                # Crown and flank profiles roll through the corner, no floating caps.
                t=a-1.84*y+7.8*y*y+(0 if k!=2 else .939*(y-.074))
                rows.append([skin_point(side*y,t+da,d) for da,d in
                             ((.002,-.006),(.006,-.0009),(.01,0),
                              (pitch-.008,0),(pitch-.004,-.0008),(pitch,-.006))])
            surf(rows,'tread',False,False,True,side<0)
# Raised rim protector, fine mould parting lines and sidewall lettering.
for rr in (.27,.276,.315,.323):
    y=.121 if rr<=.315 else .12
    lathe((0,0,0),(0,1,0),[(y-.002,rr-.002),(y+.001,rr),(y-.002,rr+.002)],'tread',72,True,False)
for angle,label,w,h in [(pi*.5,'245/45 R20   103W XL',.478,.027),
                        (pi*1.5,'E V   T O U R I N G',.397,.029),
                        (.0,'RADIAL',.119,.017),(pi,'TUBELESS',.145,.017)]:
    def letter_point(u,v,t):
        a=angle+u/.296
        return ((.296+v)*cos(a),.1217+t,(.296+v)*sin(a))
    lettering(label,letter_point,w,h,'tread',.00095)
for j in range(4):
    a=pi*.25+j*pi*.5
    a+=(-.232 if j in (0,2) else .232)
    for k in range(4):
        t=a+k*.031
        beam((.285*cos(t),.1214,.285*sin(t)),(.306*cos(t+.027),.1214,.306*sin(t+.027)),.002,.003,'tread')
# Two-tone diamond-cut lip, back of the barrel and countersunk fastener seats.
lathe((0,0,0),(0,1,0),[(.101,.243),(.124,.241),(.128,.238),(.129,.233),(.123,.227)],'aluminium',72,True,False)
lathe((0,0,0),(0,1,0),[(.113,.261),(.12,.26),(.124,.254),(.121,.251)],'titanium',72,True,False)
lathe((0,0,0),(0,1,0),[(.081,.074),(.097,.076),(.116,.073),(.1188,.066)],'titanium',48,True,False)
for j in range(10):
    a=j*2*pi/10
    def relief(r,da,y):
        return (r*cos(a+da),y,r*sin(a+da))
    beam(relief(.147,.04,.108),relief(.228,-.155,.126),.006,.007,'aluminium')
    if j%2==0:
        x=.05715*cos(a);z=.05715*sin(a)
        lathe((x,0,z),(0,1,0),[(.117,.016),(.121,.015),(.1216,.0126),(.119,.0126)],'shadow',18,False,False)
# Valve cap sits between adjacent pairs of spokes. Taper inwards from the rim.
a=-.323
d=Vector((-cos(a),.15,-sin(a)))
c=Vector((.228*cos(a),.111,.228*sin(a)))
lathe(c,d,[(-.004,.009),(.008,.008),(.01,.005),(.024,.005)],'gasket',12)
lathe(c,d,[(.018,.0057),(.027,.0057),(.029,.0046)],'nickel',12)
rod((0,.127,0),(0,.13,0),.031,'graphite',36)
for a in (-1,1):
    beam((a*.016,.131,.012),(0,.131,-.014),.004,.005,'aluminium')
group('D_Wheel')
# Machined disc belongs to the axle even while the tyre is still on the fork.
lathe((0,0,0),(0,1,0),[(.022,.167),(.023,.193),(.026,.195),(.055,.195),(.059,.193),(.059,.087),(.044,.083),(.027,.083),(.022,.167)],'rotor',56,False,False)
for rr in (.113,.119,.147,.174,.19):
    lathe((0,0,0),(0,1,0),[(.059,rr-.0008),(.0598,rr),(.059,rr+.0008)],'satin',56,True,False)
lathe((0,0,0),(0,1,0),[(.026,.09),(.046,.097),(.062,.086),(.067,.086),(.068,.048),(.071,.046),(.077,.041)],'titanium',40)
lathe((0,0,0),(0,1,0),[(.077,.034),(.082,.035),(.088,.029)],'satin',22)
rod((0,.085,0),(0,.089,0),.023,'iron',12)
bolt((0,.089,0),(0,1,0),.017)
for j in range(5):
    a=j*2*pi/5
    p=.05715*cos(a);q=.05715*sin(a)
    rod((p,.064,q),(p,.069,q),.0127,'nickel',12)
    rod((p,.068,q),(p,.070,q),.0085,'black',12)
for j in range(36):
    a=j*2*pi/36
    for r in (.151,.18):
        x=r*cos(a+r*7);z=r*sin(a+r*7)
        rod((x,.06,z),(x,.0608,z),.0041,'carbon',7)
lathe((0,0,0),(0,1,0),[(.058,.099),(.062,.101),(.062,.107)],'titanium',48,True,False)
group('Disc')
# Stationary red caliper, locating dowels and bearing housing.
box((.165,.045,.011),(.065,.07,.175),'red',.024,1)
box((.179,.075,.011),(.047,.018,.126),'robot',.013,1)
for s in (-1,1):
    rod((.169,.076,s*.053),(.169,.085,s*.053),.013,'red',14)
    rod((.169,.085,s*.053),(.169,.087,s*.053),.006,'nickel',8)
rod((0,-.099,0),(0,-.046,0),.097,'titanium',26)
lathe((0,0,0),(0,1,0),[(-.049,.095),(-.018,.139),(.012,.139),(.042,.095)],'rotor',32,True,False)
pipe(bez((.159,.023,.075),(.184,-.029,.174),(.063,-.185,.215),(.081,-.205,.252)),.006,'gasket')
for z in (-.056,.056):bolt((.156,.079,z),(0,1,0),.009)
# Axles on the right are turned 180 degrees about Z. Mirror the casting (not
# its instance) for the opposite side so both calipers trail the same axle.
left_vertices=[(-x,y,z) for x,y,z in verts]
left_faces=[tuple(reversed(row)) for row in faces]
left_mats=slots[:]
left_smooth=smoothFlags[:]
group('Brake')
verts.extend(left_vertices)
faces.extend(left_faces)
slots.extend(left_mats)
smoothFlags.extend(left_smooth)
group('BrakeL')
# Five motor cartridges, front gearbox, quick connectors and cable strain relief.
# The gearbox terminates at 428 mm. All rotating parts sit on their own spindles.
axis=(1,0,0)
for k in range(5):
    a=2*pi*k/5
    radial=Vector((0,cos(a),sin(a)))
    def point(x,r):
        return Vector((x,0,0))+r*radial
    p=point(.13,.079)
    lathe(p,axis,[(-.006,.03),(-.002,.033),(.004,.034),(.096,.034),(.1,.03)],'nickel',24)
    for u,r,w,m in ((.14,.0346,.004,'titanium'),(.18,.035,.019,'titanium'),(.221,.035,.005,'carbon')):
        lathe(point(u,.079),axis,[(-w*.5,r-.0015),(-w*.4,r),(w*.4,r),(w*.5,r-.0015)],m,24,True,False)
    for j in (-1,1):
        beam(point(.148,.11)+Vector((0,-sin(a),cos(a)))*(.009*j),
             point(.167,.11)+Vector((0,-sin(a),cos(a)))*(.009*j),.003,.004,'iron')
    # Radial glands meet the sleeve and the cable at both ends.
    for x,base in ((.201,.111),(.304,.178)):
        q=point(x,base)
        rod(q-radial*.004,q+radial*.006,.016,'titanium',14)
        rod(q+radial*.006,q+radial*.012,.015,'nickel',6)
        lathe(q,radial,[(.012,.012),(.015,.012),(.017,.011),(.021,.0098),(.023,.0088)],'rubber',16)
        rod(q+radial*.014,q+radial*.016,.0124,'anodised',16)
    hose=bez(point(.201,.131),point(.202,.184),point(.303,.232),point(.304,.198))
    pipe(hose,.008,'cobalt' if k%2 else 'rubber',12)
    for j in (2,3,14,15):
        v=hose[j];d=(hose[j+1]-v).normalized()
        rod(v,v+d*.003,.009,'gasket',12)
    # Radial cast ribs behind the gearbox, stop bosses on the face.
    rod(point(.261,.122),point(.324,.136),.038,'iron',20)
    bolt(point(.404,.102),axis,.009)
    lathe(point(.414,.05715),axis,[(-.008,.029),(.003,.03),(.006,.029),(.007,.027)],'nickel',28,True,False)
    lathe(point(.426,.05715),axis,[(-.003,.026),(.002,.026),(.002,.019)],'titanium',24,True,False)
for x,r,w,m in ((.088,.098,.011,'nickel'),(.126,.099,.012,'nickel'),(.226,.132,.007,'iron'),
                (.265,.148,.008,'titanium'),(.316,.183,.009,'nickel'),(.351,.184,.006,'nickel'),
                (.385,.184,.008,'titanium'),(.4,.174,.008,'nickel')):
    turned((x,0,0),axis,w,r,r-.016,m,48 if r<.15 else 64)
for j in range(12):
    a=j*pi/6
    d=Vector((0,cos(a),sin(a)))
    p=Vector((.404,0,0))+d*.143
    rod(p,p+Vector((.003,0,0)),.013,'titanium',12)
    rod(p+Vector((.009,0,0)),p+Vector((.0097,0,0)),.0045,'carbon',6)
# Cast indicator bezel, gasket, three light segments and fasteners.
for j in range(4):
    a=j*pi/2
    rot=Matrix.Rotation(a,3,'X')
    def radial_point(x,r,h=0):
        return rot@Vector((x,r,h))
    box(radial_point(.352,.183),(.044,.013,.073),'titanium',.008,1,rot,4)
    box(radial_point(.352,.19),(.037,.006,.066),'rubber',.006,1,rot,3)
    for offset in (-.016,0,.016):
        box(radial_point(.352,.194,offset),(.018,.004,.013),'green',.003,1,rot)
    for offset in (-.029,.029):
        rod(radial_point(.352,.192,offset),radial_point(.352,.194,offset),.0024,'nickel',6)
    # Status marks indexed around the fixed body, distinct from the rotating yellow strokes.
    for v in range(1,6):
        u=a+.176+v*.073
        beam((.36,.185*cos(u),.185*sin(u)),(.377,.185*cos(u+.053),.185*sin(u+.053)),.003,.004,'graphite')
group('D_RobotSocket')
export_parts('wheel_detail')
