# Motion subassemblies referenced by the runtime animation graph
box((0,0,0),(2.79,.082,.114),'yellow',.036,1)
for x in (-1.331,0,1.331):
    rod((x,-.053,0),(x,.053,0),.077,'iron',12)
    rod((x,-.062,0),(x,.062,0),.038,'satin',10)
group('Scissor')
box((0,0,0),(2.288,.327,.16),'yellow')
for x in (-.89,.89):
    box((x,0,-.261),(.069,.071,.496),'dark')
    rod((x,-.21,.062),(x,.21,.062),.101,'graphite',12)
box((0,0,-.431),(1.99,.092,.081),'iron')
group('Carrier')
box((0,0,.181),(3.282,1.945,.162),'dark')
box((0,0,.278),(3.126,1.897,.036),'yellow')
for s in (-1,1):
    box((0,s*.949,.654),(3.211,.082,.731),'iron')
    for j in range(4):
        x=(j-1.5)*.79
        box((x,s*.956,.646),(.678,.091,.532),'blue')
group('Pallet')
# Supported zone signs, reversible from either aisle
for s in (-1,1):
    box((s*8.91,0,2.677),(.091,.164,5.354),'dark')
    box((s*8.91,0,.548),(.128,.189,1.096),'safety')
    box((s*8.91,0,.052),(.294,.341,.104),'iron')
box((0,0,4.534),(19.936,.121,1.421),'dark')
box((0,0,3.841),(19.935,.143,.08),'yellow')
group('Banner')
# Control desk operator in a seated pose, facing -Y.
for s in (-1,1):
    rod((s*.12,.01,.579),(s*.12,-.372,.56),.09,'navy',9,.082)
    rod((s*.12,-.372,.56),(s*.12,-.39,.102),.083,'navy',9,.064)
    box((s*.12,-.44,.073),(.144,.268,.125),'black',.041)
    rod((s*.213,0,1.084),(s*.287,-.05,.893),.069,'navy',9,.061)
    rod((s*.287,-.05,.893),(s*.218,-.348,.913),.059,'navy',9,.042)
    ball((s*.218,-.367,.913),(.053,.071,.032),'skin',8,5)
lathe((0,0,0),(0,0,1),[(.581,.181),(.756,.196),(1.071,.223),(1.172,.133)],'lime',10)
for z in (.723,.834):rod((0,0,z),(0,0,z+.024),.21,'white',10)
rod((0,0,1.131),(0,0,1.237),.074,'skin')
ball((0,-.018,1.303),(.107,.117,.153),'skin')
lathe((0,0,1.368),(0,0,1),[(0,.126),(.058,.125),(.093,.095),(.119,.043)],'white',12)
rod((0,-.036,1.359),(0,-.036,1.378),.148,'white',14)
group('Technician')
# Operator consoles, tooling board, live line graphs and keyboard deck.
for x in (-.441,.441):
    for j in range(6):
        box((x-.159,.054,.122-j*.051),(.242,.012,.021),'blue' if j%3 else 'cell')
    for j in range(10):
        hh=.08+.085*(1+sin(j*1.449+x))*.62
        box((x+.029+j*.028,.054,-.131+hh*.5),(.022,.012,hh),'green' if j<7 else 'yellow')
    box((x,.278,-.271),(.461,.178,.021),'graphite')
    for j in range(4):box((x,.214+j*.036,-.256),(.383,.018,.013),'fog')
group('Monitor')
# Optical coordinate measurement gantry.
for x in (-1.461,1.461):
    box((x,0,.529),(.121,.216,1.059),'white')
    box((x,0,.246),(.283,.329,.484),'iron',.03)
box((0,0,1.041),(3.052,.214,.211),'white',.019)
box((0,-.114,1.038),(2.922,.017,.058),'blue')
box((.176,-.15,.95),(.354,.219,.471),'dark',.027)
rod((.176,-.169,.788),(.176,-.169,.297),.052,'satin')
rod((.176,-.169,.336),(.176,-.169,.183),.022,'chrome')
ball((.176,-.169,.171),(.041,.041,.041),'red')
box((0,0,.091),(2.247,1.117,.147),'satin',.042)
for i in range(4):box(((i-1.5)*.503,0,.178),(.432,.897,.054),'blue')
group('Metrology')
# Pit rollers at both ends of the marriage lifter.
for s in (-1,1):
    for j in range(9):
        x=(2.344+j*.3125)*s
        rod((x,-1.026,.485),(x,1.026,.485),.075,'chrome',12)
    box((3.592*s,0,.266),(2.796,2,.093),'black')
    for t in (-1,1):
        box((3.592*s,1.082*t,.376),(2.796,.17,.296),'graphite')
        box((3.592*s,1.168*t,.468),(2.796,.02,.029),'yellow')
        for x in (2.392,4.655):box((x*s,1.02*t,.132),(.151,.174,.264),'iron')
group('PitRollers')
# Regulated 800V leak/insulation test head
lathe((0,0,0),(0,0,1),[(0,.078),(.102,.083),(.139,.111),(.348,.104),(.392,.061)],'orange',14)
rod((0,0,.211),(0,0,.282),.106,'black',12)
rod((0,0,.381),(0,0,.621),.036,'graphite',10)
group('TestHead')
export_parts('extras')
