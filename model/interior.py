# Seat track, layered cushions, perforated backing, side controls and stitching.
for x in (-.796,.031):
    for s in (-1,1):
        y=.437*s
        for v in (-1,1):
            p=y+v*.186
            box((x+.054,p,.356),(.569,.044,.052),'titanium',.009)
            box((x+.044,p,.368),(.488,.054,.036),'nickel',.008)
            for dx in (-.19,.312):
                bolt((x+dx,p,.384),(0,0,1),.012)
            pipe(bez((x-.09,p,.569),(x+.081,p,.572),(x+.317,p,.566),(x+.346,p,.494)),.0048,'fabric')
            # Raised lumbar bolster contours.
            pipe(bez((x+.039,p,.592),(x+.074,p,.678),(x-.074,p,.991),(x-.053,p,1.08)),.017,'fabric')
            pipe(bez((x+.046,p-.007*v,.592),(x+.081,p-.007*v,.678),(x-.067,p-.007*v,.991),(x-.046,p-.007*v,1.08)),.012,'leather')
            rod((x-.212,y+v*.086,1.076),(x-.234,y+v*.086,1.18),.009,'nickel',9)
        for i in range(6):
            z=.663+i*.065
            xx=x-.015-.182*(z-.838)
            pipe([(xx-.003,y-.17,z+.015),(xx+.009,y-.093,z),(xx+.009,y+.092,z),(xx-.003,y+.17,z+.015)],.0031,'fabric',5)
            box((x+.01+i*.053,y,.55),(.0028,.326,.002),'fabric')
        box((x+.082,y+.253*s,.418),(.328,.038,.084),'armrest',.016,1)
        rod((x+.022,y+.265*s,.416),(x+.022,y+.281*s,.416),.024,'iron',16)
        box((x+.136,y+.279*s,.416),(.103,.014,.023),'titanium',.009,1)
        box((x+.136,y+.287*s,.422),(.083,.006,.005),'satin')
        pipe([(x-.148,y-.114,1.198),(x-.15,y-.099,1.262),(x-.141,y+.099,1.262),(x-.148,y+.114,1.198)],.003,'fabric')
        # Dark seat back and map pocket.
        box((x-.241,y,.828),(.032,.456,.514),'armrest',.041,0,Matrix.Rotation(-.18,3,'Y'))
        box((x-.226,y,.714),(.056,.355,.196),'fabric',.018,0,Matrix.Rotation(-.18,3,'Y'))
        box((x-.261,y,.805),(.011,.331,.009),'seam')
group('D_Seats')
# Instrument panel, two-zone outlets, display traces, steering buttons, cupholders.
for s in (-1,1):
    for p in (.294,.686):
        y=s*p
        box((.702,y,.789),(.039,.181,.071),'carbon',.017,0)
        for i in range(4):box((.679,y,.767+i*.015),(.011,.159,.005),'titanium')
        box((.671,y,.793),(.007,.036,.013),'nickel')
    box((.758,s*.487,.834),(.042,.552,.007),'statusBlue')
    pipe(bez((.743,.192*s,.903),(.724,.353*s,.935),(.736,.628*s,.928),(.767,.769*s,.878)),.004,'fabric')
    for j in range(3):
        box((.48,.405+s*(.077+.016*j),.894),(.017,.013,.029),'titanium',.004,0)
    for j in range(11):
        x=-.977+j*.151
        box((x,s*.459,.338),(.032,.135,.039),'rubber',.008)
    pipe(bez((.641,s*.501,.338),(.777,s*.524,.424),(.719,s*.602,.591),(.844,s*.623,.745)),.01,'gasket')
    rod((.824,.624*s,.661),(.833,.622*s,.726),.026,'caution',8)
    # Curved instrument bars inside the binnacle.
    for j in range(13):
        a=pi*(.15+.7*j/12)
        box((.63,.397+s*.072+.044*cos(a),.889+.054*sin(a)),(.009,.008,.009),'green' if j<9 else 'statusBlue')
for j in range(7):
    box((.671,-.143+j*.043,.818),(.009,.018,.009),'led' if j==3 else 'blue')
    box((.675,.075,.86+j*.009),(.006,.114,.003),'fog' if j%2 else 'cell')
box((.47,.407,.884),(.019,.071,.08),'gasket',.013,0)
for s in (-1,1):beam((.458,.407+s*.017,.867),(.458,.407,.907),.005,.007,'aluminium')
for x in (.061,.208):
    collar((x,0,.639),(0,0,1),.013,.065,.051,'titanium',24)
    rod((x,0,.635),(x,0,.639),.052,'rubber',20)
box((-.154,0,.639),(.22,.222,.103),'leather',.043)
box((.404,0,.645),(.191,.17,.019),'carbon',.016)
for i in range(3):
    box((.346+.046*i,.015,.657),(.034,.097,.016),'titanium',.006)
    box((.346+.046*i,.037,.666),(.014,.037,.004),'led')
group('D_Cockpit')
export_parts('interior')
