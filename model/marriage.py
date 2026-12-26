# Battery marriage equipment: actuator cartridges reference the exact coordinates of the mounting holes.
palette({'beamColour':('ffbd0b',.4,.16)})
lathe((0,0,0),(0,0,1),[(-.227,.041),(-.103,.041),(-.097,.035),(-.059,.035),(-.051,.032)],'chrome',14)
rod((0,0,-.133),(0,0,-.079),.043,'cobalt',14)
rod((0,0,-.073),(0,0,-.038),.044,'beamColour',14)
rod((0,0,-.038),(0,0,-.012),.035,'titanium',14)
lathe((0,0,0),(0,0,1),[(-.017,.031),(-.004,.031),(0,.029),(0,.02),(-.019,.02)],'nickel',12,False,False)
box((.044,0,-.101),(.005,.012,.049),'white')
group('TorqueSpindle')

for side in (-1,1):
    for x in (-1.33,1.33):
        box((x,side*.807,.439),(.344,.232,.053),'carbon',.011)
        for d in (-1,1):bolt((x+.119*d,side*.904,.457),(0,0,1),.021)
        collar((x,side*1.164,.132),(0,1,0),.021,.093,.069,'aluminium',18)
        rivet_ring((x,side*1.174,.132),(0,side,0),.058,6,.013)
    box((0,side*.78,.428),(2.893,.087,.021),'nickel')
    for j in range(5):
        box((-.906+j*.453,side*1.129,.338),(.317,.025,.048),'iron')
    for x in (-1.667,1.667):
        box((x,side*1.141,.251),(.166,.049,.129),'titanium',.018,1)
        box((x,side*1.171,.268),(.118,.022,.062),'gasket',.01,1)
        box((x,side*1.184,.271),(.076,.006,.026),'statusBlue')
    for k in (-1,1):
        box((1.865*k,side*.719,.259),(.086,.415,.191),'graphite',.028,0)
        for j in range(3):box((1.913*k,side*(.591+.122*j),.295),(.014,.071,.035),'green')
        box((1.87*k,side*.299,.316),(.086,.21,.113),'blue',.018)
        rod((1.887*k,side*.301,.326),(1.941*k,side*.301,.326),.036,'black')
group('D_AGVBase')
for side in (-1,1):
    box((0,side*.977,.082),(3.532,.081,.019),'titanium',.007)
    for j in range(8):
        x=-1.018+j*.291
        rivet_ring((x,side*.788,.086),(0,0,1),.062,4,.009)
        box((x,side*1.096,-.068),(.207,.022,.079),'graphite',.014,1)
        box((x,side*1.113,-.074),(.107,.009,.021),'green')
        box((x,side*.948,.096),(.071,.047,.023),'blue')
        pipe(bez((x,side*.934,.113),(x,side*.903,.144),(x,side*.901,.078),(x,side*.835,.094)),.009,'gasket')
    for x in (-1.42,1.42):
        box((x,side*.721,.082),(.46,.457,.019),'iron')
        for j in range(5):
            box((x-.171+j*.08,side*.718,.094),(.033,.363,.009),'caution',0,2,Matrix.Rotation(-.124,3,'Z'))
    box((side*1.622,0,.097),(.201,1.039,.058),'graphite',.02)
    for k in range(5):box((side*1.622,-.313+k*.157,.126),(.146,.063,.012),'satin')
group('D_AGVTray')
for side in (-1,1):
    for x in (-1.994,1.994):
        box((x,side*1.151,4.116),(.377,.22,.171),'titanium',.017)
        box((x,side*1.151,4.259),(.45,.233,.27),'iron',.021,1)
        rod((x,side*1.187,4.261),(x,side*1.311,4.261),.107,'yellow',14)
        bolt((x,side*1.309,4.261),(0,side,0),.03)
        rod((x-.047,side*1.119,4.04),(x-.047,side*1.119,2.203),.024,'nickel')
    box((0,side*.924,4.379),(3.772,.121,.086),'iron')
    for j in range(14):
        x=(j-6.5)*.229
        box((x,side*1.197,4.196),(.097,.018,.096),'gasket',0,1,Matrix.Rotation(.448,3,'Y'))
    for j in (-1,1):
        rod((.917*j,side*.455,4.394),(1.767*j,side*.455,4.394),.128,'blue',18)
        rod((1.616*j,side*.455,4.394),(1.817*j,side*.455,4.394),.134,'iron',16)
group('D_Hanger')
for side in (-1,1):
    for x in (-2.004,2.004):
        for z in (.127,.966,1.78):
            box((x,side*1.135,z),(.118,.123,.081),'satin')
            bolt((x,side*1.195,z),(0,side,0),.018)
        beam((x,side*1.106,.153),(x,side*.896,-.088),.065,.055,'titanium')
        box((x,side*.677,.094),(.139,.144,.092),'rubber',.017)
        box((x,side*1.125,1.911),(.148,.177,.183),'caution',.016)
        for k in (-1,1):bolt((x+.046*k,side*1.217,1.908),(0,side,0),.014)
    for j in range(13):box(((j-6)*.304,side*1.196,-.147),(.141,.018,.064),'safety',0,1,Matrix.Rotation(.57,3,'Y'))
group('D_Skid')
export_parts('marriage')
