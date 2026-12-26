# North production halls, removable facades, roof lighting, rooftop equipment and assembly visitor entrance.
def entrance(x,y,w=6,h=4.793,open_gate=False):
    box((x,y-.143,h+.321),(w+.871,.42,.64),'iron')
    for s in (-1,1):
        pilaster(x+s*(w*.5+.174),y-.153,0,h+.184,.328)
        for i in range(2):
            q=x+s*(w*.5+.35+i*.4)
            rod((q,y-.799,.013),(q,y-.799,1.185),.11,'safety',8)
            for k in range(2):rod((q,y-.799,.31+k*.45),(q,y-.799,.496+k*.45),.114,'graphite',8)
    if not open_gate:
        box((x,y-.182,h*.5),(w,.161,h),'zinc')
        for j in range(15):box((x,y-.273,.19+j*(h-.34)/14),(w,.052,.035),'satin')
        for i in range(4):box((x+(i-1.5)*w*.21,y-.296,h*.617),(w*.169,.062,.531),'spandrel',.067,1)
    else:
        for i in range(2):box((x,y-.174,h-.166-i*.351),(w,.187,.326),'zinc')
    box((x,y-1.122,h+.817),(w+1.063,2.256,.199),'iron')
    box((x,y-2.26,h+.833),(w+1.123,.119,.226),'paint')
    for k in (-1,1):beam((x+k*w*.458,y-.251,h+.128),(x+k*w*.458,y-1.89,h+.725),.101,.09,'satin')
    box((x-w*.34,y-.37,h+.299),(w*.194,.05,.15),'green' if open_gate else 'ruby')

def curtain(x,y,z,w,h,side=-1):
    box((x,y,z),(w,.29,h),'spandrel')
    for t in (-1,1):
        box((x,y+side*.177,z+t*(h-.184)*.5),(w+.355,.36,.224),'enamel')
    for k in range(1,4):
        box((x,y+side*.159,z+h*(k/4-.5)),(w,.121,.098),'mullion')
    n=max(2,round(w/2.4))
    for j in range(n+1):
        box((x+w*(j/n-.5),y+side*.238,z),(.126,.246,h),'zinc')

# Interior shell and grid on either side of the process conveyor.
box((0,0,-.202),(88.436,54.532,.4),'concrete')
for i in range(-10,11):pad(i*4,0,.002,.022,54,'epoxy')
for j in range(-6,7):pad(0,j*4,.002,88,.022,'epoxy')
for sy in (-1,1):
    pad(0,sy*8,.008,87.2,11.94,'epoxy')
    for side in (-1,1):
        pad(0,sy*8+side*5.966,.017,86.91,.094,'marking')
        dash((-43.6,sy*8+side*4.782),(43.6,sy*8+side*4.782),.022,.072,'stripe',3.2)
    pad(0,sy*15.475,.003,87,2.22,'aisle')
    for side in (-1,1):pad(0,sy*15.475+side*1.138,.014,87,.088,'safety')
    for dx in (-32,-11,11,32):
        for j in range(6):pad(dx-1.01+j*.383,sy*15.475,.013,.194,1.893,'stripe')
    for sx in (-1,1):
        pad(sx*23,sy*21.3,.008,37.75,7.628,'workzone')
        for j in (-1,1):
            pad(sx*23,sy*21.3+3.824*j,.014,37.82,.083,'yellow')
            pad(sx*23+18.9*j,sy*21.3,.014,.098,7.7,'yellow')
        for j in range(3):arrow(sx*23+j*7.65-7.65,sy*.618,0 if sy>0 else pi,2.584)
for i in range(8):dash((-43+i*11,0),(-33+i*11,0),.018,.092,'safety',2.821)
# Permanent north wall and light shelf.
box((0,26.951,6.62),(88.021,.265,13.239),'enamel')
box((0,26.701,6.34),(87.98,.212,2.116),'spandrel')
box((0,26.643,4.912),(87.99,.272,.346),'paint')
box((0,26.606,10.432),(87.874,.384,3.764),'midnight')
box((0,26.401,8.438),(87.874,.194,.371),'paint')
box((0,27.151,8.391),(88,.219,2.183),'spandrel')
for j in range(23):
    x=-43.78+3.98*j
    box((x,26.489,4.079),(.228,.35,8.159),'facade')
    box((x,27.266,6.54),(.21,.29,13.07),'facade')
    if j%2==0:pilaster(x,26.31,.005,8.12,.24)
for x in (-36,-20,20,36):entrance(x,26.27,5,3.892)
for x in (-43.857,43.857):
    for y in (-23,-15.7,0,15.7,23):
        pilaster(x,y,0,3.5,.218)
group('ShopShell')

