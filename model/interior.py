# Aligned accent piping follows the same bolsters as the always-on seat shell.
for x in (-.796,.031):
    for s in (-1,1):
        y=.437*s
        for v in (-1,1):
            p=y+v*.186
            box((x+.054,p,.356),(.569,.044,.052),'titanium',.009)
            box((x+.044,p,.368),(.488,.054,.036),'nickel',.008)
            for dx in (-.19,.312):
                bolt((x+dx,p,.384),(0,0,1),.012)
            for sections,back in ((back_sections[1:-1],True),(base_sections[1:-1],False)):
                for idx,m,r in ((2,'piping',.0023),(3,'leather',.0013),(6,'fabric',.002)):
                    ps=[upholstery_point(x,y,t,idx,v,back,.0009) for t in sections]
                    pipe(ps,r,m,5)
            pipe([head_section(x,y,t,.93*v,.0009) for t in head_sections],.0017,'fabric',5)
            rod((x-.179,y+v*.077,1.111),(x-.179,y+v*.077,1.123),.014,'graphite',12)
            # Seatbelt guide under each shoulder.
            box((x-.184,y+.24*v,.976),(.094,.018,.045),'graphite',.011,1)
        # Fine transverse insert seams, offset from the actual rolled face.
        for sections,back in ((back_sections,True),(base_sections,False)):
            for a,b in zip(sections[2:-3],sections[3:-2]):
                for t in (.31,.81):
                    strip=tuple(m*(1-t)+n*t for m,n in zip(a,b))
                    pipe([upholstery_point(x,y,strip,abs(i),1 if i>=0 else -1,back,.0001)
                          for i in (-2,-1,0,1,2)],.00135,'piping',4)
        box((x+.082,y+.253*s,.425),(.33,.038,.077),'backing',.029,1)
        rod((x+.022,y+.265*s,.425),(x+.022,y+.281*s,.425),.023,'iron',16)
        rod((x+.022,y+.281*s,.425),(x+.022,y+.284*s,.425),.018,'nickel',16)
        box((x+.136,y+.276*s,.425),(.103,.014,.025),'titanium',.009,1)
        box((x+.136,y+.284*s,.431),(.083,.006,.006),'satin')
        # Elastic storage pocket fitted to the back of the two front seats.
        if x>0:
            rows=[]
            for z,xp,w,sag in [(.566,-.177,.132,0),(.611,-.193,.172,.023),
                               (.73,-.219,.183,.026),(.799,-.234,.187,.017),(.812,-.237,.185,.021)]:
                rows.append([(x+xp+.024*t*t-sag*(1-t*t),y+w*t,z-.017*(1-t*t)) for t in (-1,-.7,-.4,0,.4,.7,1)])
            surf(rows,'backing',False,False,True,True)
            pipe(rows[-1],.004,'fabric',6)
group('D_Seats')
# Instrument panel, two-zone outlets, display traces, steering buttons, cupholders.
for s in (-1,1):
    for p in (.294,.686):
        y=s*p
        box((.704,y,.783),(.085,.181,.065),'carbon',.017,0)
        for i in range(4):box((.659,y,.761+i*.015),(.011,.159,.005),'titanium')
        box((.651,y,.788),(.007,.036,.013),'nickel')
    pipe([(.719+.033*u*u,s*u*.817,.847-.023*u*u) for u in (.24,.42,.59,.76,.91,1)],.003,'statusBlue')
    pipe([(.729+.034*u*u,s*u*.825,.903-.026*u*u) for u in (.239,.42,.59,.76,.91,1)],.0037,'fabric')
    # A narrow metal accent in the centre stack, then edge piping on the tunnel.
    pipe([(.691,s*.112,.77),(.658,s*.112,.769),(.527,s*.112,.638),(.493,s*.112,.617),
          (-.155,s*.112,.617)],.004,'nickel')
    for j in range(6):
        box((.443-j*.016,s*.432,.37),(.007,.377,.004),'rubber')
    for j in range(3):
        box((.48,.405+s*(.077+.016*j),.894),(.017,.013,.029),'titanium',.004,0)
    for j in range(11):
        x=-.977+j*.151
        box((x,s*.459,.338),(.032,.135,.039),'rubber',.008)
    pipe(bez((.641,s*.501,.338),(.777,s*.524,.424),(.719,s*.602,.591),(.844,s*.623,.745)),.01,'gasket')
    rod((.824,.624*s,.661),(.833,.622*s,.726),.026,'caution',8)
    # Thin arc gauges are kept clear of the steering wheel rim.
    yc=.397+s*.076
    arc=lambda a:(.631,yc+.039*cos(a),.906+.038*sin(a))
    pipe([arc(-.32+i*(pi+.64)/24) for i in range(25)],.0022,'navy',5)
    pipe([arc(.424+i*(pi-.105)/20) for i in range(21)],.00185,'green' if s<0 else 'statusBlue',5)
    for j in range(9):
        a=j*pi/8
        beam((.631,yc+.03*cos(a),.906+.029*sin(a)),(.631,yc+.034*cos(a),.906+.033*sin(a)),.0017,.0017,'aluminium')
    lettering('P' if s>0 else 'EV',lambda u,v,t:(.63,yc-u,.906+v),.014 if s>0 else .021,.013,'led')
