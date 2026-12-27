# Tandem transfer press. The moving ram is modelled with its datum on the lower die closing plane.
# Overall height is below the shop's travelling-crane truss. Incoming sheet length is 4.65 m.
palette({'pressBlue':('255675',.34,.3),'pressFace':('397e9b',.31,.27),'die':('697b8c',.31,.61)})
def side_mark(x,y,z,s):
    box((x,y,z),(.888,.092,1.506),'enamel',.052)
    box((x,y+s*.054,z+.291),(.697,.035,.423),'midnight')
    for j in range(4):box((x-.231+j*.151,y+s*.079,z+.294),(.092,.021,.106),'green' if j<3 else 'amber')
    for i in range(3):rod((x+(i-1)*.243,y+s*.055,z-.23),(x+(i-1)*.243,y+s*.123,z-.23),.064,['red','lime','yellow'][i],10)
    for i in range(3):box((x,y+s*.055,z-.409-i*.112),(.691,.027,.051),'zinc')
    for u in (-1,1):
        for v in (-1,1):
            rod((x+u*.389,y+s*.044,z+v*.682),(x+u*.389,y+s*.064,z+v*.682),.023,'iron',6)
    # Pressure readout, key isolator and emergency stop collar.
    for j in range(5):
        box((x-.249+j*.121,y+s*.078,z+.428),(.082,.013,.026),'turquoise' if j<4 else 'satin')
    rod((x-.243,y+s*.057,z-.23),(x-.243,y+s*.097,z-.23),.093,'yellow',10)
    box((x+.268,y+s*.067,z-.017),(.126,.054,.059),'graphite')

def scrap_chute(s):
    # An enclosed trim slot drops offcuts onto the inclined liner. The top of the bin stays below feed height.
    box((0,s*2.218,1.218),(1.129,.109,.231),'graphite')
    box((0,s*2.297,1.336),(1.203,.243,.055),'safety')
    beam((0,s*2.242,1.141),(0,s*2.849,1.017),1.053,.045,'zinc')
    for k in (-1,1):
        beam((k*.541,s*2.243,1.189),(k*.541,s*2.853,1.067),.066,.151,'satin')
    box((0,s*3.091,.955),(2.323,.688,.057),'iron')
    for k in (-1,1):
        box((k*1.13,s*3.091,1.073),(.065,.679,.206),'blue')
        box((0,s*(3.092+k*.319),1.077 if k>0 else .99),(2.246,.055,.212 if k>0 else .04),'pressBlue')
        box((k*.688,s*3.452,1.089),(.273,.077,.066),'safety')
    # Irregular offcut strips, pierced discs and a rolled skeleton edge.
    for j in range(13):
        x=.837*sin(3.171+j*1.883)
        y=s*(3.079+.175*cos(j*2.036))
        z=.997+j*.009
        if j%3:
            box((x,y,z),(.252+.118*cos(j*.85),.083,.011),'satin' if j%2 else 'zinc',rot=Matrix.Rotation(.667*sin(j*1.127),3,'Z'))
        else:
            rod((x,y,z),(x,y,z+.014),.081,'aluminium',9)
    surf([[(x,s*(3.092+k*.038),1.111+.043*sin(x*10)) for k in (-1,1)]
          for x in [j*.071-.685 for j in range(21)]],'zinc',False,False,True,s>0)

