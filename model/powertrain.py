# Aluminium shield: longitudinal beads, captive washers, locating dowels and drain access.
for side in (-1,1):
    for j in range(8):
        x=-1.018+.291*j
        collar((x,.788*side,.181),(0,0,1),.009,.029,.019,'titanium',12)
        bolt((x,.788*side,.188),(0,0,1),.012)
        bolt((x,.788*side,.096),(0,0,-1),.018)
    box((.01,.722*side,.142),(2.216,.029,.02),'aluminium')
    box((side*1.118,0,.147),(.042,1.432,.026),'satin',.009)
    for k in range(5):
        box((0,side*(.105+.136*k),.095),(2.128,.039,.012),'titanium',.005)
    for k in range(6):
        box((-.914+k*.357,.021,.14),(.034,1.458,.007),'titanium')
rod((.712,-.491,.088),(.712,-.491,.1),.098,'satin',18)
rivet_ring((.712,-.491,.085),(0,0,-1),.079,6,.011)
group('D_Shield')
# Coolant makes a continuous serpentine return at alternate ends.
for j in range(12):
    side=-1 if j%2 else 1
    y=-.671+.111*j
    pts=[(side*(1.034+.06*sin(k*pi/12)),y+.0555*(1-cos(k*pi/12)),.17) for k in range(13)]
    pipe(pts,.017,'anodised')
    box((.004,y,.178),(2.126,.009,.003),'statusBlue')
for s in (-1,1):
    y=.666*s
    box((-1.066,y,.179),(.089,.098,.052),'iron',.009)
    rod((-1.06,y,.18),(-1.161,y,.18),.023,'aluminium')
    rod((-1.121,y,.18),(-1.139,y,.18),.026,'cobalt' if s<0 else 'red')
group('D_Cooler')
# Eight modules. Service disconnects and sensing looms run down the centre channel.
for s in (-1,1):
    for j in range(4):
        x=(j-1.5)*.546
        y=s*.39
        for k in range(7):
            px=x-.206+k*.069
            for side in (-1,1):
                py=y+.233*side
                rod((px,py,.296),(px,py,.303),.012,'copper' if (k%2==0)==(side>0) else 'satin',8)
                rod((px,py,.303),(px,py,.308),.007,'titanium',6)
                box((px,py+side*.035,.282),(.042,.018,.006),'aluminium')
            box((px,y,.282),(.012,.34,.004),'anodised')
        for dy in (-.309,.309):
            box((x,y+dy,.269),(.484,.022,.029),'satin')
        for v in (-1,1):
            box((x+.243*v,y,.275),(.022,.617,.043),'titanium')
            bolt((x+.244*v,y+.289,.297),(0,0,1),.01)
            bolt((x+.244*v,y-.289,.297),(0,0,1),.01)
        box((x,s*.106,.3),(.148,.059,.017),'jade')
        box((x-.021,s*.106,.316),(.057,.042,.017),'gasket')
        for n in range(3):box((x+.026+n*.011,s*.106,.314),(.006,.031,.013),'nickel')
        pipe(bez((x+.063,s*.106,.31),(x+.102,s*.106,.334),(x+.161,s*.064,.338),(x+.171,s*.056,.29)),.008,'orangeHV')
        box((x-.097,y,.289),(.098,.114,.005),'white')
        for m in range(6):box((x-.118+.008*m,y-.006,.294),(.004,.063,.004),'black')
    box((0,.741*s,.234),(2.217,.037,.117),'satin',.01)
    box((0,.742*s,.298),(2.213,.039,.013),'titanium')
    pipe([(-1.057,.043*s,.282),(-.874,.043*s,.297),(.533,.043*s,.297),(.65,.057*s,.31)],.013,'orangeHV')
    for k in range(9):box((-.969+.181*k,.042*s,.299),(.027,.037,.03),'titanium')
for i in range(9):
    box((.677+i*.031,0,.32),(.016,.196,.009),'satin')
box((.608,0,.307),(.063,.152,.057),'orangeHV',.011)
for y in (-.054,.054):
    rod((1.001,y,.273),(1.107,y,.273),.039,'titanium',9)
    rod((1.051,y,.273),(1.124,y,.273),.029,'orangeHV')
group('D_Pack')

