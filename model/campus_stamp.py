# Tandem transfer press. The moving ram is modelled with its datum on the lower die closing plane.
# Overall height is below the shop's travelling-crane truss. Incoming sheet length is 4.65 m.
palette({'pressBlue':('255675',.34,.3),'pressFace':('397e9b',.31,.27),'die':('697b8c',.31,.61)})
def side_mark(x,y,z,s):
    box((x,y,z),(.888,.092,1.506),'enamel',.052)
    box((x,y+s*.054,z+.291),(.697,.035,.423),'midnight')
    for j in range(4):box((x-.231+j*.151,y+s*.079,z+.294),(.092,.021,.106),'green' if j<3 else 'amber')
    for i in range(3):rod((x+(i-1)*.243,y+s*.055,z-.23),(x+(i-1)*.243,y+s*.123,z-.23),.064,['red','lime','yellow'][i],10)
    for i in range(3):box((x,y+s*.055,z-.409-i*.112),(.691,.027,.051),'zinc')

# Base, bolster, guides and crown.
box((0,0,.18),(9.823,7.214,.36),'iron',.106)
box((0,0,.604),(9.495,6.846,.653),'pressBlue',.083)
box((0,0,1.108),(7.275,4.36,.487),'die',.046)
box((0,0,1.434),(6.929,3.683,.166),'aluminium',.042)
box((0,0,1.612),(5.24,2.703,.184),'pressBlue',.053)
box((0,0,1.728),(4.758,2.149,.048),'zinc')
for s in (-1,1):
    for j in range(9):
        box(((j-4)*.726,s*2.181,1.191),(.375,.076,.129),'graphite')
        bolt(((j-4)*.726,s*2.244,1.192),(0,s,0),.046)
    box((0,s*3.354,.631),(8.887,.198,.473),'graphite')
    for v in range(7):box(((v-3)*1.077,s*3.472,.649),(.871,.087,.216),'yellow' if v%2 else 'iron')
    for k in (-1,1):
        x=k*3.846;y=s*2.525
        box((x,y,4.017),(1.416,1.551,6.338),'pressFace',.162)
        box((x,y,1.053),(1.695,1.746,.413),'pressBlue',.043)
        box((x,y,6.827),(1.66,1.779,.535),'pressBlue',.057)
        box((x,y+s*.801,4.025),(.816,.114,4.993),'pressBlue',.034)
        box((x-k*.632,y-s*.592,4.023),(.409,.414,5.791),'die',.059)
        rod((x-k*.769,y-s*.809,1.289),(x-k*.769,y-s*.809,6.988),.139,'chrome',16)
        side_mark(x,y+s*.912,2.317,s)
        for j in range(7):
            box((x,y+s*.868,4.293+j*.188),(.691,.135,.071),'seal')
        for j in (-1,1):
            pipe([(x+k*.401,y+s*.263,1.21),(x+k*.825,y+s*.25,1.61),(x+k*.835,y+s*.25,5.73),(x+k*.453,y+s*.25,6.423)],.066,'pressBlue')
        box((x,y+s*.899,6.005),(.449,.145,.634),'marking')
        box((x,y+s*.979,6.004),(.056,.014,.372),'black')
        for j in range(4):bolt((x+(j-1.5)*.288,y+s*.941,6.873),(0,s,0),.067)
    for x in (-2.657,2.657):
        rod((x,2.169*s,1.346),(x,2.169*s,5.198),.064,'orange',12)
        rod((x,2.169*s,1.754),(x,2.169*s,4.937),.069,'ice',12)
    for x in (-1.883,1.883):
        lathe((x,s*.987,6.219),(0,0,1),[(0,.411),(.108,.497),(.574,.497),(.636,.604),(.927,.604)],'iron',20)