# Base, bolster, guides and crown.
box((0,0,.18),(9.823,7.214,.36),'iron',.106)
box((0,0,.604),(9.495,6.846,.653),'pressBlue',.083)
box((0,0,1.108),(7.275,4.36,.487),'die',.046)
box((0,0,1.434),(6.929,3.683,.166),'aluminium',.042)
box((0,0,1.612),(5.24,2.703,.184),'pressBlue',.053)
box((0,0,1.728),(4.758,2.149,.048),'zinc')
for s in (-1,1):
    for j in range(9):
        if j==4:continue
        box(((j-4)*.726,s*2.181,1.191),(.375,.076,.129),'graphite')
        bolt(((j-4)*.726,s*2.244,1.192),(0,s,0),.046)
    box((0,s*3.354,.631),(8.887,.198,.473),'graphite')
    for v in range(7):box(((v-3)*1.077,s*3.472,.649),(.871,.087,.216),'yellow' if v%2 else 'iron')
    scrap_chute(s)
    # Bolster clamps, keys, hardened reference posts and Belleville washer stacks.
    for k in (-1,1):
        for u in (1.647,2.366,3.034):
            x=k*u
            box((x,s*1.883,1.414),(.224,.492,.132),'iron')
            rod((x,s*1.929,1.476),(x,s*1.929,1.548),.085,'satin',8)
            rod((x,s*1.929,1.547),(x,s*1.929,1.606),.061,'graphite',6)
        x=k*2.339
        y=s*1.309
        box((x,y,1.571),(.348,.347,.114),'die')
        rod((x,y,1.613),(x,y,2.136),.069,'chrome',12)
        rod((x,y,1.626),(x,y,1.748),.113,'iron',12)
        for j in range(5):rod((x,y,1.747+j*.038),(x,y,1.77+j*.038),.109,'red',10)
        # Side-mounted die clamps and two locking dogs stay outside the moving blank.
        for u in (.598,1.553):
            box((k*u,s*1.438,1.569),(.193,.388,.108),'titanium')
            rod((k*u,s*1.515,1.619),(k*u,s*1.515,1.706),.066,'chrome',8)
            box((k*u,s*1.571,1.727),(.115,.201,.051),'safety')
    for j in range(11):
        x=(j-5)*.376
        box((x,s*1.357,1.613),(.227,.025,.069),'iron')
        rod((x,s*1.369,1.613),(x,s*1.409,1.613),.027,'satin',6)
    for q in (1.313,1.566):
        rod((-2.432,s*q,1.49),(2.432,s*q,1.49),.023,'blue' if q<1.4 else 'red',7)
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
            a=y+s*(.25+j*.121)
            pipe([(x+k*.401,a,1.21),(x+k*.825,a,1.61),(x+k*.835,a,5.73),(x+k*.453,a,6.423)],.056,'satin' if j>0 else 'blue')
        for z in (1.831,3.379,5.443):box((x+k*.779,y+s*.25,z),(.269,.439,.123),'iron')
        for j in (-1,1):
            box((x+j*.512,y+s*.785,4.174),(.073,.097,4.767),'zinc')
            for z in (2.19,3.615,5.896):box((x+j*.514,y+s*.842,z),(.137,.072,.084),'iron')
        for z in (3.561,3.974):
            rod((x,y+s*.847,z),(x,y+s*.955,z),.164,'iron',14)
            rod((x,y+s*.949,z),(x,y+s*.972,z),.132,'white',14)
            beam((x,y+s*.979,z),(x+k*.076,y+s*.979,z+.065),.017,.019,'ruby')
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
        box((x,s*1.392,9.31),(1.11,1.711,.231),'pressBlue')
        box((x,s*1.379,10.253),(.429,.526,.197),'pressFace')
        rod((x,s*2.169,9.721),(x,s*2.256,9.721),.337,'pressFace',14)
        pipe([(x,s*.452,9.771),(x+(.726 if x>0 else -.726),s*.452,9.771),
              (x+(.913 if x>0 else -.913),s*.786,9.771),(x+(.913 if x>0 else -.913),s*2.521,9.771),
              (x+(.913 if x>0 else -.913),s*2.521,10.113)],.074,'blue',8)
    for j in range(3):
        y=s*(2.517+.315*j)
        pipe([(-4.213,y,9.219),(-4.213,y,9.872),(-3.947,y,10.117),(3.93,y,10.117),(4.125,y,9.903),(4.125,y,9.243)],.079,['blue','red','aluminium'][j])
    for x in (-3.49,-2.579,2.579,3.49):
        rod((x,s*1.712,9.895),(x,s*2.523,9.895),.07,'satin',8)
        rod((x,s*2.518,9.854),(x,s*2.518,10.124),.072,'satin',8)
        for y in (1.917,2.063):rod((x,s*y,9.895),(x,s*(y+.048),9.895),.113,'iron',8)
    for x in (-3.723,0,3.723):
        box((x,s*2.822,9.615),(.129,.122,.862),'iron')
        box((x,s*2.822,10.016),(.131,.973,.085),'iron')