# Two electric drive units with inverter covers, CV boots, lower control arms and spring/damper units.
for s in (-1,1):
    x=s*1.48
    for v in (-1,1):
        for j in range(5):
            t=.558+j*.026
            lathe((x,0,.365),(0,v,0),[(t,.054+j*.004),(t+.012,.067+j*.004),(t+.024,.054+j*.004)],'rubber',12,True,False)
        rod((x,.491*v,.365),(x,.557*v,.365),.049,'satin')
        rod((x,.393*v,.365),(x,.438*v,.365),.043,'nickel')
        rod((x,.307*v,.343),(x,.366*v,.343),.099,'titanium',16)
        rivet_ring((x,.366*v,.343),(0,v,0),.079,8,.012)
        # Coil and damper tucked inboard of the barrel.
        rod((x,.606*v,.381),(x,.606*v,.602),.035,'titanium')
        rod((x,.606*v,.58),(x,.606*v,.724),.023,'nickel')
        spring=[(x+.071*cos(i*pi/7),.606*v+.071*sin(i*pi/7),.439+.003*i) for i in range(81)]
        pipe(spring,.009,'caution',6)
        for z in (.427,.681):rod((x,.606*v,z),(x,.606*v,z+.013),.08,'iron',14)
        for k in (-1,1):
            rod((x+k*.174,.369*v,.206),(x+k*.174,.369*v,.24),.048,'gasket')
            bolt((x+k*.174,.369*v,.24),(0,0,1),.02)
            pipe([(x+k*.193,.278*v,.368),(x+k*.189,.553*v,.416),(x,.705*v,.428)],.016,'iron')
        pipe(bez((1.066*s,.085*v,.269),(1.197*s,.261*v,.334),(1.175*s,.212*v,.579),(1.357*s,.151*v,.558)),.019,'orangeHV')
        for j in range(3):
            y=(.042+j*.059)*v
            rod((1.28*s,y,.552),(1.337*s,y,.552),.024,'titanium',9)
            rod((1.244*s,y,.552),(1.281*s,y,.552),.02,'orangeHV',9)
    # Front/rear subframes. Tie both A-arm pivots into the motor mounts, then
    # bridge the two rails on the inboard side of the reduction gear.
    for k in (-1,1):
        box((x+k*.191,0,.18),(.068,1.052,.057),'iron',.019)
        for v in (-1,1):
            box((x+k*.174,.369*v,.2),(.109,.154,.056),'titanium',.018)
            beam((x+k*.191,.507*v,.189),(x+k*.133,.307*v,.351),.054,.061,'iron')
            beam((x+k*.191,.414*v,.195),(x,.606*v,.411),.05,.044,'titanium')
            bolt((x+k*.191,.489*v,.209),(0,0,1),.014)
    for v in (-1,1):
        beam((x-.19,.49*v,.179),(x+.19,.49*v,.179),.056,.053,'iron')
        beam((x-.188*s,.49*v,.18),(x-.387*s,.626*v,.16),.063,.059,'titanium')
        box((x-.374*s,.616*v,.172),(.086,.092,.034),'nickel',.009)
        bolt((x-.365*s,.621*v,.192),(0,0,1),.015)
        # Coaxial output bearing and guide bush. Route the sensing line to the
        # top of the damper so the brake hose reaches a physical connector.
        lathe((x,0,.365),(0,v,0),[(.334,.086),(.351,.079),(.383,.066),(.402,.055)],'iron',20)
        lathe((x,.604*v,.695),(0,0,1),[(-.011,.078),(0,.082),(.009,.069),(.02,.046)],'titanium',22)
        box((x-.081,.647*v,.618),(.046,.041,.052),'iron',.008)
        pipe(bez((x-.081,.647*v,.622),(x-.097,.564*v,.723),(x+.037,.366*v,.609),(x+.112,.216*v,.58)),.006,'gasket',6)
        for j in range(2):
            lathe((x,0,.343),(0,v,0),[(.204+j*.024,.168),(.209+j*.024,.183),
                  (.213+j*.024,.183),(.217+j*.024,.166)],'nickel',22,True,False)
    for j in range(9):
        box((x-.126+j*.031,0,.625),(.014,.33,.018),'aluminium')
    for a in (-1,1):
        for b in (-1,1):bolt((x+.137*a,.183*b,.616),(0,0,1),.011)
    group('D_Drive'+('F' if s==1 else 'R'))
export_parts('powertrain')
