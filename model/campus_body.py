# Body in white. Welded frame, rocker flanges, bare wheelhouses, floor members and pre-paint door skins.
def edge(points,rad,m='paint'):
    pipe(points,rad,m,7)
def bore(x,y,z,r):
    # Shallow punched holes use one recessed cap and a flared lip. These repeat on every stored body.
    n=10 if r>.016 else 7
    a=[(cos(k*2*pi/n),sin(k*2*pi/n)) for k in range(n)]
    inner=[vertex((x+u*r,y+v*r,z+.0005)) for u,v in a]
    outer=[vertex((x+u*r*1.185,y+v*r*1.185,z+.003)) for u,v in a]
    face(inner,'iron')
    for j in range(n):
        k=(j+1)%n
        face((inner[j],outer[j],outer[k],inner[k]),'zinc',True)

def stiffener(x,y,z,w,d,h):
    # A stamped bead with rolled shoulders, rather than a solid raised block.
    surf([[(x+w*a,y+d*b,z+h*c) for a,c in ((-.5,0),(-.419,1),(.419,1),(.5,0))]
          for b in (-.5,.5)],'paint',False,False,False)
    for s in (-1,1):
        face([vertex((x+w*a,y+s*d*.5,z+h*c)) for a,c in ((-.5,0),(-.419,1),(.419,1),(.5,0))],'paint',rev=s<0)

def flange_hole(x,y,z,r,s,curved=False):
    # Embossed service opening in a near-vertical panel.
    a=[(cos(k*pi/4),sin(k*pi/4)) for k in range(8)]
    def rim(u,v,k):
        q=x+u*r*k
        h=z+v*r*k
        offset=.003*s*(k-1)
        if not curved:return (q,y+offset,h)
        # Follow both gradients on the curved fender so the hole cannot disappear through the skin.
        ratio=((h-arch(q))/(belt(q)-arch(q))-.27)/.44
        return (q,s*(width(q)-.015+.013*ratio)+offset,h)
    face([vertex(rim(u,v,1)) for u,v in a],'iron',rev=s>0)
    surf([[rim(u,v,k) for u,v in a] for k in (1,1.315)],'satin',True,False,False,s<0)
# Floor with stiffener channels and sill flanges. Local height 0.162 is supported by a skid.
for s in (-1,1):
    box((0,s*.686,.236),(3.568,.137,.128),'paint',.031)
    for t in (-1,1):
        box((s*1.638,t*.449,.389),(1.246,.173,.191),'paint',.032)
        for k in range(6):bore(s*(1.179+k*.174),t*.451,.485,.028)
    box((s*2.173,0,.504),(.157,1.457,.224),'paint',.027)
    for j in (-2,-1,0,1,2):bore(s*2.171,j*.254,.619,.034)
    box((0,s*.879,.209),(2.164,.109,.083),'paint',.016)
    # The return flange ends at |y|=1.012. Spot-welding caps centre on |y|=.995.
    box((0,s*.9615,.209),(2.167,.101,.014),'paint')
    for j in range(14):
        flat([(-.975+.15*j+.011*cos(a*pi/4),.995*s+.011*sin(a*pi/4)) for a in range(8)],.217,'satin')
for x in (-.98,-.461,.301,.947):
    box((x,0,.278),(.127,1.721,.109),'paint',.021)
    for j in (-3,-2,-1,0,1,2,3):bore(x,j*.228,.335,.021)
box((0,0,.212),(2.539,1.632,.051),'paint',.017)
for n in range(8):
    y=(n-3.5)*.182
    for x,w in ((-.719,.371),(-.09,.597),(.631,.459)):
        stiffener(x,y,.237,w,.059,.024)
for s in (-1,1):
    for x in (-.737,.628):
        # Seat mounts and gusseted side rails meet the existing cross members.
        for y in (.233,.537):
            q=s*y
            box((x,q,.292),(.308,.096,.072),'paint')
            for u in (-1,1):
                beam((x+u*.149,q,.315),(x+u*.223,q,.263),.096,.029,'paint')
                bore(x+u*.096,q,.328,.016)
    for x in (-.768,-.183,.53):
        box((x,s*.808,.278),(.225,.133,.048),'paint')
        bore(x,s*.817,.302,.024)
    for a in (-1,1):
        # Suspension towers, pierced top mounts and inner fender webs.
        x=a*1.479
        y=s*.554
        lathe((x,y,.475),(0,0,1),[(0,.193),(.082,.194),(.262,.163),(.301,.124),(.313,.116)],'paint',14)
        bore(x,y,.788,.046)
        for k in range(3):
            ang=k*2*pi/3
            bore(x+.084*cos(ang),y+.084*sin(ang),.788,.012)
        for u in (-1,1):
            beam((x+u*.103,y,.727),(x+u*.371,s*.47,.472),.095,.055,'paint')
            beam((x+u*.224,s*.471,.472),(x+u*.318,s*.661,.608),.046,.052,'paint')
        beam((a*1.111,s*.694,.83),(a*1.955,s*.718,.806),.118,.086,'paint')
        # The nest closes on a reinforced datum tab beneath the wheel opening.
        beam((a*1.827,s*.468,.407),(a*1.827,s*.887,.276),.133,.069,'paint')
        box((a*1.827,s*.903,.276),(.142,.089,.091),'paint')
        box((a*1.827,s*.949,.276),(.091,.006,.066),'satin')
        # Connections to the front/rear crash-box extensions.
        box((a*2.214,s*.515,.498),(.199,.157,.257),'paint')
        box((a*2.316,s*.515,.492),(.032,.193,.179),'zinc')
        for u in (-1,1):
            box((a*2.335,s*.515,.492+u*.043),(.013,.114,.034),'graphite')