for j in range(28):
    z=.36+j*.324
    rod((-4.781,1.391,z),(-4.781,2.536,z),.035,'yellow')
for y in (1.39,2.54):rod((-4.782,y,0),(-4.782,y,9.996),.053,'yellow')
for z in (2.49,3.653,4.816,5.979,7.142,8.305):
    pipe([(-4.784-.719*sin(k*pi/8),1.964+.574*cos(k*pi/8),z) for k in range(9)],.036,'yellow',6)
for k in (2,4,6):box((-4.784-.719*sin(k*pi/8),1.964+.574*cos(k*pi/8),5.397),(.039,.043,5.847),'safety')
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
        # At full raise, keep the rod below the crown's upper deck.
        lathe((x,y,1.881),(0,0,1),[(0,.539),(.146,.535),(.181,.401),(.292,.371),(3.064,.371)],'chrome',20)
        rod((x,y,2.327),(x,y,2.409),.382,'copper',20)
        rivet_ring((x,y,2.026),(0,0,1),.445,8,.04)
        x=k*3.077;y=s*1.716
        for z in (.872,1.626):collar((x,y,z),(0,0,1),.283,.264,.156,'iron',16)
        # Guide bushes share the bed's fixed pin centres and admit each post on closure.
        collar((k*2.339,s*1.309,.167),(0,0,1),.15,.126,.08,'satin',12)
        box((k*2.155,s*1.729,1.287),(.386,.107,.657),'pressBlue')
        for z in (1.073,1.509):
            rod((k*2.155,s*1.779,z),(k*2.155,s*1.821,z),.066,'zinc',6)
        pipe([(k*2.155,s*1.743,1.643),(k*2.155,s*1.758,1.795),(k*2.508,s*1.734,1.811),
              (k*2.684,s*1.586,1.798),(k*2.69,s*1.429,1.798)],.043,'graphite',7)
    for j in range(9):
        x=(j-4)*.478
        box((x,s*1.161,.118),(.204,.029,.074),'iron')
        rod((x,s*1.171,.118),(x,s*1.202,.118),.033,'chrome',7)
    for j in range(13):
        x=(j-6)*.38
        box((x,s*1.468,.35),(.133,.029,.133),'die')
        rod((x,s*1.481,.35),(x,s*1.524,.35),.044,'graphite',6)
