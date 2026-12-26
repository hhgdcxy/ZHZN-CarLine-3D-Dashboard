# Body in white. Welded frame, rocker flanges, bare wheelhouses, floor members and pre-paint door skins.
def edge(points,rad,m='paint'):
    pipe(points,rad,m,7)
def bore(x,y,z,r):
    rod((x,y,z),(x,y,z+.002),r,'iron',10)
    collar((x,y,z+.003),(0,0,1),.006,r*1.143,r,'zinc',10)
# Floor with stiffener channels and sill flanges. Local height 0.162 is supported by a skid.
for s in (-1,1):
    box((0,s*.686,.236),(3.568,.137,.128),'paint',.031)
    for t in (-1,1):
        box((s*1.638,t*.449,.389),(1.246,.173,.191),'paint',.032)
        for k in range(6):bore(s*(1.179+k*.174),t*.451,.485,.028)
    box((s*2.173,0,.504),(.157,1.457,.224),'paint',.027)
    for j in (-2,-1,0,1,2):bore(s*2.171,j*.254,.619,.034)
    box((0,s*.879,.209),(2.164,.109,.083),'paint',.016)
    box((0,s*.943,.209),(2.167,.065,.014),'paint')
    for j in range(14):
        rod((-.975+.15*j,.947*s,.215),(-.975+.15*j,.947*s,.218),.011,'satin',7)
for x in (-.98,-.461,.301,.947):
    box((x,0,.278),(.127,1.721,.109),'paint',.021)
    for j in (-3,-2,-1,0,1,2,3):bore(x,j*.228,.335,.021)
box((0,0,.212),(2.539,1.632,.051),'paint',.017)
for n in range(8):
    y=(n-3.5)*.182
    for x,w in ((-.719,.371),(-.09,.597),(.631,.459)):
        box((x,y,.246),(w,.059,.031),'paint',.012)
for x,s in ((1.035,1),(-1.05,-1)):
    box((x,0,.575),(.07,1.767,.664),'paint',.044,0)
    for y in [-.69,-.34,.34,.69]:
        box((x-.04*s,y,.603),(.037,.183,.377),'satin',.061,0)
        box((x-.062*s,y,.603),(.025,.15,.344),'paint',.042,0)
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
            rod((x,.942*s,.354+.405*sin(a)),(x,.957*s,.354+.405*sin(a)),.011,'iron',7)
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
        rod((-.114,.899*s,z),(-.114,.914*s,z),.015,'iron',8)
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
for x in (-2.1,-.804,.804,2.1):box((x,0,.042),(.108,1.519,.08),'satin')
group('BodySkid')
export_parts('campus_body')
