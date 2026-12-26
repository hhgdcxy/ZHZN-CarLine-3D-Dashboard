# Upholstery stations in metres. The two LODs share cross sections so that the
# pull seams lie on the cushions, including at the rolled leading edge.
palette({'nappa':('eee4d2',.52),'insert':('c6b69e',.66),
         'piping':('93765b',.58),'backing':('313438',.45,.08)})
# Backrest: (height, lumbar face x, half-width, bolster rise, thickness).
back_sections=[(.487,.031,.192,.015,.164),(.523,.042,.236,.026,.195),
    (.576,.05,.26,.042,.226),(.653,.036,.266,.057,.236),
    (.751,.004,.254,.052,.223),(.892,-.03,.245,.037,.211),
    (1.00,-.058,.255,.033,.206),(1.053,-.077,.251,.022,.193),
    (1.091,-.091,.223,.014,.178),(1.114,-.107,.187,.01,.147),
    (1.119,-.134,.146,.004,.096)]
# Squab: (longitudinal x, central height, half-width, bolster rise, thickness).
base_sections=[(-.17,.474,.18,.012,.072),(-.131,.527,.233,.026,.136),
    (-.054,.537,.25,.046,.156),(.064,.537,.262,.053,.154),
    (.205,.548,.267,.046,.161),(.297,.557,.265,.031,.165),
    (.34,.548,.255,.023,.147),(.365,.527,.228,.012,.117),
    (.371,.494,.194,.003,.064)]
# Sample at joint lines. Rounded shoulders turn into the underside at index 7.
wrap=[(0,.0,0),(.42,-.033,.06),(.62,-.061,.11),(.659,-.059,.26),
      (.764,-.029,.83),(.852,-.044,1),(.937,-.113,.79),(.987,-.245,.43),
      (1,-.49,0),(.968,-.76,0),(.864,-.915,0),(.534,-.986,0),(0,-1,0)]
def upholstery_point(x,y,section,idx,side,back,offset=0):
    a,b,w,h,d=section
    u,v,q=wrap[idx]
    f=b+v*d+q*h+offset
    return (x+f,y+side*u*w,a) if back else (x+a,y+side*u*w,f)
def cushion(x,y,sections,back):
    rows=[]
    for s in sections:
        rows.append([upholstery_point(x,y,s,i,1,back) for i in range(13)] +
                    [upholstery_point(x,y,s,i,-1,back) for i in range(11,0,-1)])
    # Shared vertices give continuous normals across colour and material seams.
    rings=[[vertex(v) for v in row] for row in rows]
    for a,b in zip(rings,rings[1:]):
        for i in range(24):
            j=(i+1)%24
            channel=min(i,23-i)
            m='insert' if channel<2 else 'nappa' if channel<8 else 'backing'
            face((a[i],a[j],b[j],b[i]),m,True,not back)
    face(rings[0],'backing',False,back)
    face(rings[-1],'nappa',False,not back)
# Separate head restraint with a curved neck pad and rolled corners.
head_sections=[(1.134,-.19,.092,.038),(1.14,-.188,.118,.054),(1.15,-.183,.133,.066),
    (1.179,-.178,.148,.081),(1.237,-.185,.152,.086),
    (1.281,-.201,.143,.078),(1.295,-.205,.134,.072),(1.304,-.208,.119,.064),(1.312,-.209,.088,.043)]
def head_section(x,y,section,angle,offset=0):
    z,xc,w,d=section
    power=lambda a:math.copysign(abs(a)**.66,a)
    return (x+xc+(d+offset)*power(cos(angle)),y+(w+offset)*power(sin(angle)),z)
def seat(x,y,side):
    cushion(x,y,base_sections,False)
    cushion(x,y,back_sections,True)
    for v in (-1,1):
        rod((x-.173,y+v*.077,1.083),(x-.182,y+v*.077,1.166),.008,'chrome',10)
    surf([[head_section(x,y,s,i*pi/14) for i in range(28)] for s in head_sections],'nappa',True,True,True)
    box((x+.022,y-side*.264,.516),(.071,.041,.103),'black',.012,1)
    box((x+.022,y-side*.264,.569),(.06,.039,.009),'red',.004)
