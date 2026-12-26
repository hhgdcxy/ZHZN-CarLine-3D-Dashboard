# Machined and moulded detail kits, modelled on top of the moving components.
palette({
'rubber':('111318',.86,.03),'nickel':('989da3',.23,.85),'aluminium':('c9d0d6',.31,.74),
'orangeHV':('ff6912',.3,.11),'gasket':('26282d',.56,.2),'titanium':('4a5060',.31,.67),
'carbon':('242931',.37,.21),'lens':('a4c7ea',.117,.75),'rotor':('898783',.42,.72),
'shadow':('13191e',.76),'seam':('322f2b',.6),'fabric':('cdbda0',.69),
'led':('eeffff',.22,.03,1,2.1),'statusBlue':('37abff',.33,.04,1,.95),
'caution':('ffd233',.38,.2),'anodised':('346780',.26,.47)})
def pipe(points,r,m,n=7):
    # Parallel-transport sections support smooth, bent service hoses.
    rows=[]
    ps=[Vector(p) for p in points]
    tangent=(ps[1]-ps[0]).normalized()
    u,v,w=frame(tangent)
    for j,p in enumerate(ps):
        d=(ps[min(len(ps)-1,j+1)]-ps[max(j-1,0)]).normalized()
        v=d.cross(u).normalized()
        u=v.cross(d).normalized()
        rows.append([p+r*(u*cos(k*2*pi/n)+v*sin(k*2*pi/n)) for k in range(n)])
    surf(rows,m,True,True,True)
def bez(a,b,c,d):
    out=[]
    for j in range(19):
        t=j/18;u=1-t
        out.append(Vector(a)*u**3+Vector(b)*3*u*u*t+Vector(c)*3*u*t*t+Vector(d)*t**3)
    return out
def bolt(p,d,r=.019):
    v=Vector(p);w=Vector(d)
    rod(v,v+w*r*.267,r*1.26,'titanium',8)
    rod(v+w*r*.267,v+w*r*.897,r,'nickel',6)
def rivet_ring(c,d,r,n,rad=.013):
    v=Vector(c)
    x,y,w=frame(d)
    for j in range(n):
        a=j*2*pi/n
        bolt(v+r*(x*cos(a)+y*sin(a)),w,rad)
def collar(c,d,w,outer,inner,m,n=24):
    lathe(c,d,[(-w*.5,inner),(-w*.5,outer*.963),(-w*.267,outer),(w*.267,outer),(w*.5,outer*.963),(w*.5,inner),(-w*.5,inner)],m,n,False,False)
def turned(c,d,w,outer,inner,m='nickel',n=40):
    # Separate the two end faces from the curved outer skin so the cylindrical
    # highlights run radially instead of producing a faceted hex-nut appearance.
    b=min(.21*w,(outer-inner)*.34)
    half=w/2
    lathe(c,d,[(-half,outer-b),(-half+b*.29,outer-b*.29),(-half+b,outer),
               (half-b,outer),(half-b*.29,outer-b*.29),(half,outer-b)],m,n,True,False)
    lathe(c,d,[(-half,inner),(-half,outer-b)],m,n,False,False)
    lathe(c,d,[(half,outer-b),(half,inner)],m,n,False,False)
def ribbed(ps,r,m='graphite',bands='iron'):
    pipe(ps,r,m,9)
    for i in range(1,len(ps)-1):
        a=Vector(ps[i]);b=Vector(ps[i+1])
        rod(a,a+(b-a)*.255,r*1.127,bands,9)