# Detachable south elevation, end walls and roof with standing seams.
for x in (-43.932,43.932):
    side=1 if x>0 else -1
    box((x,0,9.319),(.247,54.127,7.828),'facade')
    for y,w in ((-19.132,15.75),(0,9.522),(19.132,15.75)):
        box((x,y,2.7),(.255,w,5.4),'facade')
    for y in (-8,8):
        for s in (-1,1):pilaster(x+side*.114,y+s*3.13,0,5.637)
        box((x+side*.135,y,5.593),(.257,6.57,.395),'paint')
    box((x+side*.155,0,8.425),(.12,54.1,2.021),'spandrel')
    box((x+side*.157,0,10.366),(.143,54.11,.521),'paint')
    for i in range(15):box((x+side*.23,(i-7)*3.825,6.482),(.194,.147,12.964),'enamel')
for x,w in ((-23.5,41),(23.5,41)):box((x,-26.909,2.48),(w,.276,4.962),'enamel')
box((0,-26.909,9.075),(88,.269,8.235),'enamel')
box((0,-27.014,12.99),(88.332,.321,.369),'paint')
for i in range(23):
    x=(i-11)*3.966
    if abs(x)>3:
        box((x,-27.082,3.646),(.095,.163,7.292),'facade')
for s in (-1,1):
    curtain(s*31.101,-27.167,8.835,24.908,2.93)
    entrance(s*33,-27.171,6,4.6)
    box((s*15.113,-27.347,4.18),(22.932,.914,8.36),'iron')
    curtain(s*15.112,-27.91,3.991,21.751,6.734)
    for j in range(4):
        box((s*(6.153+2.44*j),-28.232,3.981),(.244,.401,6.729),'paint')
    for j in range(9):
        box((s*(29.482+j*1.671),-27.289,11.236),(.671,.512,1.211),'facade')
entrance(0,-27.22,5.771,4.592,True)
box((0,-27.535,10.16),(39.44,.817,4.91),'midnight')
box((0,-28.036,7.714),(40.197,.61,.476),'paint')
box((-16.195,-28.031,10.23),(6.519,.266,4.421),'paint')
for i in range(5):
    x=13.887+i*1.126
    beam((x,-27.995,8.627),(x+1.222,-27.995,11.733),.41,.479,'paint')
for j in range(5):
    x=(j-2)*17.6
    for z in (11.52,12.95):box((x,0,z),(.209,53.8,.197),'zinc')
    for k in range(18):
        y=-27+k*3
        beam((x,y,11.54 if k%2 else 12.95),(x,y+3,12.95 if k%2 else 11.54),.129,.131,'iron')
    for y in (-16,-8,0,8,16):box((x,y,11.336),(6.141,.296,.102),'ice')
box((0,0,13.19),(88.955,54.812,.419),'zinc')
for x in (-44.16,44.16):box((x,0,13.647),(.392,54.874,.651),'enamel')
for y in (-27.12,27.12):box((0,y,13.647),(88.816,.431,.651),'enamel')
for i in range(83):box((i*1.06-43.46,0,13.442),(.052,53.881,.109),'facade')
for y in (-17.9,0,17.9):
    for x in (-31.88,-10.63,10.63,31.88):
        box((x,y,13.62),(19.317,2.958,.38),'iron')
        box((x,y,13.862),(18.942,2.677,.18),'mullion')
        for j in range(8):box((x+(j-3.5)*2.63,y,13.98),(.139,2.867,.117),'enamel')
group('ShopCover')

# PV modules, silver frames and bus bars. Each instance is 15.6 m by 5.22 m.
tilt=Matrix.Rotation(.133,3,'X')
for x in (-7.38,-3.69,0,3.69,7.38):
    for s in (-1,1):
        box((x,s*2.144,.458+s*.271),(.143,.183,.861+s*.542),'iron')
    beam((x,-2.544,.166),(x,2.544,.862),.124,.179,'aluminium')
box((0,0,.606),(15.63,5.214,.17),'zinc',rot=tilt)
for i in range(10):
    for j in range(2):
        x=(i-4.5)*1.553;y=(j-.5)*2.585
        box((x,y,.71+y*.134),(1.49,2.512,.063),'panel' if (i+j)%7 else 'solar',rot=tilt)
        for k in (-1,1):
            box((x+.258*k,y,.749+y*.134),(.017,2.492,.015),'mullion',rot=tilt)
for k in range(1,8):
    if k==4:continue
    y=(k-4)*.646
    box((0,y,.749+y*.134),(15.434,.017,.015),'spandrel',rot=tilt)
group('PVTable')
for side in (-1,1):
    box((0,side*1.563,.235),(7.79,.213,.472),'iron')
