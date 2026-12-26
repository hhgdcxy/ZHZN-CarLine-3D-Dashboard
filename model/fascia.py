# Continuous side-to-bumper stations. The outermost section of either bumper
# is identical to the last side panel. Both near and far optics use this surface.
shoulder_profile=((0,-.05),(.055,-.032),(.21,-.021),(.56,-.006),
                  (.83,.003),(.91,0),(1,-.031),(1.029,-.071))
def side_row(x,side,offset=0):
    z0=arch(x)
    z1=belt(x)
    return [(x,side*(width(x)+offset+dy),z0+(z1-z0)*k if k<=1 else z1+.025)
            for k,dy in shoulder_profile]
def end_section(sign):
    depths=(.037,.065,.071,.065,.084,.082,.063,.029) if sign>0 else (.032,.06,.074,.059,.068,.068,.075,.047)
    return [(z,y,d) for (x,y,z),d in zip(side_row(2.46*sign,1),depths)]
def fascia(sign,y,z,depth=0):
    profile=end_section(sign)
    for (a,w0,d0),(b,w1,d1) in zip(profile,profile[1:]):
        if z<=b:
            t=max(0,(z-a)/(b-a))
            w=w0+(w1-w0)*t
            d=d0+(d1-d0)*t
            break
    else:
        _,w,d=profile[-1]
    return (sign*(2.46+d*(1-(y/w)**4)+depth),y,z)
def band(sign,ys,curve,m,depth):
    rows=[]
    for y in ys:
        h,t=curve(y)
        rows.append([fascia(sign,y,h-t,depth),fascia(sign,y,h+t,depth)])
    surf(rows,m,False,False,True,sign>0)
def lamp_level(sign,y):
    k=abs(y)/.67
    return (.627+.019*k*k-.012*k**4) if sign>0 else (.807+.029*k*k-.011*k**4)
def mark(sign,side,x):
    # Sweep the corner into the thin daytime running light / tail fin.
    k=(2.46-abs(x))/.487
    return (x,side*(width(x)+.002),lamp_level(sign,.67)+belt(x)-belt(sign*2.46)+.009*k)
def bumper(sign):
    h=belt(sign*2.46)
    rows=[]
    us=series(-1,1,30)
    for k in us:
        rows.append([fascia(sign,k*w,z) for z,w,d in end_section(sign)])
    surf(rows,'paint',False,False,True,sign>0)
    # Fold back to the lid. No holes at the crest or overlap with the return.
    surf([[(sign*2.46,k*(width(sign*2.46)-.071),top(sign*2.46)-(top(sign*2.46)-h-.025)*abs(k)**2.7),
           rows[j][-1]] for j,k in enumerate(us)],'paint',False,False,True,sign<0)
    # Lower splitter / rear valance follows the rounded corners.
    rows=[]
    for u in us:
        y=u*.622
        a=2.535-.072*u**4
        rows.append([(sign*(a-.299),y,.148),(sign*(a-.029),y,.146),
                     (sign*a,y,.161),(sign*(a-.002),y,.191),(sign*(a-.097),y,.207)])
    surf(rows,'graphite',False,False,True,sign>0)
    for s in (-1,1):
        pipe([mark(sign,s,x*sign) for x in series(1.973,2.46,13)],.021,'black',8)
        pipe([(x,y+.014*s,z+.005) for x,y,z in [mark(sign,s,x*sign) for x in series(2.025,2.46,13)]],
             .009,'ice' if sign>0 else 'ruby',8)
    ys=series(-width(2.46*sign)-.002,width(2.46*sign)+.002,42)
    band(sign,ys,lambda y:(lamp_level(sign,y)-.007,.019+.021*(abs(y)/.67)**3),'black',.0038)
    band(sign,ys,lambda y:(lamp_level(sign,y)+.004,.005+.003*abs(y)),
         'ice' if sign>0 else 'ruby',.007)
    if sign>0:
        band(1,series(-.532,.532,34),lambda y:(.312-.014*(y/.532)**2,.081*(1-.37*(y/.532)**8)),'black',.006)
    else:
        band(-1,series(-.613,.613,40),lambda y:(.244+.038*(y/.613)**4,.058+.021*(y/.613)**4),'graphite',.003)
    plate_z=.412 if sign>0 else .502
    box((2.531*sign,0,plate_z),(.031,.473,.128),'graphite',.017,0)
    box((2.549*sign,0,plate_z),(.009,.444,.108),'black',.009,0)
