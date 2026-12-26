# Floor slabs, circulation routes, perimeter safety lines, roof, walls, high-level conveyor.
def plane(x,y,z,w,h,m):
    face([vertex((x+i*w*.5,y+j*h*.5,z)) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],m)
def line(a,b,z,w,m):
    v=Vector(b)-Vector(a)
    u=Vector((-v.y,v.x)).normalized()*w/2
    face([vertex((p.x,p.y,z)) for p in (Vector(a)-u,Vector(b)-u,Vector(b)+u,Vector(a)+u)],m)
def warn(a,b,z=.025):
    d=Vector(b)-Vector(a)
    length=d.length
    u=d.normalized()
    count=int(length/.272)
    if count==0:return
    n=Vector((-u.y,u.x))*.057
    step=d/count
    line(a,b,z,.117,'black')
    for j in range(count):
        p=Vector(a)+j*step
        face([vertex((q.x,q.y,z+.004)) for q in (p-n,p+step*.5-n,p+step+n,p+step*.5+n)],'safety')
box((0,0,-.22),(172.4,78.45,.412),'concrete')
plane(0,0,-.012,172,78,'concrete')
for i in range(-17,18):plane(i*5,0,-.007,.024,78,'epoxy')
for i in range(-7,8):plane(0,i*5,-.007,172,.024,'epoxy')
for x,y,w,h in [(0,26,77,22),(-58,-28,47,19),(1,-28.8,55,17),(55,-27,36,21),(56,27,39,21)]:
    plane(x,y,.001,w,h,'workzone')
    for s in (-1,1):
        plane(x,y+s*h*.5,.009,w,.089,'safety')
        plane(x+s*w*.5,y,.009,.089,h,'safety')
for y in (-6,7.5):
    plane(-2,y,.002,168,3.466,'epoxy')
    for s in (-1,1):
        plane(0,y+s*1.74,.007,169,.079,'yellow')
        plane(0,y+s*4.231,.007,87.2,.062,'yellow')
        for j in range(8):
            x=-35+j*10
            warn((x-4.79,y+s*3.854),(x+4.79,y+s*3.854))
            plane(x,y+s*2.445,.004,9.349,1.737,'concrete')
            for t in (-1,1):plane(x+t*4.782,y+s*2.743,.017,.053,2.173,'safety')
        for i in range(27):plane(-78+6*i,y+s*5.01,.016,2.321,.051,'safety')
    for j in range(4):
        x=47+9*j
        for s in (-1,1):line((x,y+s*.484),(x+.575,y),.023,.088,'white')
for x in (-34,-14,6,26):
    plane(x,20,.012,3.998,14.99,'epoxy')
    for s in (-1,1):plane(x+1.99*s,20,.014,.058,14.99,'yellow')
    for j in range(6):
        for s in (-1,1):line((x+.34*s,14+j*2.32),(x,13.6+j*2.32),.024,.07,'safety')
plane(0,-15.333,.014,148,2.463,'aisle')
for y in (-16.59,-14.069):
    plane(0,y,.016,148,.095,'yellow')
for x in (-67,-43,-21,0,22,44,66):
    plane(x,-15.33,.022,2.769,2.42,'concrete')
    for i in range(7):plane(x-1.14+i*.38,-15.33,.026,.182,2.141,'wall')
for j in range(11):plane(-78+j*14.8,.83,.014,6.224,.078,'yellow')
for x in (-83.553,83.553):plane(x,0,.016,.094,75.055,'yellow')
for x in (-68,-51,-34,-17,0,17,34,51,68):
    for i in range(3):line((x+.812*i,.193),(x+.812*i+.45,.834),.021,.061,'yellow')
group('Floor')
# Four bay roof modules on a regular truss grid. Kept separate from the ceiling luminaires.
for y in (-36.5,0,36.5):
    box((0,y,13.44),(171,.363,.571),'iron')
    box((0,y,13.719),(171,.639,.09),'satin')
for i in range(13):
    x=(i-6)*14
    for z in (12.104,13.515):box((x,0,z),(.172,76,.177),'white')
    for j in range(26):
        a=-37+j*2.836
        beam((x,a,12.103 if j%2 else 13.514),(x,a+2.836,13.514 if j%2 else 12.103),.115,.103,'fog')
for j in range(8): box((0,-32.113+j*9.213,13.73),(171,.191,.21),'white')
for j in range(7):
    for i in range(12):
        box((-77+i*14,-29.226+9.7*j,11.87),(8.947,.264,.087),'ice')
for j in range(9):
    box((0,-34.36+j*8.59,14.207),(171,6.737,.227),'wall')
    if j!=8:box((0,-30.066+j*8.59,14.247),(171,1.818,.113),'laminated')
group('Roof')
# Far wall. Can be lifted away as a whole.
box((0,38.672,7.059),(172,.227,14.116),'wall')
for z in (1.742,10.32):
    box((0,38.523,z),(171.915,.086,.432),'orange')
box((0,38.506,7.981),(171.953,.087,2.638),'sky')
box((0,38.393,8.036),(171.953,.089,2.283),'fog')
for i in range(45):
    x=-85.213+i*3.874
    box((x,38.311,6.964),(.098,.145,13.928),'white')
    if i%4==0:box((x,38.172,6.965),(.208,.307,13.93),'white')
