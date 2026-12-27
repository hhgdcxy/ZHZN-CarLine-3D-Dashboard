# A cutaway campus on a bevelled base. Roads and markings are above the upper concrete face.
box((0,45,-1.68),(425,375,2.24),'plinth',2.3,detail=5)
box((0,45,-.678),(424.66,374.66,.17),'safety',2,detail=5)
box((0,45,-.369),(424.5,374.5,.62),'iron',1.95,detail=5)
box((0,45,-.117),(424.1,374.1,.18),'paving',1.92,detail=5)
# Straight through roads, with crossings at the gates and dashed lines between junctions.
for y in (-53,56,139,222):
    pad(0,y,-.013,423.92 if y==-53 else 414,12,'road')
    cross=[-202,-94,94,202] if y==-53 else ([-202,-94,-82,22,94,126,202] if y==56 else [-202,-82,22,126,202])
    if y==139:cross=[-202,-110,-82,0,22,110,126,202]
    if y==222:cross=[-202,-110,0,110,202]
    for left,right in zip(cross[:-1],cross[1:]):
        if right-left<19:continue
        dash((left+7,y),(right-7,y))
        for s in (-1,1):
            stripe((left+6,y+s*5.73),(right-6,y+s*5.73),.005,.134,'stripe')
            n=round((right-left)/43)
            for k in range(n):
                arrow(left+(k+.5)*(right-left)/n,y+s*2.89,pi if s==1 else 0)
for x,y0,y1 in [(-202,-53,222),(202,-53,222),(-94,-53,56),(94,-53,56),(-82,56,139),(22,56,139),(126,56,139),(-110,139,222),(0,139,222),(110,139,222)]:
    pad(x,(y0+y1)/2,-.011,12,y1-y0+11.93,'road')
    subset=[y0,56,139,222] if y1==222 and y0<0 else [y0,y1]
    for a,b in zip(subset[:-1],subset[1:]):
        dash((x,a+7),(x,b-7))
        for s in (-1,1):
            stripe((x+s*5.73,a+6),(x+s*5.73,b-6),.006,.14,'stripe')
            for k in range(3):
                arrow(x+s*2.86,a+13+(b-a-26)*k*.5,s*pi/2)
for x in (-179,-104,-81,81,105,188):
    for y in (-53,56):crosswalk(x,y)
for x in (-94,94):
    for y in (-40,43):crosswalk(x,y,11,pi/2)
for x in (-82,22,126):
    for y in (67,128):crosswalk(x,y,11,pi/2)
for x in (-110,0,110):
    for y in (151,212):crosswalk(x,y,11,pi/2)
for x in (-148,-56,56,148):crosswalk(x,139)
# Keep-clear junctions on the main through road. Clip each painted diagonal to the box.
for x,y in ((-94,-53),(94,-53),(22,56),(126,56)):
    radius=5.254
    for sign in (-1,1):
        pad(x+radius*sign,y,.014,.152,2*radius,'marking')
        pad(x,y+radius*sign,.014,2*radius,.152,'marking')
        for j in range(-3,4):
            d=j*radius*.5
            a=max(-radius,-radius-d)
            b=min(radius,radius-d)
            stripe((x+a,y+sign*(a+d)),(x+b,y+sign*(b+d)),.017,.098,'marking')
for s in (-1,1):
    for k in (-1,1):
        pad(s*184+k*5.249,-53+k*2.943,.032,.275,5.067,'stripe')
        for j in range(3):
            pad(s*184+k*(7.207+j*1.416),-53+k*2.943,.028,.208,4.531,'marking')
for x in (-184,-116,-72,-38,14,69,116,175):
    for y in (-60.97,48.27,64.18):
        pad(x,y,-.017,6.6,1.35,'asphalt')
        for j in range(3):
            pad(x+2.11*(j-1),y,-.002,1.935,.924,'iron')
            for k in range(5):pad(x+2.11*(j-1),y-.348+k*.169,.004,1.74,.061,'black')
# Kerbed landscape bands along pedestrian paths and the inner test circuit.
def island(x,y,w,h,m='sward'):
    box((x,y,.027),(w,h,.108),'kerb',.73,detail=4)
    box((x,y,.113),(w-.36,h-.36,.103),m,.6,detail=4)
