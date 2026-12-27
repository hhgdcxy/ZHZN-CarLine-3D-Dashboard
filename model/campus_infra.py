# Insulated sky conveyors carry body skids across the internal road network. Unit length 16 m.
box((0,0,6.033),(16.01,4.169,.364),'iron')
box((0,0,9.801),(16.188,4.358,.239),'enamel')
for s in (-1,1):
    box((0,s*1.723,9.441),(15.93,.101,.09),'ice')
    box((0,s*1.18,6.409),(16,.117,.376),'iron')
    box((0,s*1.709,6.287),(15.947,.597,.122),'zinc')
    box((0,s*1.431,6.381),(15.915,.066,.147),'safety')
    for j in range(8):pad(-7+j*2,s*1.712,6.356,.057,.548,'iron')
    for j in (-6,6):
        box((j,s*1.836,5.844),(.557,.359,.149),'iron')
        box((j,s*1.836,5.743),(.376,.176,.073),'ice')
for i in range(33):
    rod(((i-16)*.49,-1.166,6.497),((i-16)*.49,1.166,6.497),.115,'satin',8)
for j in range(13):box((0,(j-6)*.318,9.961),(16.014,.046,.088),'zinc')
group('SkyBridge')
# Remove only the observer-facing panel in a transfer close-up.
for s in (-1,1):
    box((0,s*2.074,8.019),(15.998,.073,2.975),'laminated')
    for z,depth,color in [(6.348,.481,'facade'),(6.596,.149,'paint'),(9.213,.752,'midnight'),(9.791,.216,'iron')]:
        box((0,2.082*s,z),(16.08,.173,depth),color)
    for j in range(9):
        x=j*2-8
        box((x,2.103*s,7.92),(.114,.275,3.411),'zinc')
        box((x,2.246*s,6.59 if j%2==0 else 8.94),(.411,.068,.402),'iron')
        for k in (-1,1):
            z=6.613 if j%2==0 else 8.921
            face([vertex((x+k*.118+.041*cos(a*pi/3),2.284*s,z+.041*sin(a*pi/3))) for a in range(6)],'nickel',rev=s>0)
        if j==8:continue
        beam((x,s*2.179,6.556 if j%2 else 8.966),(x+2,s*2.179,8.966 if j%2 else 6.556),.103,.115,'iron')
    group('BridgeFront' if s<0 else 'BridgeBack')
for s in (-1,1):
    pilaster(0,1.781*s,0,5.757,.43)
    beam((0,s*1.781,4.401),(0,s*.466,5.832),.278,.241,'iron')
    box((0,s*1.782,.178),(.84,.861,.357),'zinc')
box((0,0,5.74),(.791,4.251,.247),'iron')
group('BridgePier')
# Weather-protected dispatch marshalling area. The long markings remain above a separate tarmac panel.
pad(145.79,-.55,-.016,90.8,87.89,'asphalt')
pad(180,0,-.007,17.7,83.8,'road')
for s in (-1,1):
    for x in (171.416,188.584):
        stripe((x,-41.816),(x,41.816),.009,.198,'safety')
    for y in (-36.791,38.864):arrow(180+s*5.443,y,s*pi/2,3.4)
for i,y in enumerate((-18,2,22)):
    for s in (-1,1):
        pad(180+s*2.383,y,.012,.151,19.724,'stripe')
        pad(180+s*6.741,y,.007,3.12,18.97,'epoxy')
        for j in range(14):
            x=180+s*3.923
            stripe((x-.716,y-9.2+j*1.367),(x+.716,y-8.694+j*1.367),.009,.256,'safety')
    pad(180,y-8.423,.019,4.992,.188,'stripe')
    pad(180,y+11.212,.019,4.992,.188,'stripe')
for y in (-37.362,-20.048,-7.52,3.32,12.94,22.246,31.72):
    for x in (109,132,159):arrow(x,y,pi if y<0 else 0,2.414)
for y in (-43.11,42.017):pad(135.684,y,.008,67.741,.168,'stripe')
for j in range(4):
    x=112.5+16*j
    for s in (-1,1):box((x+s*6.421,-41.981,.498),(.242,.244,.996),'yellow')
# Driver check-in point.
box((185.313,-34.959,.096),(6.841,8.778,.192),'kerb',.721)
box((185.311,-35,.765),(4.929,6.312,1.157),'enamel',.082)
box((185.311,-35,2.08),(4.889,6.287,1.485),'spandrel',.091)
for s in (-1,1):
    for x in (-2.4,0,2.4):box((185.311+x,-35+s*3.123,2.078),(.14,.136,1.553),'white')
    for y in (-1.5,0,1.5):box((185.311+s*2.427,-35+y,2.078),(.134,.134,1.552),'white')