for y in (-.247,.247):
    box((0,y,.257),(.248,.083,.046),'paint')
    bore(0,y,.284,.021)
for x,s in ((1.035,1),(-1.05,-1)):
    box((x,0,.575),(.07,1.767,.664),'paint',.044,0)
    for y in [-.69,-.34,.34,.69]:
        box((x-.04*s,y,.603),(.037,.183,.377),'satin',.061,0)
        box((x-.062*s,y,.603),(.025,.15,.344),'paint',.042,0)
    box((x,0,.913),(.134,1.741,.041),'paint')
    for y in (-.729,-.571,-.283,.283,.571,.729):bore(x,y,.935,.02)
    for y in (-.524,-.162,.162,.524):box((x-s*.052,y,.609),(.061,.055,.481),'paint')
    for y in (-.088,.088):
        rod((x-s*.041,y,.749),(x-s*.05,y,.749),.054,'graphite',10)
group('BodyFloor')

# Continuous unglazed frame and double-layer return surfaces around the side openings.
for s in (-1,1):
    for end in (-1,1):
        xs=sorted([end*x for x in [1.073,1.081]+[1.48-.397*cos(i*pi/23) for i in range(24)]+series(1.884,2.301,11)])
        rows=[]
        for x in xs:
            w=width(x)-.019;h=belt(x);f=arch(x)
            rows.append([(x,s*(w+j),f+(h-f)*k) for j,k in [(-.161,0),(-.013,0),(0,.27),(.013,.71),(-.018,1),(-.121,1.033)]])
        surf(rows,'paint',False,False,True,s<0)
        arc=[(end*(1.48-.398*cos(i*pi/22)),s*.94,.351+.398*sin(i*pi/22)) for i in range(23)]
        surf([[(x,y,z),(x,s*.596,z+.034)] for x,y,z in arc],'paint',False,False,True,s*end<0)
        edge(arc,.014)
        for j in range(12):
            a=pi*(j+.5)/12
            x=end*(1.48-.405*cos(a))
            face([vertex((x+.011*cos(t*pi/3),.957*s,.354+.405*sin(a)+.011*sin(t*pi/3))) for t in range(6)],'iron',rev=s>0)
        # Pressed return lip and radial reinforcement beads on the inner wheel tub.
        for j in range(1,7):
            a=pi*j/7
            q=end*(1.48-.393*cos(a))
            beam((q,s*.638,.367+.393*sin(a)),(q,s*.893,.353+.393*sin(a)),.028,.024,'paint')
        for j in range(3):
            q=end*(1.927+.117*j)
            flange_hole(q,0,.523,.023,s,True)
        for x in (.939,1.032):
            beam((end*x,.873*s,.253),(end*(x+.026),s*.846,.96),.076,.104,'paint')
        box((end*1.062,.875*s,.592),(.064,.092,.738),'paint',.015)
        for q in (-1,1):box((end*1.052,.902*s,.575+q*.238),(.091,.078,.055),'zinc',.013)
    # Inner and outer B-pillar stampings rise from the sill.
    for k in (-1,1):
        p=[(-.114+k*.043,.868*s,.243),(-.114+k*.043,.866*s,.97),(-.126+k*.031,.686*s,1.469)]
        for a,b in zip(p,p[1:]):beam(a,b,.065,.062,'paint')
    box((-.114,.892*s,.588),(.057,.029,.669),'paint',.016)
    for j in range(4):
        z=.386+.152*j
        flange_hole(-.114,.914*s,z,.015,s)
    for z in (.315,.864):
        box((-.114,.895*s,z),(.096,.024,.072),'paint')
        flange_hole(-.114,.909*s,z,.018,s)
    # Roof-rail flanges, door hinge plates and spotting marks stay inside the welding envelope.
    for q in (-.961,.963):
        for h in (.469,.776):
            box((q,s*.88,h),(.119,.035,.093),'paint')
            flange_hole(q,s*.899,h,.018,s)
    for k in (-1,1):
        beam((-.114+k*.029,s*.757,1.277),(-.114+k*.16,s*.696,1.444),.034,.036,'paint')
    for a,b in [(-2.019,-1.058),(1.031,1.378)]:
        surf([[(x,s*(width(x)-.077),belt(x)-.012),(x,s*roofW(x),top(x)-.047)] for x in series(a,b,12)],'paint',False,False,True,s<0)
    for k in (-1,1):
        edge([(x,s*(roofW(x)+k*.024),top(x)-.048) for x in series(-1.981,1.375,31)],.033)
    for x,z in ((-.617,1.488),(.17,1.487)):
        box((x,.679*s,z),(.391,.136,.066),'paint',.023)
    for j in range(14):
        x=-1.885+j*.221
        bore(x,s*roofW(x),top(x)-.013,.009)
