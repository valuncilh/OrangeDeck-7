from pathlib import Path
import json, cadquery as cq, trimesh
from geometry import build
ROOT=Path(__file__).resolve().parent.parent
class CQ:
    @staticmethod
    def box(l,w,h,x,y,z): return cq.Workplane('XY').box(l,w,h,centered=(True,True,False)).val().translate((x,y,z))
    @staticmethod
    def rr(l,w,h,r,x,y,z): return cq.Workplane('XY').box(l,w,h,centered=(True,True,False)).edges('|Z').fillet(r).val().translate((x,y,z))
    @staticmethod
    def cyl(r,h,x,y,z): return cq.Solid.makeCylinder(r,h,cq.Vector(x,y,z))
    @staticmethod
    def fuse(a,b): return a.fuse(b).clean()
    @staticmethod
    def cut(a,b): return a.cut(b).clean()
    @staticmethod
    def compound(s): return cq.Compound.makeCompound(s)
p=json.loads((ROOT/'Source/parameters.json').read_text())
parts,refs,meta=build(p,CQ)
board=cq.importers.importStep(str(ROOT/'Reference/opi3b_v21_board.step')).vals()
board=[v.rotate((0,0,0),(1,0,0),90).translate(tuple(meta['pcb_origin'])) for v in board]
refs['OrangePi_V21']=CQ.compound(board)
colors={'Front_Bezel':(0.78,0.72,0.59),'Mounting_Tray':(.34,.35,.34),'Rear_Shell':(.19,.21,.22),'Clamp_L':(.28,.30,.31),'Clamp_R':(.28,.30,.31),'LCD_Glass':(.045,.07,.08),'LCD_PCB':(.09,.29,.48),'LCD_Standoffs':(.70,.48,.18),'LCD_Connectors':(.65,.67,.69),'SBC_Base':(.13,.14,.15),'Heatsink_Approx':(.14,.15,.16),'Fan_Approx':(.19,.2,.21),'OrangePi_V21':(.12,.38,.48),'Connector_Keepouts':(.85,.55,.15),'Cable_HDMI':(.95,.68,.18),'Cable_TOUCH':(.16,.65,.95),'External_Plug_Access':(.7,.3,.7)}
assembly=cq.Assembly(name='OrangeDeck_R2')
report={'meta':meta,'parts':{},'intersections':{},'notes':['Reference model V2.1, physical revision not confirmed. Cooling and LCD connector geometry approximate. No hardware fit test.']}
for name,shape in {**parts,**refs}.items():
    
    if name not in ('Connector_Keepouts','External_Plug_Access'): assembly.add(shape,name=name,color=cq.Color(*colors[name]))
    cq.exporters.export(shape,str(ROOT/'CAD'/f'{name}.step'))
    if name in parts:
        cq.exporters.export(shape,str(ROOT/'STL'/f'{name}.stl'),tolerance=.08,angularTolerance=.12)
        b=shape.BoundingBox(); report['parts'][name]={'valid':shape.isValid(),'solids':len(shape.Solids()),'volume_mm3':round(shape.Volume(),2),'bbox_mm':[round(b.xlen,2),round(b.ylen,2),round(b.zlen,2)]}
        mesh=trimesh.load(str(ROOT/'STL'/f'{name}.stl'),force='mesh')
        report['parts'][name].update(stl_watertight=bool(mesh.is_watertight),stl_winding_consistent=bool(mesh.is_winding_consistent),stl_volume_mm3=round(float(mesh.volume),2))
for name,shape in parts.items():
    for name2,shape2 in {**parts,**refs}.items():
        if name2=='External_Plug_Access' or name==name2 or (name2 in parts and list(parts).index(name2)<=list(parts).index(name)): continue
        try:
            v=shape.intersect(shape2).Volume()
            if v>0.05:report['intersections'][name+' / '+name2]=round(v,2)
        except Exception as e: report['intersections'][name+' / '+name2]=str(e)
for n in ('Cable_HDMI','Cable_TOUCH'):
    for m in ('OrangePi_V21','Heatsink_Approx','Fan_Approx','SBC_Base','External_Plug_Access'):
        v=refs[n].intersect(refs[m]).Volume()
        if v>0.05:report['intersections'][n+' / '+m]=round(v,2)
v=refs['Cable_HDMI'].intersect(refs['Cable_TOUCH']).Volume()
if v>0.05:report['intersections']['Cable_HDMI / Cable_TOUCH']=round(v,2)
v=parts['Rear_Shell'].intersect(refs['External_Plug_Access']).Volume()
if v>0.05:report['intersections']['Rear_Shell / External_Plug_Access']=round(v,2)
report['total_print_volume_cm3']=round(sum(v['volume_mm3'] for v in report['parts'].values())/1000,2)
report['notes']+=['Cable envelopes: rectilinear approximations, not exact purchased cables; bend radii and installation sequence not verified. Plug insertion access check covers USB-C/audio only. USB stack mapping from owner photo; check actual PCB.']
assembly.save(str(ROOT/'CAD/OrangeDeck_R2.step'))
(ROOT/'validation.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