for x in (-58,-21,21,58):
    island(x,-43.34,32.61,3.22)
    island(x,44.49,32.61,4.78,'lawn')
for x in (-134,-30,74):
    for s in (-1,1):
        island(x+s*23,67.15,30,3.38,'lawn')
    island(x,129.26,76,3.39)
for x in (-56,56):
    for s in (-1,1):island(x+s*27,150,25,3.71,'lawn')
    island(x,213,80,2.88)
for x in (-156,156):
    island(x,150,64,3.71)
    island(x,213,64,2.88)
for y in (-39,38):
    island(-145,y,83,6,'lawn')
for x in (-168,-122,-77,30,77,122,168):island(x,-65.24,41,4.11,'lawn')
island(-40,-65.24,21,4.11,'lawn')
island(-14,-65.24,9,4.11,'lawn')
for side in (-1,1):
    island(side*193,-99,29,62)
    island(side*209.72,88,2.1,254)
for x in (-161,-98,-32,32,98,161):
    island(x,-132.413,58,8.26,'lawn')
# Low perimeter wall with a gap at each security gate.
for x in (-211,211):
    for y,h in ((-101,79),(96,268)):
        box((x,y,.28),(.44,h,.606),'kerb')
        for z in (.726,1.73):box((x,y,z),(.11,h,.085),'iron')
        for j in range(round(h/4)+1):box((x,y-h*.5+h*j/round(h/4),.89),(.14,.14,1.81),'iron')
for y in (-140,230):
    box((0,y,.257),(421,.53,.565),'kerb')
    for z in (.7,1.65):box((0,y,z),(421,.117,.08),'iron')
    for j in range(105):box((-208+j*4,y,.89),(.14,.14,1.8),'iron')
group('CampusGround')

# Continuous test loop. The centre of a straight is Y=-96 ±21. The two ends are X=±147.
def arc_ribbon(cx,angle,a,b,z,m,n=68,start=0,end=pi):
    points=[]
    for i in range(n+1):
        t=angle+start+(end-start)*i/n
        points.append([(cx+r*cos(t),-96+r*sin(t),z) for r in (a,b)])
    surf(points,m,False,False,False)
pad(0,-96,-.016,300,40,'lawn')
for s in (-1,1):
    cx=147*s
    angle=-pi/2 if s>0 else pi/2
    arc_ribbon(cx,angle,.001,16.45,-.016,'lawn')
    for r0,r1,m in ((16.42,25.62,'course'),(16.21,16.42,'kerb'),(25.62,25.83,'kerb')):
        arc_ribbon(cx,angle,r0,r1,-.008,m)
        pad(0,-96+s*(r0+r1)*.5,-.008,294,r1-r0,m)
    for r,m in ((16.92,'stripe'),(25.15,'stripe')):
        arc_ribbon(cx,angle,r-.097,r+.097,.013,m)
        pad(0,-96+s*r,.013,294,.194,m)
    for j in range(12):
        step=pi/12
        arc_ribbon(cx,angle,20.92,21.08,.013,'stripe',4,(j+.21)*step,(j+.79)*step)
    dash((-147,-96+s*21),(147,-96+s*21),.013)
    for j in range(38):
        color='vermilion' if j%2 else 'stripe'
        for a,b in ((16.08,16.8),(25.26,25.99)):
            arc_ribbon(cx,angle,a,b,.022,color,3,j*pi/38,(j+1)*pi/38)
            pad((140+j*.178)*s,-96+s*(a+b)/2,.022,.178,b-a,color)
    for r in (18.95,23.05):
        for x in (-125,-48,58,128):arrow(x,-96+s*r,0 if s<0 else pi,3.5)
    # Armco guide rail with a second return along the curve.
    for z in (.44,.728):
        for j in range(32):
            t=angle+j*pi/32
            beam((cx+26.93*cos(t),-96+26.93*sin(t),z),(cx+26.93*cos(t+pi/32),-96+26.93*sin(t+pi/32),z),.132,.156,'zinc')
        for x0,x1 in ((-147,-28),(-19,147)) if s>0 else ((-147,147),):
            box(((x0+x1)*.5,-96+s*26.93,z),(x1-x0,.136,.156),'zinc')
    for j in range(24):
        t=angle+j*pi/24
        box((cx+27.08*cos(t),-96+27.08*sin(t),.415),(.162,.17,.83),'iron')
        if j%3==1:
            # Inward-facing retroreflective chevrons above the guard rail.
            p=Vector((cx+27.08*cos(t),-96+27.08*sin(t),1.426))
            r=Matrix.Rotation(t,3,'Z')
            box(p,(.148,1.424,.823),'midnight',rot=r)
            box(p+Vector((0,0,-.546)),(.098,.098,.607),'iron')
            for k in (-1,1):
                for dx in (-1,1):
                    beam(p+r@Vector((-.084,k*.338+.209,0)),p+r@Vector((-.084,k*.338-.149,.304*dx)),.137,.089,'safety')
    for j in range(74):
        if s>0 and -28<=-146+4*j<=-19:continue
        box((-146+4*j,-96+s*27.08,.415),(.158,.161,.83),'iron')
