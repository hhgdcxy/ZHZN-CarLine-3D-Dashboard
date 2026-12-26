# Adult plant operators in work trousers, gloves and high-visibility PPE.
# Keep silhouettes cheap at line distance. Close fittings live in a separate LOD.
palette({'uniform':('26394b',.64),'visor':('30414b',.22,.53),'hiVis':('c1dd35',.55),
         'tape':('d3ded9',.29,.27),'sole':('191e28',.68),'badge':('22588a',.32,.27)})
def section_stack(sections,m,n=12):
    rows=[]
    for x,y,z,w,d in sections:
        rows.append([(x+w*cos(i*2*pi/n),y+d*sin(i*2*pi/n),z) for i in range(n)])
    surf(rows,m,True,True,True)

def employee(seated=False):
    tag='Technician' if seated else 'Operator'
    dz=-.323 if seated else 0
    for s in (-1,1):
        x=.113*s
        fy=-.399 if seated else s*.051
        section_stack([(x,fy-.049,.017,.084,.154),(x,fy-.051,.05,.087,.157),
                       (x,fy-.047,.087,.084,.151),(x,fy-.016,.127,.08,.112),
                       (x,fy,.151,.071,.082)],'sole',10)
        if seated:
            rod((x,.016,.584),(x,-.366,.56),.091,'uniform',10,.087)
            section_stack([(x,fy,.093,.07,.079),(x,fy,.171,.072,.074),
                           (x,-.382,.363,.08,.079),(x,-.363,.556,.088,.086),
                           (x,-.363,.601,.07,.067)],'uniform',10)
        else:
            section_stack([(x,fy,.112,.071,.075),(x,fy,.148,.079,.084),
                           (x,fy,.237,.076,.079),(x,fy*.82,.376,.082,.086),
                           (x,fy*.71-.024,.498,.085,.099),(x,fy*.59,.637,.09,.102),
                           (x*.94,.004,.823,.097,.116),(x*.76,.006,.947,.098,.108)],
                          'uniform',10)
        rod((x,fy,.218),(x,fy,.245),.079,'tape',10)
    section_stack([(0,.018,.833+dz,.179,.12),(0,.01,.945+dz,.198,.128),
                   (0,.007,1.03+dz,.176,.118)],'uniform')
    chest=[(.928,.217,.157),(.974,.208,.151),(1.04,.184,.131),(1.169,.181,.125),
           (1.306,.202,.142),(1.399,.216,.127),(1.443,.174,.109),(1.474,.084,.081)]
    section_stack([(0,0,z+dz,w,d) for z,w,d in chest],'hiVis',16)
    def vest(z):
        for (a,w,d),(b,W,D) in zip(chest,chest[1:]):
            if z<=b:
                t=(z-a)/(b-a)
                return w+(W-w)*t,d+(D-d)*t
    for z0 in (1.034,1.122):
        section_stack([(0,0,z+dz,w+.003,d+.003) for z in (z0,z0+.035) for w,d in [vest(z)]],'tape',16)
    for s in (-1,1):
        for v in (-1,1):
            rows=[]
            for z in (1.153,1.169,1.306,1.399,1.443):
                w,d=vest(z)
                rows.append([((w+.002)*s*sin(t),(d+.003)*v*cos(t),z+dz) for t in (.435,.659)])
            surf(rows,'tape',False,False,True,v*s>0)
        shoulder=(s*.182,0,1.388+dz)
        elbow=(s*.269,-.057,1.164+dz)
        wrist=(s*(.218 if seated else .155),-.321 if seated else -.268,(.919 if seated else 1.133))
        pipe([shoulder,(s*.209,-.012,1.366+dz),(s*.232,-.026,1.321+dz),
              (s*.258,-.044,1.245+dz),elbow],.068,'uniform',10)
        rod(elbow,wrist,.063,'uniform',10,.046)
        q=Vector(wrist)
        r=(q-Vector(elbow)).normalized()
        rod(q-r*.019,q+r*.016,.047,'sole',10)
        section_stack([(q.x,q.y-.027,q.z-.041,.033,.04),(q.x,q.y-.041,q.z-.014,.044,.067),
                       (q.x,q.y-.04,q.z+.028,.043,.06),(q.x,q.y-.03,q.z+.047,.026,.031)],'white',9)
    if not seated:
        box((0,-.323,1.145),(.306,.187,.021),'graphite',.014,2,Matrix.Rotation(.41,3,'X'))
    rod((0,0,1.418+dz),(0,0,1.567+dz),.068,'skin',12)
    section_stack([(0,-.047,1.495+dz,.051,.066),(0,-.033,1.529+dz,.081,.098),
                   (0,-.02,1.595+dz,.103,.116),(0,-.016,1.677+dz,.104,.115),
                   (0,-.009,1.748+dz,.087,.093)],'skin',14)
    # Wrap-around eye protection, hard hat shell and forward lip.
    section_stack([(0,-.075,1.6+dz,.098,.057),(0,-.076,1.621+dz,.109,.07),
                   (0,-.072,1.65+dz,.109,.073)],'visor',14)
    section_stack([(0,-.015,1.671+dz,.127,.137),(0,-.014,1.706+dz,.126,.135),
                   (0,-.012,1.755+dz,.108,.115),(0,-.011,1.79+dz,.079,.086),
                   (0,-.01,1.803+dz,.041,.047)],'white',16)
    section_stack([(0,-.042,1.667+dz,.134,.171),(0,-.04,1.68+dz,.134,.169)],'white',16)
    group(tag)
    # Close-up kit: boot soles, side pockets, ID, taped zipper, hard hat ridges,
    # safety goggles, mask and the live-check tablet outside the production cell.
    for s in (-1,1):
        fy=-.399 if seated else s*.051
        x=s*.113
        section_stack([(x,fy-.049,.004,.085,.155),(x,fy-.048,.026,.086,.157)],'rubber',12)
        for j in range(3):
            y=fy-.115+j*.023
            box((x,y,.108+j*.009),(.103,.008,.006),'graphite')
        if not seated:
            box((s*.207,.018+.025*s,.714),(.036,.143,.17),'navy',.019,0)
            box((s*.224,.018+.025*s,.779),(.014,.143,.045),'uniform',.008,0)
            rod((s*.23,.018+.025*s,.775),(s*.234,.018+.025*s,.775),.009,'nickel',8)
        box((s*.049,-.138,1.624+dz),(.077,.018,.049),'titanium',.015,1)
        box((s*.049,-.149,1.625+dz),(.071,.011,.04),'visor',.012,1)
        rod((s*.085,-.126,1.637+dz),(s*.105,.015,1.639+dz),.006,'gasket',8)
        pipe([(s*.038,-.145,1.705+dz),(s*.038,-.119,1.758+dz),(s*.039,-.069,1.792+dz),
              (s*.04,-.011,1.802+dz),(s*.039,.059,1.783+dz),(s*.038,.099,1.727+dz)],.008,'white',6)
        beam((s*.083,-.067,1.579+dz),(s*.104,.024,1.626+dz),.007,.004,'fog')
    section_stack([(0,-.066,1.498+dz,.047,.043),(0,-.097,1.535+dz,.082,.054),
                   (0,-.101,1.589+dz,.089,.056),(0,-.113,1.611+dz,.052,.036)],'fog',12)
    box((0,-.148,1.708+dz),(.069,.012,.023),'badge',.005,1)
    pipe([(0,-d-.003,z+dz) for z,w,d in chest[:-1]],.004,'uniform',5)
    box((-.049,-.142,1.303+dz),(.068,.009,.093),'white',.007,1)
    for j in range(3):
        box((-.049,-.147,1.333+dz-j*.027),(.056,.003,.019 if j==0 else .006),'badge')
    if not seated:
        rot=Matrix.Rotation(.41,3,'X')
        origin=Vector((0,-.323,1.145))
        box(origin+rot@Vector((0,0,.011)),(.276,.161,.004),'screen',.008,2,rot)
        for j in range(4):
            yy=-.056+j*.036
            box(origin+rot@Vector((.043,yy,.014)),(.133,.007,.002),'cell',0,2,rot)
            box(origin+rot@Vector((-.085,yy,.014)),(.019,.016,.002),'green',0,2,rot)
    group('D_'+tag)
