# Station utilities: cable trunking, festoons, outlet boxes and tool balancers.
# Reach the process from the rear beam, keeping the viewing side clear.
for s in (-1,1):
    x=4.563*s
    beam((x,2.94,3.995),(x,.0+2.363,4.531),.087,.089,'iron')
    beam((x,-2.94,3.995),(x,-2.363,4.531),.087,.089,'iron')
    box((x+(-.049*s),0,4.757),(.16,5.613,.102),'satin')
    for j in range(3):
        rod((x+(.031*j-.047),-2.798,4.817),(x+(.031*j-.047),2.798,4.817),.019,['blue','rubber','caution'][j])
    box((x,2.797,2.278),(.113,.079,4.459),'satin')
    for k in range(4):box((x,2.786,.859+k),(.127,.109,.069),'titanium')
    box((x-s*.156,2.845,1.677),(.234,.274,.575),'fog',.019)
    box((x-s*.156,2.698,1.687),(.211,.039,.547),'white')
    box((x-s*.156,2.666,1.753),(.157,.024,.186),'graphite')
    for k in range(3):
        box((x-s*.156,2.65,1.809-k*.043),(.11,.016,.021),'green' if k==1 else 'blue')
    for t in (-1,1):
        box((x,2.978*t,.53),(.219,.226,.055),'iron')
        box((x,2.978*t,4.284),(.282,.25,.04),'satin')
        rod((x,2.977*t,4.727),(x,2.977*t,4.806),.085,'iron')
        for q in (-1,1):
            y=t*2.98+.101*q
            bolt((x+.133*s,y,.069),(0,0,1),.025)
# Overhead twin busbar and pneumatic lines.
box((0,2.705,4.643),(8.943,.178,.104),'iron')
for col,z in [('blue',4.61),('satin',4.69),('orangeHV',4.784)]:
    rod((-4.498,2.57,z),(4.498,2.57,z),.034,col,9)
for j in range(8):
    x=-4.006+j*1.146
    box((x,2.667,4.719),(.068,.287,.243),'titanium')
    pipe(bez((x,2.563,4.557),(x-.129,2.538,4.033),(x+1.275,2.538,4.033),(x+1.146,2.563,4.557)),.015,'gasket',6)
# Suspended LED channel supports and cable elbow at each end.
for s in (-1,1):
    for x in (-3.346,-1.213,1.213,3.346):
        box((x,s*2.549,4.519),(.078,.856,.07),'iron')
        box((x,s*2.195,4.491),(.105,.179,.123),'nickel')
    for x in (-4.397,4.397):
        box((x,s*2.161,4.448),(.091,.117,.146),'titanium')
        beam((x,s*2.689,4.545),(x,s*2.161,4.524),.039,.029,'rubber')
group('LineServices')
# Locks, gate loops and warning triangle on the safety interlock.
for x in (-2.354,-.092):
    box((x,0,.863),(.041,.044,1.411),'dark')
for z in (.4,1.292):
    box((-2.39,-.024,z),(.129,.06,.112),'carbon')
    rod((-2.389,-.062,z-.083),(-2.389,-.062,z+.083),.023,'nickel',9)
    for k in (-1,1):bolt((-2.391+k*.043,-.057,z),(0,-1,0),.01)
pipe([(-.182,-.019,.834),(-.182,-.137,.854),(-.182,-.137,1.075),(-.182,-.019,1.097)],.018,'gasket',9)
for z in (.834,1.097):box((-.185,-.025,z),(.177,.049,.058),'iron')
rod((.093,-.119,1.188),(.093,-.14,1.188),.026,'graphite')
rod((.093,-.136,1.188),(.093,-.149,1.188),.017,'nickel')
box((.093,-.129,1.277),(.043,.009,.036),'green')
prism([(1.087,1.084),(1.222,1.084),(1.154,1.214)],.004,-.049,'black')
prism([(1.107,1.098),(1.202,1.098),(1.154,1.188)],.004,-.053,'caution')
box((1.154,-.056,1.146),(.011,.004,.04),'black')
box((1.154,-.056,1.111),(.012,.004,.01),'black')
for j in range(3):
    box((1.345-.011*j,-.049,1.184-.035*j),(.191-.022*j,.006,.014),'black')