# A gated access spur and the timing line.
pad(-23.5,-64.64,-.012,8.78,12.7,'road')
for s in (-1,1):pad(-23.5+s*4.19,-64.62,.009,.157,11.47,'stripe')
for i in range(3):
    for j in range(16):
        pad(i*.502-.502,-121.005+j*.533,.023,.502,.533,'stripe' if (i+j)%2 else 'black')
for x in (-88,-53,51,86):
    island(x,-96,31,19.3,'sward')
for s in (-1,1):
    island(s*127,-96,38,19,'lawn')
# Cross-course timing gantry, sensors and flag posts.
for y in (-122.34,-111.66):
    pilaster(0,y,.002,5.451,.27)
    box((0,y,5.15),(1,.53,.655),'iron')
    for j in (-1,1):beam((.09,y,3.738),(0,y+j*1.135,5.132),.146,.151,'iron')
box((0,-117,5.319),(1.02,10.889,.875),'midnight')
box((0,-117,5.846),(1.13,11.08,.16),'safety')
for y in (-119.05,-115.11):
    box((0,y,4.65),(.15,.129,.529),'satin')
    rod((-.25,y,4.421),(.245,y,4.421),.189,'iron',12)
    rod((-.32,y,4.421),(-.245,y,4.421),.13,'lens',12)
for x in (-6,-4,-2,2,4,6):
    box((x,-121.982,.48),(.121,.178,.96),'orange')
    box((x,-121.982,.693),(.143,.205,.122),'white')

# Proving-ground timing station. Its access spur continues across the track into the infield.
pad(-3.421,-96,-.012,49.963,20.827,'asphalt')
pad(-23.5,-82.544,-.011,8.78,5.916,'road')
pad(-3.422,-106.273,.012,49.528,.155,'stripe')
pad(1.257,-85.727,.012,40.17,.155,'stripe')
for s in (-1,1):
    pad(-23.5+s*4.19,-82.584,.009,.157,5.476,'stripe')
    for j in range(3):
        pad(s*14.349,-98.861+j*3.101,.018,6.675,.113,'stripe')
    pad(s*17.677,-95.762,.018,.113,6.306,'stripe')
for x in (-21,13):arrow(x,-103.286,0,2.91,.022)
arrow(-23.611,-89.487,-pi/2,2.711,.022)
for x in (-10.106,10.106):
    pad(x,-96.241,.019,.135,9.398,'marking')
    for j in range(9):stripe((x-.491,-100.69+j*1.077),(x+.491,-100.347+j*1.077),.022,.176,'marking')

box((0,-95.67,.119),(16.482,9.073,.261),'kerb',.347)
box((-1.946,-95.64,1.89),(10.759,7.369,3.42),'facade')
box((-1.946,-95.64,.527),(10.889,7.426,.544),'iron')
box((-1.946,-95.64,3.554),(11.458,8.227,.338),'midnight')
box((-1.946,-95.64,3.811),(11.389,8.142,.194),'safety')
box((-1.946,-95.64,5.147),(10.571,7.221,2.561),'spandrel')
for s in (-1,1):
    for i in range(8):
        box((-1.946+(i-3.5)*1.492,-95.64+s*3.634,5.147),(.158,.149,2.558),'enamel')
    for i in range(5):
        box((-1.946+5.32*s,-95.64+(i-2)*1.638,5.147),(.147,.159,2.557),'enamel')
    box((-1.946,-95.64+s*3.681,4.492),(10.748,.084,.088),'zinc')
    box((-1.946+s*5.361,-95.64,4.492),(.077,7.32,.088),'zinc')