box((185.311,-35,2.994),(6.49,7.97,.411),'navy',.091)
box((185.311,-35,3.292),(6.617,8.156,.187),'safety',.067)
box((185.311,-38.999,2.835),(6.145,.105,.876),'midnight')
# The logistics apron outside the lane is at -27 mm. Raise the pallet pads
# to the skid datum and mark the four corners without covering the runners.
for row in (-18,2,22):
    for s in (-1,1):
        y=row+s*2.67
        box((189.258,y,-.017),(2.488,1.958,.034),'kerb',.052)
        for u in (-1,1):
            for v in (-1,1):
                pad(189.258+u*1.038,y+v*.898,.002,.313,.067,'marking')
                pad(189.258+u*1.166,y+v*.793,.002,.057,.211,'marking')
group('OutboundLot')

# Utility yard with two water-cooling cells and a row of individual battery containers.
box((0,0,.044),(59.662,54.73,.143),'paving',.679)
for y in (-17.3,12.35):
    pad(0,y,.123,55.774,16.729,'concrete')
    for s in (-1,1):
        pad(0,y+s*8.371,.127,55.923,.147,'safety')
        pad(s*27.892,y,.127,.142,16.786,'safety')
for y in (-6.49,2.51):pad(0,y,.132,56.079,.146,'stripe')
dash((-28,-2.016),(28,-2.016),.129,.189,'stripe',3.916)
for x in (-22,0,22):
    for s in (-1,1):arrow(x,-1.93+s*1.91,s*pi*.5-pi*.5,3.41,.145)
for s in (-1,1):
    box((0,s*26.621,.231),(59.54,.254,.26),'iron')
    handrail(0,s*26.621,.357,59.462,0,1.429,'iron')
    for y in (-16.119,14.352):
        box((s*29.346,y,.231),(.246,21.358,.23),'iron')
        handrail(s*29.346,y,.34,21.39,1,1.421,'iron')
# Elevated refrigerant and return headers
for i,material in enumerate(('blue','satin','red','satin')):
    y=21.885+i*.59
    rod((-28.41,y,4.948),(26.785,y,4.948),.228,material,14)
    for j in range(16):
        x=-27.764+j*3.48
        rod((x,y,4.948),(x+.129,y,4.948),.261,'iron',12)
    # Header terminations, isolation collars and cast bases at the buried connections.
    for x in (-28.41,26.785):
        rod((x,y,.38),(x,y,4.975),.229,material,12)
        box((x,y,.282),(.648,.563,.332),'iron')
        for z in (.605,2.973,4.585):rod((x,y,z),(x,y,z+.106),.274,'graphite',10)
for x in (-27,-20,-13,-6,1,8,15,22,27):
    for y in (21.299,24.231):pilaster(x,y,.107,4.61,.217)
    box((x,22.767,4.646),(.31,3.415,.231),'iron')
# The existing plant-services pipes end over the road. Extend their centre lines to the risers.
for i,m in enumerate(('blue','red','orange','satin')):
    z=5.464+i*.224
    x=4.267+i*.431
    y=-6.758-i*.429
    pipe([(3.404,-4.29,z),(x-.114,y+.339,z),(x,y,z-.337),(x,y,.372)],.092,m,10)
    box((x,y,.331),(.432,.439,.417),'iron')
    for h in (.692,1.347,4.749):rod((x,y,h),(x,y,h+.106),.131,'graphite',8)
    # Close the other end of the raised service lines behind the receivers.
    x=-25.337-i*.43
    y=13.899+i*.289
    pipe([(-24.919,y,z),(x+.121,y,z),(x,y,z-.223),(x,y,.398)],.092,m,8)
    box((x,y,.415),(.387,.351,.303),'iron')
    for h in (.753,3.104,4.81):rod((x,y,h),(x,y,h+.093),.129,'graphite',8)
for x in (3.525,6.126):
    pilaster(x,-7.549,.123,1.279,.171)
for x in (-.232,1.774):pilaster(x,3.315,.113,4.934,.174)
box((.771,3.315,5.129),(2.274,.187,.165),'iron')
box((.641,3.315,5.715),(.169,.229,1.042),'zinc')
for s in (-1,1):
    box((s*21.888,-26.799,1.844),(11.26,.227,2.972),'midnight')
    box((s*21.888,-26.806,3.418),(11.441,.274,.176),'turquoise')