lettering('0',lambda u,v,t:(.631,.397-u,.92+v),.016,.026,'led')
lettering('km/h',lambda u,v,t:(.631,.397-u,.891+v),.024,.0065,'ice')
# Floating information screen with a drawn route, charge tile and cabin setpoints.
def screen_tag(label,y,z,w,h,m='ice'):
    lettering(label,lambda u,v,t:(.671,y-u,z+v),w,h,m)
box((.677,.062,.907),(.003,.218,.144),'navy',.012,0)
box((.677,-.112,.907),(.003,.11,.144),'graphite',.012,0)
for j in range(5):
    pipe([(.675,.165-.046*j,.839),(.675,.138-.045*j,.91),(.675,.15-.044*j,.966)],.00135,'iron',4)
for j in range(4):
    pipe([(.675,-.043,.85+j*.032),(.675,.08,.842+j*.034),(.675,.167,.86+j*.031)],.00135,'iron',4)
pipe([(.673,.134,.857),(.673,.1,.86),(.673,.081,.905),(.673,.036,.907),(.673,.019,.95),(.673,-.014,.968)],.00235,'statusBlue',6)
rod((.674,.134,.857),(.67,.134,.857),.006,'led',14)
rod((.674,-.014,.968),(.67,-.014,.968),.006,'green',14)
screen_tag('EV  04',-.112,.954,.056,.011)
screen_tag('86%',-.112,.918,.056,.021,'green')
for i in range(12):
    box((.674,-.071-.0074*i,.892),(.002,.005,.013),'green' if i<10 else 'titanium')
screen_tag('READY',-.112,.864,.041,.009)
for s in (-1,1):screen_tag('22.0',.134*s,.808,.036,.012)
for j in range(5):
    box((.675,.068-j*.034,.808),(.003,.017,.009),'led' if j==2 else 'cell',.004,0)
# Heel pads, brushed pedal caps and rubber grip ribs.
for y,w,h in ((.464,.097,.066),(.322,.05,.108)):
    rod((.749,y,.697),(.583,y,.447),.014,'iron',12)
    box((.577,y,.447),(.024,w,h),'nickel',.012,0,Matrix.Rotation(-.34,3,'Y'))
    for i in range(-2,3):
        z=i*h*.152
        box((.564-.34*z,y,.442+z),(.006,w*.82,.005),'rubber')
box((.47,.407,.884),(.019,.071,.08),'gasket',.013,0)
for s in (-1,1):beam((.458,.407+s*.017,.905),(.458,.407,.868),.005,.007,'aluminium')
for s in (-1,1):
    box((.484,.407+s*.099,.887),(.024,.079,.046),'graphite',.014,0)
    box((.469,.407+s*.1,.887),(.009,.061,.037),'iron',.008,0)
    rod((.458,.407+s*.094,.888),(.464,.407+s*.094,.888),.011,'aluminium',16)
    for h in (-1,1):
        box((.463,.406+s*.117,.888+h*.008),(.004,.009,.005),'white')
    rod((.594,.407+s*.042,.851),(.58,.407+s*.188,.911),.011,'graphite',12)
    rod((.58,.407+s*.176,.906),(.578,.407+s*.211,.919),.015,'black',16)
for x in (.061,.208):
    collar((x,0,.639),(0,0,1),.013,.065,.051,'titanium',24)
    rod((x,0,.635),(x,0,.639),.052,'rubber',20)
box((-.154,0,.639),(.22,.222,.103),'nappa',.051,2,None,5)
box((.404,0,.645),(.191,.17,.019),'carbon',.016)
for i in range(3):
    box((.346+.046*i,.015,.657),(.034,.097,.016),'titanium',.006)
    box((.346+.046*i,.037,.666),(.014,.037,.004),'led')
group('D_Cockpit')
export_parts('interior')