box((-1.946,-95.64,6.482),(11.582,8.253,.271),'iron')
box((-1.946,-95.64,6.697),(11.691,8.381,.188),'enamel')
box((-1.946,-95.64,6.826),(11.137,7.794,.127),'zinc')
box((-1.946,-99.784,6.222),(11.266,.162,.251),'safety')
for i in range(3):
    x=.966-i*3.281
    box((x,-99.387,1.769),(2.329,.152,2.256),'iron')
    for j in range(9):box((x,-99.489,.847+j*.232),(2.218,.079,.201),'zinc')
    box((x,-99.571,2.562),(1.796,.093,.364),'midnight')
    box((x,-99.574,2.992),(1.322,.147,.076),'ice')
    for s in (-1,1):box((x+s*1.292,-99.532,1.623),(.079,.114,2.561),'orange')
# Exterior stair to the observation deck, with intermediate stringers and handrails.
box((4.618,-92.867,3.792),(2.249,2.362,.225),'iron')
box((3.431,-93.011,4.986),(.114,1.32,2.201),'midnight')
box((3.512,-93.012,5.237),(.079,1.032,1.319),'spandrel')
handrail(4.617,-91.731,3.912,2.218,0,.988)
handrail(5.71,-92.852,3.912,2.251,1,.988)
for j in range(20):
    y=-99.638+j*.289
    z=.425+j*.174
    box((4.656,y,z),(1.699,.309,.114),'zinc')
    box((4.656,y-.131,z+.064),(1.694,.042,.022),'yellow')
for x in (3.854,5.481):
    beam((x,-99.888,.229),(x,-93.82,3.719),.103,.184,'iron')
    beam((x,-99.796,1.357),(x,-93.789,4.91),.079,.077,'safety')
    for j in range(6):box((x,-99.717+1.164*j,.838+j*.691),(.064,.066,1.132),'safety')
    box((x,-91.945,1.994),(.164,.173,3.579),'iron')
# Roof telemetry mast, radio panels and twin track-facing optical heads.
box((-5.336,-93.519,7.047),(1.126,1.133,.347),'iron')
rod((-5.336,-93.519,7.127),(-5.336,-93.519,11.371),.102,'zinc',8,.063)
for s in (-1,1):
    beam((-5.336+s*1.378,-94.832,6.882),(-5.336,-93.519,8.931),.057,.055,'iron')
    box((-5.336+s*.273,-93.519,9.724),(.154,.433,1.188),'enamel')
    for z in (9.371,10.022):box((-5.336+s*.157,-93.519,z),(.357,.112,.096),'iron')
    x=-1.945+4.654*s
    box((x,-99.057,7.168),(.153,.161,.632),'iron')
    box((x,-99.125,7.497),(.406,.687,.292),'enamel',rot=Matrix.Rotation(.18,3,'X'))
    rod((x,-99.442,7.431),(x,-99.568,7.416),.114,'midnight',10)
rod((-5.336,-93.519,11.363),(-5.336,-93.519,11.579),.098,'ruby',8)
group('ProvingLoop')

# Irregular faceted foliage, built once and instanced with varying scale and orientation.
def crown(p,rad,m,seed):
    rng=random.Random(seed)
    rings=[]
    for j in range(6):
        a=pi*(j/5-.5)
        loop=[]
        for i in range(8):
            b=pi/4*i+.32*(j%2)
            r=cos(a)*rng.uniform(.89,1.145)
            v=rng.uniform(-.071,.071)
            loop.append((p[0]+rad[0]*cos(b)*r,p[1]+rad[1]*sin(b)*r,p[2]+rad[2]*(sin(a)+v)))
        rings.append(loop)
    surf(rings,m,True,True,False)