box((0,0,7.899),(9.664,6.912,1.881),'pressBlue',.156)
box((0,0,8.714),(9.867,7.025,.519),'pressFace',.076)
box((0,0,9.064),(10.216,7.515,.242),'iron')
for s in (-1,1):
    handrail(0,s*3.614,9.204,9.923)
    handrail(s*4.971,0,9.204,7.148,1)
    box((0,s*3.506,7.917),(8.349,.124,1.04),'paint')
    box((0,s*3.577,7.917),(6.214,.057,.927),'midnight')
    for j in (-1,1):
        for k in range(4):box((j*3.531+k*.135-.205,s*3.603,7.869),(.059,.046,.766),'pressBlue')
    # Lip lighting and pressure accumulator vessels.
    box((0,s*2.993,6.951),(5.989,.139,.086),'led')
    for x in (-3.49,-2.579,2.579,3.49):
        lathe((x,1.497*s,9.213),(0,0,1),[(0,.351),(.933,.351),(1.083,.276),(1.193,.068)],'satin',12)
        rod((x,1.497*s,9.612),(x,1.497*s,9.711),.364,'blue',12)
    for x in (-1.179,1.179):
        rod((x,.334*s,9.721),(x,2.172*s,9.721),.476,'iron',16)
        for j in range(8):rod((x,s*(1.024+j*.139),9.721),(x,s*(1.061+j*.139),9.721),.511,'satin',12)
    for j in range(3):
        y=s*(2.517+.315*j)
        pipe([(-4.213,y,9.219),(-4.213,y,9.872),(-3.947,y,10.117),(3.93,y,10.117),(4.125,y,9.903),(4.125,y,9.243)],.079,['blue','red','aluminium'][j])
for j in range(16):
    z=.36+j*.562
    rod((-4.781,1.391,z),(-4.781,2.536,z),.035,'yellow')
for y in (1.39,2.54):rod((-4.782,y,0),(-4.782,y,9.996),.053,'yellow')
group('PressBed')

# Slide, die face and hydraulic piston rods. Stroke is 2.1 m, closing plane Z=1.752.
box((0,0,.118),(4.997,2.314,.236),'die',.037)
box((0,0,.357),(5.421,2.923,.241),'satin',.044)
box((0,0,.649),(6.17,3.273,.366),'graphite',.047)
box((0,0,1.303),(6.411,3.411,1.004),'paint',.092)
box((0,0,1.867),(6.057,3.173,.136),'die',.053)
chevrons(0,-1.669,.681,6.14,.113,.336)
for s in (-1,1):
    box((0,s*1.722,1.298),(3.648,.071,.58),'iron')
    for i in range(10):
        box(((i-4.5)*.323,1.766*s,1.325),(.188,.058,.269),'satin')
        bolt(((i-4.5)*.323,1.708*s,.61),(0,s,0),.056)
    for k in (-1,1):
        x=k*1.883;y=s*.987
        lathe((x,y,1.881),(0,0,1),[(0,.539),(.146,.535),(.181,.401),(.292,.371),(4.388,.371)],'chrome',20)
        rod((x,y,2.327),(x,y,2.409),.382,'copper',20)
        rivet_ring((x,y,2.026),(0,0,1),.445,8,.04)
        x=k*3.077;y=s*1.716
        for z in (.872,1.626):collar((x,y,z),(0,0,1),.283,.264,.156,'iron',16)
group('PressSlide')
box((0,0,.017),(4.65,1.992,.034),'aluminium',.027)
group('SteelBlank')
# Formed floor pan with centre beads, a wheelhouse rebate and recessed seats.
def pan(x,y):
    h=.018+.119*(abs(y)/1.028)**7+.048*(abs(x)/2.233)**6
    h+=.102*math.exp(-((y/.208)**2))
    for p in (-1.078,1.078):h+=.067*math.exp(-((x-p)/.187)**2)
    return h
def pw(x):
    return 1.013-.17*math.exp(-((abs(x)-1.566)/.39)**2)
rows=[]
for j in range(41):
    x=(j/40-.5)*4.62
    rows.append([(x,pw(x)*k/12,pan(x,pw(x)*k/12)) for k in range(-12,13)])
surf(rows,'pressed',False,False,True,True)
for s in (-1,1):
    for j in (-1,1):
        for k in range(3):
            y=s*(.349+k*.164)
            path=[]
            for n in range(10):
                x=j*(.138+.077*n)
                path.append((x,y,pan(x,y)+.004))
            pipe(path,.013,'aluminium',6)
    for j in range(15):
        x=(j-7)*.281
        y=s*(pw(x)-.062)
        rod((x,y,pan(x,y)),(x,y,pan(x,y)+.008),.024,'die',8)