group('PressSlide')
box((0,0,.017),(4.65,1.992,.034),'aluminium',.027)
group('SteelBlank')
# Formed floor pan with centre beads, a wheelhouse rebate and recessed seats.
def pan(x,y):
    h=.018+.119*(abs(y)/1.028)**7+.048*(abs(x)/2.233)**6
    h+=.102*math.exp(-((y/.208)**2))
    for p in (-1.078,1.078):h+=.067*math.exp(-((x-p)/.187)**2)
    # The drawn beads also appear on the negative tool. Keep five millimetres of insert clearance.
    if .116<abs(x)<.886:
        h+=.02*math.sin((abs(x)-.116)*pi/.77)**.33*sum(math.exp(-((abs(y)-q)/.048)**2) for q in (.349,.513,.677))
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
            # A narrow specular strip sits on the drawn bead. It follows the tessellated pan.
            surf([[(x,y+v,z-.003) for v in (-.011,.011)] for x,y,z in path],'aluminium',False,False,True,j>0)
    for j in range(15):
        x=(j-7)*.281
        y=s*(pw(x)-.062)
        flat([(x+.024*cos(k*pi/4),y+.024*sin(k*pi/4)) for k in range(8)],pan(x,y)+.003,'die')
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
        if k%3==1:
            box((x,s*1.236,1.741),(.254,.201,.109),'die')
            rod((x,s*1.171,1.771),(x,s*1.171,1.908),.091,'zinc',9)
            rod((x,s*1.171,1.901),(x,s*1.171,1.945),.057,'iron',6)
    # Geared drive with a ventilated reduction housing, chain guard and pull-cord.
    box((0,s*1.332,1.249),(9.723,.192,.197),'pressFace')
    box((0,s*1.441,1.269),(9.643,.052,.032),'safety')
    box((-3.294,s*1.253,1.099),(.947,.576,.693),'pressBlue')
    rod((-3.293,s*1.518,1.128),(-3.293,s*1.858,1.128),.244,'iron',12)
    for j in range(4):
        y=s*(1.566+j*.072)
        rod((-3.293,y,1.128),(-3.293,y+s*.031,1.128),.26,'satin',10)
    rod((-3.293,s*1.845,1.128),(-3.293,s*1.94,1.128),.191,'pressFace',12)
    box((-3.294,s*1.336,.86),(.392,.504,.207),'iron')
    rod((-4.694,s*1.468,1.002),(4.694,s*1.468,1.002),.019,'red',6)
    for x in (-4.694,0,4.694):
        box((x,s*1.397,1.004),(.121,.269,.115),'yellow')
for k in range(18):
    x=(k-8.5)*.553
    rod((x,-1.191,1.573),(x,1.19,1.573),.179,'chrome',12)
group('FeedRolls')
# Coil stock and expanding mandrel. Coil axis is Y.
collar((0,0,0),(0,1,0),2.131,1.618,.422,'pressed',48)
for s in (-1,1):
    # Concentric roll seams are a single annulus per layer, preserving the radius without buried faces.
    for i in range(17):
        surf([[(r*cos(a*pi/18),s*1.068,r*sin(a*pi/18)) for a in range(36)]
              for r in (.492+.063*i,.509+.063*i)],'satin',True,False,False,s<0)
    for k in range(4):
        a=pi*k/2+.329
        box((1.347*cos(a),s*1.083,1.347*sin(a)),(.309,.024,.053),'iron',rot=Matrix.Rotation(-a,3,'Y'))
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
    for j in (-1,1):
        z=1.783+j*.217
        rod((-3.514,s*1.767,z),(-3.514,s*2.069,z),.171,'iron',14)
        rod((-3.514,s*2.041,z),(-3.514,s*2.126,z),.096,'satin',9)
    for a in range(6):
        q=2*pi*a/6
        x=.582*cos(q)
        z=2.392+.582*sin(q)
        rod((x,s*2.161,z),(x,s*2.234,z),.047,'titanium',6)
    rod((0,s*2.277,2.392),(0,s*2.386,2.392),.319,'iron',18)
    for j in range(4):
        z=.428+j*.186
        box((0,s*1.927,z),(1.623-j*.149,.089,.067),'iron')
    # Outboard brake cylinder and pressure line, clear of the rotating coil.
    box((1.328,s*1.714,.395),(.81,.546,.268),'iron')
    beam((1.369,s*1.738,.457),(.377,s*1.741,2.112),.217,.197,'pressFace')
    pipe([(1.445,s*1.802,.443),(1.507,s*2.09,.663),(.806,s*2.136,1.816),
          (.553,s*2.153,2.098)],.038,'black',7)
    for h in (.478,1.028,1.559):
        box((-4.324,s*1.659,h),(.261,.473,.295),'pressBlue')
        rod((-4.324,s*1.884,h),(-4.324,s*1.94,h),.067,'zinc',6)
