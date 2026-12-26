# Service gallery alongside the orange bridge crane, end stops and suspended distribution.
for x in (-5.55,-4.38):
    box((x,3.11,9.019),(.55,44.64,.072),'robot')
    box((x,3.11,9.098),(.083,44.51,.087),'iron')
    for j in range(22):
        y=-18.97+2.085*j
        box((x,y,8.723),(.495,.043,.541),'robot')
        if j%3==0:
            for a in (-1,1):
                box((x+a*.244,y,8.795),(.024,.591,.168),'caution')
                for k in range(3):box((x+a*.259,y+(k-1)*.171,8.797),(.011,.084,.167),'black',0,0,Matrix.Rotation(.438,3,'X'))
    for y in (-18.915,25.053):
        box((x,y,9.143),(.254,.311,.269),'iron')
        box((x,y,8.297),(.484,.501,.347),'navy')
        for s in (-1,1):
            beam((x,y,7.551),(x,y+(-1 if y>0 else 1)*.946,8.403),.115,.118,'iron')
            box((x+s*.124,y,4.187),(.051,.346,8.331),'navy')
            box((x+s*.166,y,.267),(.062,.388,.522),'safety')
        box((x,y,.049),(.63,.648,.095),'titanium')
for y in (-19.06,25.19):
    box((-4.965,y,8.699),(1.679,.198,.483),'robot')
    box((-4.965,y,8.778),(1.026,.209,.176),'white')
    for j in range(7):
        box((-5.387+j*.135,y,8.774),(.068,.222,.088),'graphite')
for j in range(9):box((-4.965,-18.161+5.326*j,8.722),(1.013,.142,.304),'robot')
# Narrow walkable service ledge and double top rail.
box((-5.996,3.104,8.443),(.499,44.594,.064),'titanium')
for j in range(24):
    y=-19.124+j*1.933
    box((-6.21,y,8.881),(.036,.045,.955),'safety')
    beam((-5.564,y,8.216),(-6.18,y,8.428),.046,.059,'iron')
for z in (8.937,9.355):box((-6.21,3.102,z),(.044,44.604,.044),'safety')
for z in (8.513,8.613,8.713):
    rod((-4.047,-18.667,z),(-4.047,24.613,z),.029,'iron',8)
for j in range(14):
    y=-18.603+j*3.29
    box((-4.071,y,8.664),(.193,.104,.349),'titanium')
for x in (-5.226,-4.742):box((x,-19.17,4.264),(.038,.044,8.49),'satin')
for j in range(26):box((-4.984,-19.17,.231+j*.326),(.494,.037,.038),'satin')
for s in (-1,1):
    for j in range(9):
        x=-40+10*j
        for y in (-6,7.5):
            y+=2.736*s
            beam((x,y,5.212),(x,y-s*.674,5.843),.067,.08,'iron')
            box((x,y,.063),(.268,.278,.129),'iron')
            for k in range(4):
                box((x,y,.222+k*.197),(.125,.143,.094),'safety')
    for x in (-29,16.5):
        for y in (-17.08,.466,22.664):
            beam((x+s*1.076,y,6.584),(x+s*.562,y,7.023),.075,.083,'dark')
            for k in range(6):box((x+s*1.078,y,.182+.224*k),(.178,.164,.101),'safety')
group('CraneRail')
# Powered trolley travels between assembly and inbound battery staging.
for s in (-1,1):
    box((s*.589,0,.14),(.315,1.841,.273),'yellow',.029)
    for y in (-.671,.671):
        rod((s*.397,y,.13),(s*.784,y,.13),.134,'graphite',16)
        rod((s*.786,y,.13),(s*.817,y,.13),.081,'satin',12)
    box((0,s*.764,.273),(1.427,.255,.207),'caution')
    box((s*.537,0,.334),(.183,1.516,.158),'iron')
    box((s*.469,-.088,.498),(.037,1.731,.193),'safety')
rod((0,-.604,.286),(0,.599,.286),.292,'titanium',20)
for j in range(12):
    a=-.485+j*.087
    rod((0,a,.286),(0,a+.059,.286),.31,'iron',16)
rod((0,-.866,.285),(0,-.549,.285),.192,'blue',16)
box((0,.773,.296),(.472,.539,.511),'iron',.036)
for side in (-1,1):
    rod((.267*side,0,.26),(.095*side,0,-1.085),.021,'dark',8)
box((0,0,-1.151),(.315,.19,.257),'yellow',.046,1)
rod((0,-.11,-1.143),(0,.11,-1.143),.094,'iron')
pipe([(0,0,-1.247),(0,0,-1.343),(.09,0,-1.437),(.05,0,-1.508),(-.044,0,-1.519),(-.106,0,-1.461)],.035,'titanium')
group('CraneTrolley')

# Air-handling plant and motorized louvres sit clear of the identification graphics.
for x in (-81,-62,-48,48,62,81):
    for z in (8.1,12.222):
        box((x,38.098,z),(4.466,.244,1.624),'iron')
        for j in range(8):
            box((x,37.946,z-.665+j*.19),(4.309,.193,.076),'satin',0,0,Matrix.Rotation(.365,3,'X'))
        box((x,37.843,z),(.074,.127,1.526),'fog')