for x,w in ((-1.107,.153),(-.328,.074),(.383,.193),(1.043,.163)):
    rows=[]
    for k in range(5):
        u=x+(k/4-.5)*w
        rows.append([(u,roofW(u)*v,top(u)-.051*v*v) for v in (-1,-.85,-.52,0,.52,.85,1)])
    surf(rows,'paint',False,False,True,True)
    for k in (-1,1):
        u=x+k*w/2
        edge([(u,v*roofW(u),top(u)-.051*v*v-.013) for v in series(-1,1,11)],.015)
    for j in (-2,-1,0,1,2):
        y=j*.205
        bore(x,y,top(x)-.051*(y/roofW(x))**2+.001,.016 if w<.1 else .024)
# Front cowl with punched ventilation slots and a rear parcel shelf.
for x in (1.225,-1.756):
    h=.831 if x>0 else .785
    box((x,0,h),(.269,1.363,.074),'paint')
    for j in range(15):
        pad(x,(j-7)*.077,h+.038,.127,.031,'iron')
    for s in (-1,1):
        beam((x,s*.632,h),(x+(.143 if x>0 else -.113),s*.748,h+.034),.067,.07,'paint')
group('BodyFrame')
# Door outers, bonnet and tailgate before they acquire glass, exterior trim or lamps.
for s in (-1,1):
    for a,b in ((-1.047,-.185),(-.047,1.033)):
        surf([[(x,s*(width(x)+offset),z) for offset,z in ((-.067,.247),(-.026,.296),(-.007,.676),(-.02,belt(x)-.049),(-.057,belt(x)),(-.107,belt(x)))] for x in series(a,b,11)],'paint',False,False,True,s<0)
        for x in (a,b):
            beam((x,s*(width(x)-.071),belt(x)-.01),(x,s*roofW(x),top(x)-.066),.043,.041,'paint')
        box((a+.157,s*(width(a+.157)-.01),.787),(.157,.021,.038),'satin',.008)
for a,b in ((1.311,2.31),(-2.334,-1.931)):
    surf([[(x,(width(x)-.073)*v,top(x)-.062*v*v) for v in (-1,-.92,-.74,-.49,0,.49,.74,.92,1)] for x in series(a,b,12)],'paint',False,False,True,True)
    for s in (-1,1):
        # Return hems along the open hood and decklid edges catch the inspection lights.
        surf([[(x,s*(width(x)-.073-d),top(x)-.062-h) for d,h in ((0,0),(.011,.025),(.037,.031))]
              for x in series(a,b,12)],'paint',False,False,True,s>0)
        for j in range(6):
            x=a+(b-a)*(j+.5)/6
            face([vertex((x+.011*cos(n*pi/3),s*(width(x)-.069),top(x)-.078+.011*sin(n*pi/3))) for n in range(6)],'satin',rev=s>0)
for s in (-1,1):
    box((2.272*s,0,.557),(.124,1.433,.29),'paint',.061,0)
    for y in (-.612,-.553,.553,.612):
        rod((2.331*s,y,.578),(2.342*s,y,.578),.022,'graphite',8)
group('BareSkins')
# The carrier datum sits at z=.56 on the conveyor. Locator pins at z=.148 support the rail undersides.
for y in (-.726,.726):
    box((0,y,.042),(5.486,.128,.084),'iron')
    for x in (-1.912,-.774,.774,1.912):
        box((x,y,.107),(.163,.18,.089),'yellow')
        if abs(x)>.8:box((x,y,.152),(.163,.111,.067),'graphite')
    for s in (-1,1):
        box((s*2.616,y,.093),(.164,.216,.108),'safety')
        box((s*2.616,y,.153),(.108,.137,.019),'iron')
        box((s*2.715,y,.052),(.079,.147,.103),'satin')
        box((s*2.759,y,.041),(.017,.112,.047),'graphite')
        box((s*2.102,y,.103),(.172,.184,.049),'satin')
        bore(s*2.102,y,.129,.021)
        box((s*.771,y,.155),(.096,.109,.033),'iron')
for x in (-2.1,-.804,.804,2.1):box((x,0,.042),(.108,1.519,.08),'satin')
group('BodySkid')
export_parts('campus_body')
