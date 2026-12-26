# 20-inch two-tone wheels. Outer side faces +Y. Spokes do not cross the seats of the five bolts.
for rr in (.272,.278,.319,.327):
    lathe((0,0,0),(0,1,0),[(.118,rr-.002),(.122,rr),(.118,rr+.002)],'rubber',64,True,False)
# Five rows of staggered, chamfered tread blocks and interlocked circumferential grooves.
def tread_r(y):
    a=abs(y)
    return .369-max(0,a-.075)*.481
for k in range(5):
    yc=(k-2)*.041
    for j in range(54):
        t=(j+(k%2)*.439)*2*pi/54
        rows=[]
        for r,pad in [(-.006,0),(.0012,0),(.0024,.0013)]:
            pts=[]
            for da,dy in [(-.048,-.0182),(-.048,.0182),(.048,.0182),(.048,-.0182)]:
                y=yc+dy*(1-pad*27)
                a=t+da*(1-pad*37)+dy*(1 if yc<0 else -1)*1.191
                rr=tread_r(y)+r
                pts.append((rr*cos(a),y,rr*sin(a)))
            rows.append(pts)
        surf(rows,'tread' if k%2 else 'gasket',True,True,False,True)
for j in range(42):
    a=j*2*pi/42
    g=.295
    box((g*cos(a),.1203,g*sin(a)),(.012,.0013,.017),'tread',0,2,Matrix.Rotation(-a,3,'Y'))
lathe((0,0,0),(0,1,0),[(.099,.244),(.126,.243),(.13,.239),(.132,.232),(.123,.227)],'aluminium',64,True,False)
lathe((0,0,0),(0,1,0),[(.118,.263),(.12,.263),(.129,.253),(.125,.246)],'titanium',64,True,False)
lathe((0,0,0),(0,1,0),[(.077,.074),(.097,.079),(.12,.073),(.121,.066)],'titanium',36,True,False)
for j in range(10):
    a=j*2*pi/10
    def rimpoint(r,angle,z):
        return (r*cos(angle+a),z,r*sin(angle+a))
    # Helical milled spokes with a deep graphite pocket and machined silver skin.
    rows=[]
    for r,da,wd,z in [(.069,0,.194,.108),(.088,.032,.168,.117),(.153,.073,.1,.115),(.216,.108,.089,.126),(.234,.113,.137,.127)]:
        rows.append([rimpoint(r,da-wd,z),rimpoint(r,da-wd+.025,z+.006),rimpoint(r,da+wd,z+.006),rimpoint(r,da+wd,z-.023),rimpoint(r,da-wd,z-.023)])
    surf(rows,'titanium',True,True,False)
    surf([[rimpoint(r,d-.032,z+.0063),rimpoint(r,d+.038,z+.0063)] for r,d,z in [(.071,0,.108),(.089,.032,.117),(.153,.073,.115),(.216,.108,.126),(.237,.113,.127)]],'aluminium',False,False,False)
    beam(rimpoint(.137,.083,.11),rimpoint(.232,-.152,.114),.011,.013,'nickel')
for j in range(5):
    a=2*pi*j/5
    x=.05715*cos(a);z=.05715*sin(a)
    lathe((x,0,z),(0,1,0),[(.119,.015),(.124,.014),(.124,.0126),(.12,.0126)],'shadow',16,False,False)
rod((0,.127,0),(0,.13,0),.031,'graphite',32)
for a in (-1,1):
    beam((a*.016,.131,-.012),(0,.131,.014),.004,.005,'aluminium')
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
box((.165,.049,.011),(.065,.076,.175),'red',.024,1)
box((.179,.08,.011),(.047,.027,.126),'robot',.013,1)
for s in (-1,1):
    rod((.169,.081,s*.053),(.169,.102,s*.053),.013,'red',14)
    rod((.169,.102,s*.053),(.169,.105,s*.053),.006,'nickel',8)
rod((0,-.099,0),(0,-.046,0),.097,'titanium',26)
lathe((0,0,0),(0,1,0),[(-.049,.095),(-.018,.139),(.012,.139),(.042,.095)],'rotor',32,True,False)
pipe(bez((.159,.023,.075),(.184,-.029,.174),(.063,-.185,.215),(.081,-.205,.252)),.006,'gasket')
for z in (-.056,.056):bolt((.156,.091,z),(0,1,0),.009)
group('Brake')
# Redundant traces and tachometer stripe make direction of spindle motion visible in a close-up.
for k in range(5):
    a=2*pi*k/5
    p=.137*cos(a);q=.137*sin(a)
    rod((.262,p*.914,q*.914),(.329,p,q),.039,'iron',16)
    bolt((.407,.102*cos(a),.102*sin(a)),(1,0,0),.009)
    m=.079*cos(a);v=.079*sin(a)
    rod((.129,m,v),(.233,m,v),.034,'nickel',16)
    rod((.17,m,v),(.193,m,v),.035,'titanium',16)
    pipe(bez((.202,.095*cos(a),.095*sin(a)),(.227,.195*cos(a),.195*sin(a)),(.234,.197*cos(a),.197*sin(a)),(.312,.178*cos(a),.178*sin(a))),.008,'cobalt' if k%2 else 'gasket')
for x in (.087,.13,.313,.346):
    r=.099 if x<.2 else .184
    collar((x,0,0),(1,0,0),.013,r,r*.91,'nickel',32)
for j in range(4):
    a=j*pi/2
    r=.184
    box((.351,r*cos(a),r*sin(a)),(.047,.011,.062),'dark',.003,1,Matrix.Rotation(a,3,'X'))
    box((.351,(r+.006)*cos(a),(r+.006)*sin(a)),(.02,.006,.04),'green',0,1,Matrix.Rotation(a,3,'X'))
group('D_RobotSocket')
export_parts('wheel_detail')