for j in range(23):
    x=-84.021+j*7.623
    box((x,38.18,13.809),(.13,.288,.483),'satin')
    box((x,37.809,13.832),(.636,.782,.109),'iron')
    box((x,37.538,13.762),(.589,.247,.046),'ice')
    box((x,38.102,.443),(.292,.421,.886),'fog')
for k in (-1,1):
    for j in range(6):
        y=-30+12*j
        for z in (9.903,10.282):
            box((k*85.785,y,z),(.32,12,.146),'fog')
        for z in (11.227,12.764):
            box((k*85.786,y,z),(.28,12,.097),'white')
        box((k*85.833,y,11.93),(.019,11.951,2.876),'laminated')
        for d in (-4,-2,0,2,4):
            box((k*85.693,y+d,11.927),(.119,.088,2.879),'fog')
    for z,c in [(3.446,'red'),(3.191,'blue'),(3.722,'satin')]:
        rod((k*85.519,-37,z),(k*85.519,37,z),.084,c,10)
    for j in range(11):box((k*85.588,-36+j*7.198,3.472),(.441,.14,.769),'titanium')
for z in (.45,.71):
    for x,h in [(-60,19),(0,76),(60,19)]:
        rod((x-h*.5,38.034,z),(x+h*.5,38.034,z),.077,'iron' if z<.7 else 'red',9)
for x in (-73.8,-44.4,44.4,73.8):
    box((x,37.916,5.716),(7.651,.484,.267),'fog')
    box((x,37.617,5.607),(6.636,.133,.076),'ice')
    for n in (-1,1):
        box((x+3.764*n,37.803,3.901),(.212,.27,.736),'iron')
        for j,c in enumerate(['green','amber','red']):
            rod((x+3.764*n,37.681,3.704+j*.194),(x+3.764*n,37.627,3.704+j*.194),.076,c,10)
group('WallServices')
# Ridge flashings, skylight curbs and roof mounted extraction fans.
for j in range(9):
    y=-34.36+j*8.59
    for k in (-1,1):box((0,y+k*3.353,14.377),(171,.128,.114),'fog')
    for k in range(5):
        box((0,y-2.519+1.267*k,14.336),(171,.068,.044),'fog')
    if j%2==0:
        for x in (-70,-42,-14,14,42,70):
            box((x,y,14.513),(3.777,2.581,.371),'iron')
            box((x,y,14.871),(3.452,2.294,.703),'fog',.082)
            for s in (-1,1):
                cx=x+s*.836
                rod((cx,y,15.19),(cx,y,15.294),.709,'iron',24)
                rod((cx,y,15.27),(cx,y,15.359),.219,'satin',12)
                for n in range(6):
                    a=n*pi/3
                    beam((cx+.109*cos(a),y+.109*sin(a),15.333),(cx+.682*cos(a+.273),y+.682*sin(a+.273),15.329),.171,.038,'titanium')
                for n in range(3):
                    box((x,y+s*1.149,14.798+n*.123),(3.141,.057,.061),'iron')
for i in range(18):
    x=-85.4+10.046*i
    box((x,0,14.383),(.077,75.586,.107),'satin')
group('RoofEquipment')
# Low-profile aisle arrows, AGV charging pads and crossing lines.
for j in range(10):
    x=-63+j*14
    if min(abs(x-q) for q in (-67,-43,-21,0,22,44,66))<2.27:continue
    for sign in (-1,1):
        u=x+.363*sign
        y=-15.33+.55*sign
        box((u,y,.024),(1.039,.107,.011),'wall')
        for s in (-1,1):
            beam((u+sign*.51,y,.024),(u+.178*sign,y+.246*s,.024),.114,.011,'wall')
for j in range(14):
    box((-66+j*10,-15.33,.018),(5.34,.028,.007),'white')
for j in range(11):
    x=-61+j*12
    for k in range(3):
        box((x+k*.183,-12.277,.017),(.051,.725,.011),'wall')
    box((x+.682,-12.277,.016),(.279,.279,.009),'iron',0,2,Matrix.Rotation(pi/4,3,'Z'))
    box((x+.682,-12.277,.022),(.163,.163,.008),'wall',0,2,Matrix.Rotation(pi/4,3,'Z'))
    for k in (-1,1):
        box((x+2.13,-12.277+k*.76,.017),(6.136,.031,.011),'yellow')
for x in (-51,-29,-8,14,33,54):
    box((x,-17.921,.013),(2.821,1.534,.027),'epoxy')
    for s in (-1,1):
        box((x+s*1.389,-17.921,.028),(.053,1.539,.014),'safety')
        box((x,-17.921+s*.742,.028),(2.782,.053,.014),'safety')
    for j in (-1,0,1):box((x+j*.581,-17.921,.042),(.217,1.167,.018),'safety',0,2,Matrix.Rotation(.463,3,'Z'))
group('AisleMarks')
export_parts('hall_detail')