for x in (-73.8,-44.4,44.4,73.8):
    box((x,38.169,2.801),(7.423,.22,5.602),'dark')
    box((x,38.012,2.729),(6.973,.108,5.454),'satin')
    for j in range(13):box((x,37.953,.283+j*.404),(6.963,.031,.034),'iron')
    for s in (-1,1):
        box((x+s*3.67,37.943,1.35),(.187,.325,2.7),'safety')
        for j in range(5):box((x+s*3.67,37.91,.286+j*.511),(.192,.351,.219),'dark')
for x in (-85.86,85.86):
    box((x,0,1.472),(.256,77.165,2.942),'wall')
    box((x,0,2.663),(.27,77.165,.209),'orange')
    for i in range(7):
        box((x,-36+i*12,6.92),(.32,.337,13.84),'white')
    box((x,0,13.417),(.335,76.947,.374),'white')
group('Walls')
# Safety handrail, length 4 metres. Small custom kit for line-side presentation.
for x in (-1.974,0,1.974):
    box((x,0,.512),(.044,.044,1.023),'yellow')
    box((x,0,.028),(.134,.105,.055),'dark')
for z in (.55,1.034):box((0,0,z),(4.009,.045,.043),'yellow')
group('Rail')
# Three skid runners and a slatted deck keep the returnable bins on the floor.
for x in (-.932,0,.932):box((x,0,.044),(.231,1.557,.088),'timber')
for k in range(7):box((0,-.682+.227*k,.106),(2.165,.19,.036),'timber')
for s in (-1,1):
    box((0,s*.64,.677),(2.116,.088,1.107),'blue')
    box((0,s*.64,1.247),(2.136,.134,.065),'satin')
for j in range(4):
    x=-.803+j*.531
    box((x,0,.713),(.476,1.223,1.086),'cobalt')
    box((x,0,1.27),(.433,1.078,.047),'cell')
group('Crate')
for s in (-1,1):
    for x in (-1.016,1.016,-.503,0,.503):
        box((x,s*.693,.702),(.042,.038,1.089),'blue')
    for j in range(4):
        x=-.803+j*.531
        for u in (-1,1):
            box((x+.182*u,s*.689,.682),(.026,.027,.975),'cobalt')
        box((x,s*.699,1.016),(.218,.013,.103),'white')
        for k in range(7):
            box((x-.081+.024*k,s*.707,1.017),(.006+k%3*.003,.005,.07),'graphite')
        box((x,s*.674,1.298),(.106,.093,.042),'yellow')
        for u in (-1,1):box((x+u*.186,.052*s,1.296),(.016,.801,.011),'blue')
    for y in (-.64,.64):
        box((s*1.06,y,.688),(.053,.092,1.125),'iron')
    for z in (.198,.684,1.202):box((1.071*s,0,z),(.041,1.374,.048),'blue')
group('D_Crate')
# Overhead power busway, door return chain, and cross-bay roller transfers
for y in (-6,7.5):
    for s in (-1,1):
        box((0,y+2.194*s,5.864),(82.714,.152,.209),'dark')
        box((0,y+2.194*s,5.709),(82.714,.124,.093),'yellow')
    for i in range(9):
        x=-40+i*10
        box((x,y,5.871),(.166,6.063,.181),'iron')
        for s in (-1,1):
            box((x,y+s*2.737,2.861),(.113,.131,5.718),'dark')
    box((-7.296,y+.35,6.055),(67.872,.118,.151),'dark')
    box((-7.296,y-.35,6.055),(67.872,.118,.151),'dark')
    for i in range(40):box((-39.675+i*1.677,y,6.049),(.057,.7,.061),'satin')
for x in (-29,16.5):
    for s in (-1,1):
        box((x+s*.797,2.784,7.271),(.139,40.042,.206),'dark')
        box((x+s*.797,2.784,7.372),(.154,40.042,.042),'yellow')
    for j in range(65):
        y=-16.919+j*.614
        rod((x-.747,y,7.268),(x+.747,y,7.268),.062,'satin',8)
    for y in (-17.08,.466,22.664):
        box((x,y,7.066),(2.376,.141,.181),'dark')
        for s in (-1,1):box((x+s*1.078,y,3.502),(.159,.148,7.003),'dark')
for x in (-5.55,-4.38):
    box((x,3.11,8.72),(.462,44.639,.579),'orange')
    box((x,3.11,8.431),(.595,44.639,.081),'robot')
    for y in (-18.904,24.961):
        box((x,y,4.243),(.229,.248,8.486),'navy')
for y in (16.77,-11.673):
    box((0,y,8.157),(86.231,.199,.3),'iron')
    for x in (-42.885,-21.453,0,21.429,42.865):
        box((x,y,3.991),(.155,.184,7.982),'iron')
for j in range(7):
    x=-38.864+9.894*j
    for y in (-6,7.5):
        box((x,y,6.276),(5.69,.63,.048),'iron')
group('Overhead')
# Drive shaft and tension tracks for AS/RS.
for i in range(3):
    y=-33.251+i*4.648
    for z in (.093,8.485):box((-59.944,y,z),(39.741,.15,.186),'iron')
    box((-59.944,y,.182),(39.741,.134,.071),'safety')
group('Tracks')
# Ceiling steel columns and pendant strip lights
for x in (-69,-41,-21,0,21,41,69):
    for y in (-19.235,19.598):
        box((x,y,6.574),(.232,.268,13.148),'white')
        box((x,y,.966),(.281,.306,1.932),'safety')
        for i in range(4):box((x,y,.208+i*.429),(.296,.317,.18),'dark')
group('Pillars')
export_parts('structure')