group('UtilityPad')

# Counterflow cooling tower, basin and access ladder. Fan is a separate rotating part.
box((0,0,.268),(10.082,11.983,.536),'iron',.184)
box((0,0,.521),(9.463,11.233,.261),'water')
for s in (-1,1):
    for v in (-1,1):
        x=s*4.263;y=v*4.773
        box((x,y,2.714),(.521,.521,4.973),'zinc')
        beam((x,y,.582),(x,0,3.314),.19,.251,'iron')
        beam((x,y,.582),(0,y,3.314),.19,.251,'iron')
    for j in range(13):
        z=1.287+j*.214
        box((0,s*4.883,z),(8.576,.447,.104),'spandrel',rot=Matrix.Rotation(.413*s,3,'X'))
        box((s*4.37,0,z),(.448,9.306,.102),'spandrel',rot=Matrix.Rotation(-.413*s,3,'Y'))
box((0,0,4.981),(9.059,10.126,2.17),'enamel',.197)
for s in (-1,1):
    for i in range(-4,5):
        box((i*.972,s*5.09,4.937),(.143,.14,1.958),'zinc')
        box((s*4.582,i*1.111,4.937),(.134,.141,1.958),'zinc')
    box((0,5.192*s,5.177),(8.985,.129,.367),'turquoise')
    handrail(0,s*4.937,6.069,8.724,0,1.108)
    handrail(s*4.41,0,6.069,9.83,1,1.108)
    # Reference the two front manifolds in UtilityPad relative to the basin's (12.16, .142) datum.
    x=1.91*s
    y=10.02+s*.295
    pipe([(x,2,4.19),(x,5.776,4.19),(x,6.142,4.528),(x,6.142,6.623),(x,6.571,6.992),(x,y-.458,6.992),(x,y,6.539),(x,y,4.806)],.212,'blue' if s<0 else 'satin',12)
    for h in (5.176,6.282):rod((x,y,h),(x,y,h+.106),.281,'iron',12)
    for q in (7.133,7.718,8.434):
        rod((x,q,6.992),(x,q+.118,6.992),.268,'iron',12)
    rod((x,7.416,6.987),(x,7.416,7.576),.076,'iron',10)
    collar((x,7.416,7.571),(0,0,1),.068,.273,.223,'red',14)
    for a in (0,pi/2):
        beam((x+.244*cos(a),7.416+.244*sin(a),7.569),(x-.244*cos(a),7.416-.244*sin(a),7.569),.045,.039,'red')
lathe((0,0,6.051),(0,0,1),[(0,3.869),(.191,3.874),(.87,3.434),(1.617,3.437),(1.684,3.59),(1.795,3.56),(1.794,3.245),(.426,3.226),(0,3.294)],'zinc',44,True,False)
rod((0,0,6.066),(0,0,6.63),3.353,'iron',40)
for j in range(12):
    a=j*pi/12
    rod((-3.408*cos(a),-3.408*sin(a),7.874),(3.408*cos(a),3.408*sin(a),7.874),.025,'satin',6)
for j in range(1,6):collar((0,0,7.903),(0,0,1),.039,.57*j,.57*j-.033,'iron',32)
for x in (3.074,3.876):rod((x,-5.44,0),(x,-5.44,6.941),.051,'safety')
for j in range(16):rod((3.074,-5.44,.166+.371*j),(3.876,-5.44,.166+.371*j),.037,'yellow')
# Ladder cage and standoff brackets on the tower's service side.
for z in (2.473,3.544,4.615,5.686,6.757):
    for x in (3.074,3.876):
        box((x,-5.195,z),(.072,.522,.107),'zinc')
    pipe([(3.475+.422*cos(i*pi/8),-5.44-.633*sin(i*pi/8),z) for i in range(9)],.034,'yellow',6)
for j in (2,4,6):
    box((3.475+.422*cos(j*pi/8),-5.44-.633*sin(j*pi/8),4.615),(.041,.041,4.333),'safety')
# Circulation pump mounted in front of the sump, including finned motor, shaft guard and gauge.
box((-1.293,-6.852,.114),(4.976,1.474,.249),'iron')
box((-1.293,-6.852,.291),(4.758,1.314,.125),'zinc')
for x in (-3.071,-1.731,.416):box((x,-6.842,.527),(.269,.828,.381),'iron')
lathe((-3.506,-6.848,.954),(1,0,0),[(0,.319),(.116,.415),(.388,.415),(.441,.37),(1.925,.37),(2.086,.245)],'blue',16)
for j in range(11):
    a=j*2*pi/11
    rod((-3.069,-6.848+.379*cos(a),.954+.379*sin(a)),(-1.591,-6.848+.379*cos(a),.954+.379*sin(a)),.037,'anodised',6)
