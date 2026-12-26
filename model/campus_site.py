# A cutaway campus on a bevelled base. Roads and markings are above the upper concrete face.
box((0,4,-1.68),(425,293,2.24),'plinth',2.3,detail=5)
box((0,4,-.678),(424.66,292.66,.17),'safety',2,detail=5)
box((0,4,-.369),(424.5,292.5,.62),'iron',1.95,detail=5)
box((0,4,-.117),(424.1,292.1,.18),'paving',1.92,detail=5)
# Straight through roads, with crossings at the gates and dashed lines between junctions.
for y in (-53,56,139):
    pad(0,y,-.013,423.92 if y==-53 else 414,12,'road')
    cross=[-202,-94,94,202] if y==-53 else ([-202,-94,-82,22,94,126,202] if y==56 else [-202,-82,22,126,202])
    for left,right in zip(cross[:-1],cross[1:]):
        if right-left<19:continue
        dash((left+7,y),(right-7,y))
        for s in (-1,1):
            stripe((left+6,y+s*5.73),(right-6,y+s*5.73),.005,.134,'stripe')
            n=round((right-left)/43)
            for k in range(n):
                arrow(left+(k+.5)*(right-left)/n,y+s*2.89,pi if s==1 else 0)
for x,y0,y1 in [(-202,-53,139),(202,-53,139),(-94,-53,56),(94,-53,56),(-82,56,139),(22,56,139),(126,56,139)]:
    pad(x,(y0+y1)/2,-.011,12,y1-y0+11.93,'road')
    subset=[y0,56,139] if y1==139 and y0<0 else [y0,y1]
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
for y in (-39,38):
    island(-145,y,83,6,'lawn')
for x in (-168,-122,-77,30,77,122,168):island(x,-65.24,41,4.11,'lawn')
island(-40,-65.24,21,4.11,'lawn')
island(-14,-65.24,9,4.11,'lawn')
for side in (-1,1):
    island(side*193,-99,29,62)
    island(side*209.72,47,2.1,172)
for x in (-161,-98,-32,32,98,161):
    island(x,-132.413,58,8.26,'lawn')
# Low perimeter wall with a gap at each security gate.
for x in (-211,211):
    for y,h in ((-101,79),(44,177)):
        box((x,y,.28),(.44,h,.606),'kerb')
        for z in (.726,1.73):box((x,y,z),(.11,h,.085),'iron')
        for j in range(round(h/4)+1):box((x,y-h*.5+h*j/round(h/4),.89),(.14,.14,1.81),'iron')
for y in (-140,148):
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
    box((2.823*s,s*.238,1.539),(.266,.071,.093),'green')
    rod((1.922*s,s*.61,.273),(1.922*s,s*.612,1.914),.06,'graphite')
    box((1.922*s,s*.61,1.949),(.312,.22,.173),'white')
group('SecurityGate')
box((0,2.67,0),(.13,5.351,.136),'enamel')
for i in range(9):box((0,.389+i*.574,0),(.142,.269,.148),'red')
rod((-.183,.002,0),(.186,.002,0),.162,'iron')
group('EntryBarrier')
export_parts('campus_site')