rod((0,-2.396,2.392),(0,2.396,2.392),.395,'chrome',24)
rod((-3.514,-1.381,1.561),(-3.514,1.381,1.561),.191,'aluminium',20)
rod((-3.514,-1.381,1.992),(-3.514,1.381,1.992),.191,'satin',20)
# The strip leaves the reel tangentially, wraps under the top pinch roll and reaches the shear flat.
reel_r=1.623
pinch_r=.209
leave=atan2(.4,3.514)+pi-math.acos((reel_r+pinch_r)/math.hypot(3.514,.4))
profile=[]
for j in range(9):
    a=pi*.5+(leave-pi*.5)*j/8
    profile.append((reel_r*cos(a),2.392+reel_r*sin(a)))
for j in range(7):
    a=leave+(pi*.5-leave)*j/6
    profile.append((-3.514-pinch_r*cos(a),1.992-pinch_r*sin(a)))
profile.append((-4.663,1.783))
surf([[(x,s*1.006,z) for x,z in profile] for s in (-1,1)],'aluminium',False,False,True,True)
for s in (-1,1):surf([[(x,s*1.006,z),(x,s*1.006,z-.011)] for x,z in profile],'satin',False,False,True,s>0)
# Cut-to-length shear just beyond the pinch rolls. The continuous strip exits over the feed table.
for s in (-1,1):
    box((-4.359,s*1.552,1.129),(.447,.329,2.258),'pressFace')
    box((-4.374,s*1.553,.119),(.703,.491,.231),'iron')
    rod((-4.356,s*1.478,2.166),(-4.356,s*1.478,2.881),.147,'iron',10)
    rod((-4.356,s*1.478,2.88),(-4.356,s*1.478,3.021),.11,'chrome',10)
    box((-4.344,s*1.359,2.139),(.51,.134,.491),'die')
    for x,w in ((-4.025,.263),(-4.601,.143)):
        box((x,s*1.072,1.718),(w,.064,.267),'yellow')
box((-4.342,0,2.576),(.513,3.411,.328),'pressBlue')
# The fixed anvil is relieved behind the guillotine. The blade can pass it by 7 mm.
box((-4.243,0,1.672),(.166,2.719,.172),'die')
box((-4.863,0,1.759),(.402,2.009,.022),'aluminium')
group('Decoiler')
# Local Z is the servo travel, 0 … -.062 m relative to the decoiler datum.
box((-4.342,0,2.139),(.339,2.571,.536),'paint')
box((-4.395,0,1.859),(.132,2.358,.092),'die')
for s in (-1,1):rod((-4.342,s*1.048,2.368),(-4.342,s*1.048,2.542),.071,'chrome',10)
for j in range(9):
    y=(j-4)*.273
    rod((-4.501,y,2.082),(-4.556,y,2.082),.039,'iron',6)
    box((-4.516,y,2.299),(.031,.087,.143),'graphite',rot=Matrix.Rotation(-.53,3,'X'))
group('CoilKnife')
box((0,0,.108),(5.141,2.56,.215),'iron')
for x in (-2.436,2.436):
    for s in (-1,1):
        pilaster(x,1.224*s,.12,1.923,.134)
        box((x,s*1.219,2.053),(.206,.197,.095),'safety')
for j in range(24):
    z=.246+.0585*j
    box((0,0,z),(4.682,2.018,.047),'satin' if j%2 else 'aluminium')
for s in (-1,1):
    box((s*1.521,0,1.638),(.08,2.023,.051),'iron')
    for q in (-1,1):
        box((s*1.521,q*1.022,.924),(.08,.022,1.445),'iron')
    box((s*1.521,-1.053,1.347),(.16,.044,.103),'safety')
box((0,-1.048,.953),(1.154,.052,.481),'navy')
box((0,-1.079,.952),(1.093,.027,.423),'enamel')
for j in range(23):
    box((-.429+j*.039,-1.096,.953),(.011+.016*(j%4==0),.019,.254),'iron')
group('BlankStack')
export_parts('campus_stamp')