box((-2.744,-6.856,1.382),(.548,.447,.228),'navy')
rod((-1.464,-6.848,.954),(-.419,-6.848,.954),.168,'safety',12)
lathe((-.657,-6.848,.954),(1,0,0),[(0,.217),(.107,.347),(.191,.492),(.712,.521),(.804,.357),(.887,.218)],'turquoise',18)
pipe([(.183,-6.851,.954),(.563,-6.851,.954),(.808,-6.851,.715),(.808,-6.851,.332)],.192,'satin',10)
pipe([(-.217,-6.851,1.214),(-.217,-6.851,1.843),(-.217,-6.55,2.124),(-.217,-5.843,2.124),(-.217,-5.592,1.859),(-.217,-5.592,.469)],.144,'blue',10)
for z in (1.547,1.719):rod((-.217,-6.851,z),(-.217,-6.851,z+.067),.219,'iron',10)
rod((-.217,-6.493,2.124),(-.217,-6.493,2.579),.044,'iron',8)
rod((-.217,-6.369,2.578),(-.217,-6.587,2.578),.181,'iron',14)
rod((-.217,-6.591,2.578),(-.217,-6.617,2.578),.153,'white',14)
beam((-.217,-6.625,2.577),(-.158,-6.625,2.682),.019,.021,'red')
# Drive flange on the sump roof, fixed motor and a shaft up to the fan hub.
lathe((0,0,6.63),(0,0,1),[(0,.578),(.052,.578),(.052,.426),(.328,.426),(.399,.31)],'blue',24)
for j in range(12):
    a=pi*j/6
    rod((.434*cos(a),.434*sin(a),6.694),(.434*cos(a),.434*sin(a),6.934),.022,'iron',6)
rod((0,0,7.029),(0,0,7.171),.164,'chrome',20)
group('CoolingCell')
lathe((0,0,0),(0,0,1),[(-.146,.643),(.223,.629),(.367,.479),(.502,.176)],'satin',18)
for j in range(8):
    a=j*pi/4
    box((1.727*cos(a),1.727*sin(a),0),(2.689,.531,.17),'zinc',.108,rot=Matrix.Rotation(a+.138,3,'Z')@Matrix.Rotation(.284,3,'X'))
    box((2.981*cos(a)-.184*sin(a),2.981*sin(a)+.184*cos(a),.037),(.201,.478,.112),'yellow',rot=Matrix.Rotation(a+.138,3,'Z'))
group('CoolingFan')

box((0,0,.166),(11.878,3.279,.332),'iron')
box((0,0,1.883),(11.721,3.239,3.213),'enamel',.112)
box((0,0,3.551),(11.947,3.427,.186),'zinc',.053)
for s in (-1,1):
    for j in range(5):
        x=-4.694+j*2.347
        box((x,s*1.647,1.898),(2.219,.069,2.846),'zinc')
        box((x,s*1.692,1.849),(2.149,.071,2.694),'enamel')
        for u in (-1,1):
            rod((x+.862*u,s*1.771,.572),(x+.862*u,s*1.771,3.066),.042,'satin')
            box((x+.723*u,s*1.81,1.38),(.362,.088,.094),'iron')
        if j in (0,4):
            for k in range(11):box((x,s*1.798,1.096+k*.157),(1.473,.164,.086),'navy')
        else:
            box((x,s*1.751,2.372),(.742,.081,.431),'graphite')
            box((x,s*1.804,2.322),(.526,.029,.234),'screen')
        box((x,s*1.744,.804),(2.097,.076,.183),'paint')
    for z in (.247,3.591):
        box((s*5.877,0,z),(.167,3.32,.162),'iron')
    for j in range(11):box((s*5.887,(j-5)*.283,1.844),(.154,.148,2.964),'facade')
    # Packaged rooftop coolers and the central low-voltage raceway.
    x=s*3.903
    box((x,0,3.711),(3.137,2.346,.184),'iron')
    box((x,0,4.012),(2.944,2.194,.439),'enamel')
    for u in (-1,1):
        for j in range(3):box((x,u*1.112,3.887+j*.113),(2.752,.064,.047),'navy')
        q=x+u*.719
        lathe((q,0,4.215),(0,0,1),[(0,.638),(.145,.624),(.165,.552),(.022,.549)],'satin',14,True,False)
        rod((q,0,4.219),(q,0,4.285),.559,'iron',14)
        for j in range(5):box((q,0,4.379),(1.201,.047,.051),'zinc',rot=Matrix.Rotation(j*pi/5,3,'Z'))
        rod((q,0,4.282),(q,0,4.37),.136,'navy',10)