group('StampedFloor')
# Negative, aligned to the stamped profile. Cap the perimeter from behind.
insert=[[(x,y,z-.199) for x,y,z in row] for row in rows]
surf(insert,'die',False,False,True)
for border in (insert[0],insert[-1],[r[0] for r in insert],[r[-1] for r in insert]):
    surf([[(x,y,z),(x,y,.004)] for x,y,z in border],'die')
group('PressInsert')

# Roller transfer module, ten metres long. Top of the feed rolls is z=1.752.
for s in (-1,1):
    y=1.226*s
    box((0,y,1.468),(9.961,.183,.437),'pressBlue')
    box((0,y+s*.106,1.536),(9.951,.033,.094),'yellow')
    box((0,y,1.173),(9.943,.176,.143),'iron')
    for x in (-4.7,0,4.7):
        box((x,y,.563),(.217,.212,1.131),'pressBlue')
        box((x,y,.048),(.449,.412,.096),'iron')
        beam((x,y,.347),(x+(-.69 if x>0 else .69),y,1.201),.107,.101,'satin')
    for k in range(18):
        x=(k-8.5)*.553
        rod((x,y,1.573),(x,y+s*.129,1.573),.073,'iron')
        bolt((x,y+s*.132,1.573),(0,s,0),.036)
for k in range(18):
    x=(k-8.5)*.553
    rod((x,-1.191,1.573),(x,1.19,1.573),.179,'chrome',12)
group('FeedRolls')
# Coil stock and expanding mandrel. Coil axis is Y.
collar((0,0,0),(0,1,0),2.131,1.618,.422,'pressed',48)
for s in (-1,1):
    for i in range(17):collar((0,s*1.068,0),(0,1,0),.015,.509+.063*i,.492+.063*i,'satin',36)
    for k in range(4):
        a=pi*k/2+.329
        box((.988*cos(a),s*1.092,.988*sin(a)),(1.142,.024,.067),'iron',rot=Matrix.Rotation(-a,3,'Y'))
        box((1.618*cos(a),0,1.618*sin(a)),(.043,2.153,.07),'iron',rot=Matrix.Rotation(-a,3,'Y'))
group('SteelCoil')
box((0,0,.124),(5.612,4.883,.248),'iron')
for s in (-1,1):
    y=s*1.643
    prism([(-2.31,.242),(2.101,.242),(.871,2.684),(-.871,2.684)],.516,y,'pressBlue')
    rod((0,1.105*s,2.392),(0,2.184*s,2.392),.697,'paint',24)
    rod((0,2.184*s,2.392),(0,2.269*s,2.392),.481,'iron',24)
    rivet_ring((0,2.277*s,2.392),(0,s,0),.39,10,.049)
    box((-3.522,y,1.051),(1.03,.682,2.103),'pressFace',.091)
    box((-3.531,y,2.242),(1.229,.723,.389),'paint',.043)
rod((0,-2.396,2.392),(0,2.396,2.392),.395,'chrome',24)
rod((-3.514,-1.381,1.561),(-3.514,1.381,1.561),.191,'aluminium',20)
rod((-3.514,-1.381,1.992),(-3.514,1.381,1.992),.191,'satin',20)
surf([[(-.669,side*1.006,3.867),(-1.651,side*1.006,3.278),(-3.514,side*1.006,1.783),(-4.663,side*1.006,1.783)] for side in (-1,1)],'aluminium')
group('Decoiler')
box((0,0,.108),(5.141,2.56,.215),'iron')
for x in (-2.436,2.436):
    for s in (-1,1):
        pilaster(x,1.224*s,.12,1.923,.134)
        box((x,s*1.219,2.053),(.206,.197,.095),'safety')
for j in range(24):
    z=.246+.0585*j
    box((0,0,z),(4.682,2.018,.047),'satin' if j%2 else 'aluminium')
group('BlankStack')
export_parts('campus_stamp')