box((0,0,1.201),(7.437,3.863,1.686),'facade',.137)
for s in (-1,1):
    for i in range(9):
        box((0,s*1.944,.697+i*.128),(7.122,.064,.066),'iron')
    for j in range(6):box((-3.486+j*1.394,s*1.967,1.211),(.113,.083,1.491),'enamel')
for x in (-1.853,1.853):
    lathe((x,0,2.062),(0,0,1),[(0,1.559),(.25,1.516),(.39,1.37),(.39,1.303),(.102,1.277)],'zinc',24,True,False)
    rod((x,0,2.067),(x,0,2.221),1.313,'iron',24)
    for j in range(7):
        a=j*pi*2/7
        box((x+.644*cos(a),.644*sin(a),2.296),(1.123,.337,.074),'satin',rot=Matrix.Rotation(a+.283,3,'Z'))
    rod((x,0,2.219),(x,0,2.397),.276,'navy',16)
    for k in range(6):
        a=k*pi/6
        rod((x-cos(a)*1.387,-sin(a)*1.387,2.47),(x+cos(a)*1.387,sin(a)*1.387,2.47),.03,'satin',6)
group('RoofChiller')

# Outer envelope around the existing 172 m final assembly cutaway.
for x in (-85.963,85.963):
    s=1 if x>0 else -1
    spans=[(-38.877,-8.22),(-3.78,5.28),(9.72,38.877)] if s<0 else [(-38.877,38.877)]
    for a,b in spans:
        box((x,(a+b)/2,8.441),(.317,b-a,11.461),'enamel')
        for z,m,d in ((7.319,'spandrel',2.212),(9.621,'paint',.589),(13.964,'graphite',.553)):
            box((x+.223*s,(a+b)/2,z),(.166,b-a,d),m)
    if s<0:
        for y in (-6,7.5):
            box((x,y,4.219),(.317,4.441,3.04),'enamel')
            box((x,y,12.057),(.317,4.441,4.227),'enamel')
            for k in (-1,1):box((x-.14,y+k*2.224,7.893),(.348,.149,4.379),'iron')
    for k in range(17):
        y=(k-8)*4.833
        if s<0 and min(abs(y+6),abs(y-7.5))<2.412:continue
        box((x+s*.307,y,7.021),(.19,.199,14.046),'zinc')
box((0,-38.787,7.086),(172.264,.33,14.172),'facade')
box((0,-39.03,12.999),(172.477,.296,1.18),'enamel')
box((0,-39.015,13.993),(172.548,.321,.682),'iron')
box((0,-39.035,9.891),(172.333,.239,.559),'paint')
box((0,38.889,8.816),(171.978,.194,2.043),'spandrel')
box((0,38.961,6.713),(172.109,.249,.579),'paint')
for i in range(35):box(((i-17)*5.031,39.046,7.041),(.19,.232,14.082),'zinc')
for s in (-1,1):
    curtain(s*57.72,-39.066,7.269,54.682,3.399)
    for j in range(15):box((s*(28.764+j*3.897),-39.255,11.677),(.182,.421,2.448),'enamel')
    for x in (42,57,72):entrance(x*s,-39.127,6.585,4.548)
    for x in (26.4,31.2,80.2,85.03):box((s*x,-39.252,6.901),(.373,.574,13.798),'iron')
# Main hall glazed lobby and cantilevered marquee.
box((0,-40.311,5.715),(55.11,3.187,11.435),'midnight',.358)
curtain(0,-42.098,5.692,53.17,10.448)
for i in range(23):
    x=(i-11)*2.324
    if abs(x)>5.3:box((x,-42.659,5.778),(.236,1.141,10.742),'enamel')
box((0,-42.133,3.393),(16.821,5.331,.373),'iron')
box((0,-44.819,3.529),(16.917,.175,.309),'paint')
for i in range(5):
    x=(i-2)*2.286
    box((x,-42.388,1.587),(2.128,.339,3.174),'graphite')
    for s in (-1,1):
        box((x+s*.504,-42.603,1.594),(.931,.107,2.916),'spandrel')
        box((x+s*.138,-42.719,1.456),(.062,.126,.677),'satin')
for i in range(12):pad(0,-45.182-i*.321,.039,7.711,.155,'stripe')
box((0,-40.699,11.414),(58.451,4.807,4.628),'midnight')
box((0,-43.176,9.084),(58.881,.625,.491),'paint')
box((-24.314,-43.152,11.652),(8.944,.345,4.413),'paint')
for i in range(6):
    x=20.247+i*1.264
    beam((x,-43.211,9.709),(x+1.494,-43.211,13.247),.461,.473,'paint')
for y in (-38.615,38.615):box((0,y,14.396),(172.592,.348,.937),'enamel')
for x in (-86.061,86.061):box((x,0,14.394),(.331,77.637,.934),'enamel')
group('AssemblyFront')
export_parts('campus_hall')
