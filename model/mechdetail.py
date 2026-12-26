# Component-local details keep the dress pack, encoders and couplings on the relevant link.
def ring_joint(c,r,depth):
    for s in (-1,1):
        d=(0,s,0)
        p=(c[0],s*(depth+.028),c[1])
        turned(p,d,.008,r*.45,r*.367,'titanium',36)
        rivet_ring((p[0],p[1]+s*.004,p[2]),d,r*.391,8,r*.038)
        rod(p,(c[0],p[1]+s*.006,c[1]),r*.298,'nickel',30)
        rod((c[0],p[1]+s*.005,c[1]),(c[0],p[1]+s*.007,c[1]),r*.19,'titanium',28)
        bolt((c[0],p[1]+s*.007,c[1]),d,r*.092)
        box((c[0]+r*.018,s*(depth+.023),c[1]+r*.594),(.073*r,.004,.19*r),'caution')
def tag(x,y,z,w,h):
    s=1 if y>0 else -1
    box((x,y,z),(w,.004,h),'white')
    box((x,y+.003*s,z+.323*h),(w*.91,.002,h*.27),'graphite')
    for j in range(5):box((x-(j%3)*w*.038,y+.003*s,z+h*(.076-j*.102)),(w*(.84-.076*(j%3)),.002,.004),'iron')
def plug(p,q,s,r=.022):
    a=Vector(p)
    b=Vector(q)
    v=(b-a).normalized()
    rod(a,b,r,'nickel',18)
    rod(a+(b-a)*.386,a+(b-a)*.646,r*1.076,s,16)
    rod(a+(b-a)*.707,a+(b-a)*.907,r*1.02,'titanium',6)
    rod(b-v*.002,b+v*.005,r*.89,'rubber',12)
ring_joint((0,.676),.204,.228)
rivet_ring((0,0,.181),(0,0,1),.291,16,.014)
for z,r in ((.285,.267),(.326,.27),(.412,.286)):
    collar((0,0,z),(0,0,1),.009,r+.003,r-.006,'titanium',32)
# Encoder at the back of the pedestal motor.
rod((-.362,0,.543),(-.388,0,.543),.108,'titanium',24)
rivet_ring((-.388,0,.543),(-1,0,0),.088,8,.012)
for k in range(10):
    a=k*2*pi/10
    beam((-.282,.143*cos(a),.543+.143*sin(a)),(-.345,.135*cos(a),.543+.135*sin(a)),.018,.013,'graphite')
box((-.327,0,.256),(.121,.32,.149),'titanium',.024,0)
for j in range(4):
    y=(j-1.5)*.067
    plug((-.369,y,.267),(-.41,y,.267),'blue' if j%2 else 'caution')
    pipe(bez((-.41,y,.267),(-.543,y,.235),(-.493,y,.087),(-.622,y,.029)),.014,'gasket')
for x in (-.303,.303):
    for y in (-.283,.283):
        collar((x,y,.117),(0,0,1),.008,.045,.035,'titanium',12)
        bolt((x,y,.142),(0,0,1),.018)
group('D_RobotBase')

ring_joint((0,1.22),.17,.17)
# Chrome counterbalance ram, hydraulic connection and flexible protective sleeves.
collar((-.218,0,.704),(-.071,0,1),.037,.065,.037,'titanium',20)
collar((-.222,0,.733),(-.071,0,1),.013,.055,.036,'nickel',20)
for z in (.281,.302,.517,.663):
    collar((-.18-.071*(z-.19),0,z),(-.071,0,1),.013,.093 if z<.4 else .081,.06,'robot',18)
pipe(bez((-.198,-.069,.277),(-.378,-.138,.359),(-.265,-.101,.621),(-.211,-.065,.648)),.014,'carbon')
for s in (-1,1):
    tag(-.012,.155*s,.704,.091,.133)
    for z in (.29,.876,1.022):
        for x in (-.095,.088):
            bolt((x,s*.133,z),(0,s,0),.011)
    box((-.151,s*.104,.986),(.037,.067,.149),'robot',.01)
    plug((-.171,s*.097,.981),(-.202,s*.097,.981),'caution',.014)
    for j in range(3):
        box((.001,.14*s,.445+j*.044),(.112,.015,.016),'robot')
