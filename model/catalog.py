# Keep editable parts in a spaced-out library. The master and the animation share mesh datablocks.
import bpy
from mathutils import Vector
lib=bpy.data.scenes['EV04 - Final Assembly']
groups={}
def asset_name(obj):
    return obj.name
for o in sorted(lib.objects,key=asset_name):
    if not o.get('ev04'):continue
    key=o.name[3:]
    if key.startswith('D_'):key=key[2:]
    if key in ('Walls','WallServices'):key='Walls'
    if key in ('Roof','Pillars','RoofEquipment'):key='Roof'
    if key in ('AisleMarks','Floor'):key='Floor'
    if key in ('Overhead','CraneRail','CraneTrolley'):key='Overhead'
    if key in ('Shell','DoorL0','DoorL1','DoorR0','DoorR1','Glass','Seats','Cockpit','DriveF','DriveR','Shield','Cooler','Pack'):key='Car'
    if key in ('Wheel','Brake','Disc'):key='Wheel'
    groups.setdefault(key,[]).append(o)
x=0.0
y=0.0
row=0.0
for key,obs in sorted(groups.items()):
    pts=[v for o in obs for v in o.bound_box]
    lo=[min(pt[k] for pt in pts) for k in range(3)]
    hi=[max(pt[k] for pt in pts) for k in range(3)]
    w=max(1.6,hi[0]-lo[0])
    d=max(2,hi[1]-lo[1])
    if x+w>48:
        x=0
        y+=row+2.0
        row=0
    for o in obs:
        o.location=(x-lo[0],y-lo[1],-lo[2])
        o.select_set(False)
    row=max(d,row)
    x+=w+1.8
print('Model library',len(groups),'assemblies')