for x in (-2.48,0,2.48):
    for z in (.19,1.542):bolt((x,-.036,z),(0,-1,0),.015)
    for s in (-1,1):bolt((x+.052*s,-.054,.044),(0,0,1),.012)
group('D_Fence')
# Roller motor/gearbox on each conveyor, structural cheeks, wiring and photo-eyes.
for side in (-1,1):
    x=3.723*side
    y=1.268*side
    box((x,y,.368),(.311,.215,.29),'iron',.031)
    rod((x-.16,y,.364),(x-.498,y,.364),.111,'blue',14)
    rod((x-.449,y,.364),(x-.594,y,.364),.112,'titanium',14)
    for j in range(7):
        a=j*2*pi/7
        rod((x-.19,y+.11*cos(a),.364+.11*sin(a)),(x-.445,y+.11*cos(a),.364+.11*sin(a)),.012,'cobalt',7)
    box((x-.298,y,.481),(.134,.113,.079),'blue',.012)
    # Position beam emitter
    box((x-.757,y,.389),(.081,.209,.191),'graphite')
    box((x-.757,y,.511),(.119,.113,.08),'safety')
    box((x-.757,y+side*.059,.513),(.071,.013,.042),'dark')
    rod((x-.757,y+side*.067,.511),(x-.757,y+side*.074,.511),.013,'green')
    for j in range(3):
        z=.312+.035*j
        rod((-4.956,1.17*side,z),(4.956,1.17*side,z),.011,'rubber' if j!=1 else 'titanium',6)
    for j in range(10):
        box((j-4.48,1.173*side,.346),(.039,.037,.11),'titanium')
    for j in range(5):
        x1=(j-2)*2
        for s in (-1,1):
            bolt((x1+.082*s,1.088*side,.038),(0,0,1),.014)
            beam((x1,.991*side,.104),(x1+.207*s,.991*side,.278),.039,.04,'iron')
group('D_Conveyor')
# High/low voltage cabinet separation, HMI graph, selectors, slotted fan and stacklights.
for x in (-.268,.268):
    for z in (1.887,1.934,2.011,2.082,2.116):
        box((x,0,z),(.105,.101,.009),'titanium')
for s in (-1,1):
    for z in (.264,1.04,1.647):
        box((s*.362,-.322,z),(.039,.033,.095),'nickel')
    for j in range(8):
        box((s*.409,0,.346+.043*j),(.01,.312,.026),'graphite')
    box((s*.412,.016,1.486),(.018,.251,.163),'dark')
    for j in range(6):
        box((s*.423,-.05+.028*j,1.492),(.012,.014,.078),'ice' if j>2 else 'statusBlue')
for i in range(8):
    h=.032+.079*(.5+.5*sin(i*1.74))
    box((.025+i*.016,-.389,1.221+h/2),(.011,.009,h),'statusBlue' if i<6 else 'green')
for i in range(4):
    x=-.216+i*.102
    collar((x,-.344,1.053),(0,1,0),.018,.036,.029,'nickel',14)
    box((x,-.322,.981),(.071,.013,.028),'carbon')
    box((x,-.331,.981),(.045,.007,.007),'white')
box((.242,-.329,.457),(.153,.016,.213),'white')
prism([(.149,.502),(.331,.502),(.24,.666)],.004,-.342,'black')
prism([(.17,.516),(.31,.516),(.24,.646)],.004,-.345,'safety')
prism([(.26,.62),(.209,.57),(.239,.57),(.219,.532),(.274,.585),(.245,.585)],.006,-.348,'black')
for j in range(5):
    box((.24,-.346,.461-j*.019),(.139-.02*(j%3),.01,.009),'iron')
for j in range(7):
    box((-.086,-.331,.316+j*.044),(.402,.018,.012),'satin')
box((.698,-.231,.493),(.354,.017,.686),'iron')
box((.698,-.246,.683),(.226,.031,.079),'dark',.017,1)
box((.698,-.264,.683),(.176,.018,.036),'satin',.012,1)
group('D_Cabinet')
export_parts('line_equipment')