ribbed(bez((-.24,.09,.343),(-.451,.084,.138),(-.463,.106,1.174),(-.211,.086,1.273)),.026,'rubber','carbon')
pipe(bez((-.212,.086,1.273),(-.14,.092,1.371),(-.091,.069,1.441),(.032,.07,1.361)),.025,'rubber')
pipe(bez((-.22,.114,.314),(-.492,.126,.106),(-.481,.151,1.269),(-.193,.11,1.306)),.009,'blue')
for z,xx in [(.419,-.37),(.728,-.391),(1.04,-.339)]:
    beam((-.15,.089,z),(xx,.089,z),.044,.035,'carbon')
    box((xx,.093,z),(.086,.119,.041),'titanium',.01)
    bolt((xx,.152,z),(0,1,0),.01)
group('D_RobotLink')

ring_joint((1.101,0),.095,.096)
collar((.352,0,0),(1,0,0),.02,.121,.113,'robot',32)
for x,r in ((.319,.122),(.797,.096),(.963,.086)):
    turned((x,0,0),(1,0,0),.009,r+.004,r-.011,'nickel',40)
for s in (-1,1):
    box((.222,s*.129,.043),(.199,.014,.084),'graphite',.012,1)
    lettering('EV   04',lambda u,v,t:(.222-u*s,s*(.137+t),.052+v),.127,.029,'white')
    for k in range(5):
        box((.222+(.049-.015*k)*s,s*.137,.021),(.011,.002,.005),'caution')
    for x in (.102,.327):
        for z in (-.031,.114):
            bolt((x,s*.129,z),(0,s,0),.013)
    # Paired power and position cables. Restrained between the elbow and wrist.
    p=bez((-.12,.018*s,.179),(-.089,.092*s,.308),(.155,.108*s,.253),(.41,.081*s,.195))
    p+=bez(p[-1],(.662,.059*s,.157),(.915,.047*s,.177),(1.041,.042*s,.062))[1:]
    pipe(p,.011,'rubber' if s<0 else 'blue',10)
    plug((-.113,s*.018,.163),(-.113,s*.037,.205),'titanium',.017)
    rod((1.041,.042*s,.062),(1.068,.043*s,.057),.015,'gasket',16)
    for i in (11,18,26,30):
        a,b=p[i],p[i+1]
        rod(a,a+(b-a)*.57,.016,'titanium',9)
    plug((1.014,s*.043,.112),(1.062,s*.043,.074),'caution',.016)
for x,z in ((.157,.213),(.503,.17),(.82,.141)):
    box((x,0,z),(.041,.19,.027),'titanium',.009)
    box((x,0,z-.042),(.036,.026,.069),'carbon')
    for s in (-1,1):bolt((x,.069*s,z+.014),(0,0,1),.009)
# Wrist motor inspection cover and cooling ribs on the cast arm.
for i in range(6):
    x=.361+.029*i
    box((x,0,.17),(.012,.101,.008),'iron',.004)
for s in (-1,1):
    for z in (-.015,.015):
        beam((.424,s*.111,z),(.691,s*.099,z),.006,.007,'robot')
for j in range(8):
    a=j*pi/4
    rod((-.129,.075*cos(a),.099+.075*sin(a)),(-.176,.075*cos(a),.099+.075*sin(a)),.01,'nickel',8)
rod((-.159,0,.099),(-.184,0,.099),.069,'titanium',18)
group('D_RobotFore')

collar((.168,0,0),(1,0,0),.015,.093,.072,'titanium')
rivet_ring((.38,0,0),(1,0,0),.079,10,.01)
rod((.377,0,0),(.41,0,0),.079,'satin',16)
box((.439,0,0),(.058,.224,.055),'titanium',.01)
for s in (-1,1):
    pipe(bez((.124,s*.071,.038),(.212,s*.182,.115),(.33,s*.152,.072),(.398,s*.091,.031)),.007,'blue')
    plug((.381,.092*s,.061),(.401,.092*s,.03),'safety',.012)
    rod((.513,s*.059,0),(.56,s*.059,0),.027,'black',12)
    for j in range(3):
        collar((.552+j*.007,s*.077,0),(1,0,0),.005,.036,.016,'rubber',12)
    bolt((.445,s*.112,0),(0,s,0),.015)
group('D_RobotTool')
export_parts('mech_detail')
