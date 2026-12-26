# EV platform: stamped panels, open frame, cabin, glazing, e-axles and pack.
def spline(x,table):
    if x<=table[0][0]:return table[0][1]
    if x>=table[-1][0]:return table[-1][1]
    for i in range(1,len(table)):
        x1,a=table[i-1];x2,b=table[i]
        if x<=x2:
            x0,f=table[max(0,i-2)];x3,l=table[min(i+1,len(table)-1)]
            k=(x-x1)/(x2-x1)
            return (1-k)**2*((1+2*k)*a+k*(x2-x1)*(b-f)/(x2-x0))+k*k*((3-2*k)*b+(k-1)*(x2-x1)*(l-a)/(x3-x1))
def series(a,b,k):
    return [a+(b-a)*i/k for i in range(k+1)]
def width(x):
    return spline(x,[(-2.47,.67),(-2.31,.836),(-1.9,.956),(-1.48,.975),(-.68,.934),(.51,.933),(1.45,.971),(1.9,.946),(2.28,.853),(2.46,.672)])
def belt(x):
    return spline(x,[(-2.47,.892),(-2.25,.974),(-1.7,.99),(-.95,.971),(.53,.956),(1.42,.926),(2.0,.85),(2.3,.775),(2.46,.691)])
def top(x):
    return spline(x,[(-2.47,.92),(-2.19,1.01),(-1.97,1.04),(-1.54,1.204),(-.97,1.439),(-.39,1.529),(.1,1.532),(.45,1.452),(.86,1.229),(1.26,1.015),(1.54,.96),(2.09,.868),(2.35,.768),(2.46,.713)])
def roofW(x):
    return spline(x,[(-2.47,.612),(-1.97,.798),(-1.05,.696),(-.41,.689),(.2,.68),(.92,.735),(1.37,.806),(1.85,.793),(2.46,.601)])
def arch(x):
    t=abs(abs(x)-1.48)
    return .365+sqrt(max(0,.397**2-t**2)) if t<=.397 else .188