box((0,0,3.759),(4.838,.442,.241),'zinc')
for x in (-1.867,-.933,0,.933,1.867):
    box((x,0,3.789),(.096,.512,.249),'iron')
group('GridBattery')
# Paired vertical skid conveyors. Top of roller datum is the deck origin.
for s in (-1,1):
    for k in (-1,1):
        x=k*2.396
        y=s*1.565
        box((x,y,4.567),(.237,.229,9.134),'midnight')
        box((x,y,.119),(.55,.55,.158),'iron')
        box((x,y-s*.136,4.178),(.096,.083,8.121),'satin')
        for i in range(7):
            box((x,y+s*.114,.237+.227*i),(.241,.02,.222),'yellow' if i%2 else 'graphite')
        for j in range(2):
            rod((x+.095*(j-.5),y-s*.246,.357),(x+.095*(j-.5),y-s*.246,8.747),.022,'iron',8)
        rod((x-.154,y,8.887),(x+.154,y,8.887),.297,'graphite',18)
        rod((x-.144,y,8.887),(x+.144,y,8.887),.337,'safety',18)
        box((x,y,9.153),(.54,.742,.123),'zinc')
        beam((x,y,7.881),(x-k*.928,y,8.855),.11,.12,'iron')
        beam((x,y,7.981),(x,y-s*.827,8.855),.093,.111,'iron')
    for z in (.223,3.406,6.252,8.902):
        box((0,s*1.677,z),(5.479,.172,.183),'iron')
    for z in (3.411,6.259):
        box((0,s*1.78,z),(4.999,.057,.084),'safety')
    box((0,s*1.669,8.746),(5.83,.324,.637),'midnight')
    rod((-2.49,s*1.564,8.978),(2.49,s*1.564,8.978),.094,'zinc')
    rod((-.621,s*1.564,8.978),(.429,s*1.564,8.978),.276,'turquoise',18)
    for y in (-1,1):
        box((2.396*s,.786*y,8.848),(.184,1.723,.245),'graphite')
    box((0,1.497*s,8.368),(3.73,.13,.073),'led')
    box((0,1.688*s,9.122),(5.904,.384,.109),'yellow')
    # Cabinet, e-stop and three-stack beacon on the access side.
    x=s*2.384
    box((x,s*1.858,1.368),(.552,.353,1.234),'enamel',.048,1)
    box((x,s*2.041,1.558),(.412,.039,.293),'graphite')
    box((x,s*2.066,1.559),(.377,.012,.248),'spandrel')
    for j in range(3):rod((x-.129+j*.129,s*2.03,1.283),(x-.129+j*.129,s*2.097,1.283),.039,['red','yellow','green'][j],8)
    rod((x,s*1.89,1.89),(x,s*1.89,2.427),.027,'iron')
    for j in range(3):rod((x,s*1.89,2.226+j*.102),(x,s*1.89,2.316+j*.102),.063,['green','yellow','ruby'][j],10)
group('SkidLiftFrame')
for s in (-1,1):
    box((0,1.141*s,-.257),(5.84,.186,.391),'iron')
    if s==-1:chevrons(0,-1.257,-.202,5.851,.067)
    box((0,1.141*s,-.067),(5.845,.167,.067),'safety')
    for k in (-1,1):
        box((2.396*k,1.298*s,-.128),(.468,.216,.481),'yellow')
        for a in (-1,1):
            rod((k*2.396+.144*a,s*1.344,-.138),(k*2.396+.144*a,s*1.437,-.138),.086,'graphite',12)
for x in (-2.39,-1.192,0,1.192,2.39):
    box((x,0,-.376),(.157,2.39,.133),'zinc')
for i in range(17):
    x=(i-8)*.342
    rod((x,-1.041,-.113),(x,1.041,-.113),.113,'satin',12)
    for s in (-1,1):rod((x,.71*s,-.113),(x,.912*s,-.113),.116,'graphite',10)
group('SkidLiftDeck')
export_parts('campus_infra')
