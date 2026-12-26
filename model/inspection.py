# Two freestanding observation bases for station isolation and the product view.
palette({'deck':('7f8993',.58,.16),'rubberEdge':('2f3742',.52,.2),'stageSurface':('9aa6ae',.51,.21),'pinline':('c6d2da',.4,.21)})
box((0,0,-.242),(10.84,8.525,.23),'rubberEdge',.362,2,detail=5)
box((0,0,-.139),(10.794,8.473,.041),'nickel',.33,2,detail=5)
box((0,0,-.079),(10.772,8.452,.119),'deck',.321,2,detail=5)
for s in (-1,1):
    box((0,4.194*s,-.113),(9.883,.062,.037),'caution')
    for y in (1.746,3.932):
        box((0,y*s,-.016),(10.169,.042,.006),'caution')
    box((0,3.844*s,-.017),(9.998,.111,.008),'rubberEdge')
    for i in range(44):
        x=-4.902+i*.228
        box((x,s*3.844,-.012),(.091,.14,.005),'caution',0,2,Matrix.Rotation(.59*s,3,'Z'))
    for j in range(7):
        x=(j-3)*1.636
        bolt((x,s*4.109,-.019),(0,0,1),.018)
        box((x,2.762*s,-.019),(.009,1.933,.003),'titanium')
    for x in (-5.149,5.149):
        box((x,2.81*s,-.017),(.031,2.271,.007),'pinline')
        for y in (.124,1.4,3.897):bolt((x,abs(y)*s,-.018),(0,0,1),.017)
    for k in range(3):
        x=(k-.992)*.12
        box((x,4.223*s,-.079),(.093,.012,.031),'statusBlue')
box((0,0,-.017),(10.756,2.661,.005),'epoxy')
group('StationDeck')
# Chamfered, machined inspection turntable with a graduated edge.
lathe((0,0,0),(0,0,1),[(-.41,3.789),(-.352,3.972),(-.169,3.972),(-.149,3.94)],'rubberEdge',104)
lathe((0,0,0),(0,0,1),[(-.149,3.94),(-.134,3.978),(-.107,3.978)],'caution',104)
lathe((0,0,0),(0,0,1),[(-.107,3.978),(-.098,4),(-.019,4),(-.004,3.98)],'stageSurface',112)
for r,w,m in [(2.852,.014,'pinline'),(3.592,.015,'pinline'),(3.824,.009,'rubberEdge'),(3.952,.034,'titanium')]:
    lathe((0,0,0),(0,0,1),[(0,r),(.001,r-w)],m,112,False,False)
for i in range(120):
    t=i*2*pi/120
    leng=.169 if not i%10 else .079 if not i%5 else .037
    p=3.802-leng*.5
    box((p*cos(t),p*sin(t),.002),(leng,.019 if not i%10 else .009,.003),'caution' if not i%10 else 'titanium',0,2,Matrix.Rotation(t,3,'Z'))
for i in range(-6,7):
    x=i*.405
    w=2*sqrt(2.831**2-x*x)
    box((x,0,-.002),(.005,w,.002),'fog')
    box((0,x,-.002),(w,.005,.002),'fog')
group('InspectionDeck')
export_parts('inspection')