rod((0,0,0),(.035,-.048,3.21),.156,'bark',7,.093)
for i in range(4):
    a=i*1.57+.22
    x=.963*cos(a);y=.963*sin(a)
    rod((0,0,1.47+i*.24),(x,y,2.411+i*.213),.081,'bark',6,.041)
    crown((x*.88,y*.86,2.91+i*.168),(1.235,1.13,1.391),['crown','leaf','grass','leaf'][i],i)
crown((0,0,4.176),(1.591,1.491,1.74),'lightleaf',18)
group('AvenueTree')
rod((0,0,0),(0,0,4.09),.113,'bark',6,.049)
for j in range(3):crown((0,0,2.01+j*1.43),(1.281-.14*j,1.295-.14*j,1.684),['crown','grass','leaf'][j],j+10)
group('Evergreen')
for j in range(7):crown((j*.91-2.73,.364*sin(j*1.32),.643+.26*cos(j*1.99)),(1.15,.95,.69+.18*sin(j)),['leaf','lightleaf','grass'][j%3],j+17)
group('Hedge')

lathe((0,0,0),(0,0,1),[(0,.221),(.33,.221),(.498,.113),(6.43,.059)],'iron',8)
for s in (-1,1):
    beam((0,0,6.108),(0,1.137*s,6.844),.139,.11,'iron')
    box((0,1.591*s,6.844),(.548,1.343,.133),'graphite',.051,1)
    box((0,1.593*s,6.773),(.464,1.166,.023),'ice')
box((0,0,4.099),(.162,.16,.519),'yellow')
group('StreetLight')

# Security checkpoint faces the west and east public entrances.
for s in (-1,1):
    for x in (-1.775,1.775):
        pilaster(x,s*6.953,0,5.55,.321)
    box((0,s*6.943,3.634),(4.227,.596,.731),'zinc')
    for j in range(4):box((0,s*6.953,.184+.33*j),(4.995,.578,.295),'yellow' if j%2 else 'iron')
box((0,0,5.758),(6.77,15.86,.435),'enamel',.153)
box((0,0,5.965),(6.437,15.55,.135),'iron',.064)
box((0,0,5.371),(6.492,15.485,.731),'navy',.11)
for x in (-2.073,2.073):
    box((x,0,4.972),(.165,12.361,.059),'led')
box((0,0,.122),(8.55,1.429,.244),'kerb',.38)
box((0,0,.726),(3.216,1.374,.991),'white',.15)
box((0,0,1.889),(3.111,1.29,1.346),'spandrel',.089)
for x in (-1.493,0,1.493):
    for s in (-1,1):box((x,s*.667,1.83),(.108,.071,1.41),'white')
box((0,0,2.59),(3.617,1.682,.143),'enamel',.071)
for s in (-1,1):
    box((2.823*s,0,.822),(.38,.436,1.442),'orange',.042)
    box((2.823*s,0,1.539),(.438,.441,.183),'graphite',.037)
    box((2.823*s,s*.238,1.263),(.266,.071,.093),'green')
    rod((1.922*s,s*.61,.273),(1.922*s,s*.612,1.914),.06,'graphite')
    box((1.922*s,s*.61,1.949),(.312,.22,.173),'white')
    # Outboard bearing carries the full-length arm clear of the roof as it rises.
    box((3.381*s,s*.168,.857),(.211,.296,1.316),'navy')
    box((3.381*s,s*.196,1.538),(.231,.379,.384),'orange')
    box((3.923*s,-s*.431,1.331),(.126,.134,2.269),'iron')
    box((3.923*s,-s*.431,2.487),(.436,.294,.273),'enamel')
    rod((4.119*s,-s*.431,2.488),(4.206*s,-s*.431,2.488),.108,'black',10)
    rod((4.205*s,-s*.431,2.488),(4.214*s,-s*.431,2.488),.073,'lens',10)
group('SecurityGate')
arm_x=.864
box((arm_x,2.67,0),(.13,5.351,.136),'enamel')
for i in range(9):box((arm_x,.389+i*.574,0),(.142,.269,.148),'red')
rod((-.183,.002,0),(arm_x+.124,.002,0),.107,'iron',12)
rod((arm_x-.104,0,0),(arm_x+.115,0,0),.163,'graphite',12)
rod((arm_x+.117,0,0),(arm_x+.146,0,0),.091,'yellow',10)
group('EntryBarrier')
export_parts('campus_site')
