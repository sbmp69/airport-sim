# Airport Empire Batch 01 — Blender asset generator
# Run from Blender's Scripting workspace. Creates one .blend per asset and exports GLB.
import bpy, math, os
from mathutils import Vector

OUTPUT_ROOT = bpy.path.abspath("//AirportEmpire_Batch01_Blender_Output")
os.makedirs(OUTPUT_ROOT, exist_ok=True)

COL = {
 "concrete":(0.68,0.71,0.72,1),"asphalt":(0.12,0.15,0.18,1),
 "white":(0.92,0.93,0.90,1),"glass":(0.15,0.48,0.60,1),
 "blue":(0.16,0.36,0.55,1),"navy":(0.08,0.17,0.25,1),
 "yellow":(0.96,0.70,0.16,1),"green":(0.35,0.55,0.34,1),
 "red":(0.72,0.20,0.16,1),"metal":(0.48,0.54,0.58,1),
 "dark":(0.10,0.12,0.14,1),"orange":(0.88,0.42,0.12,1)
}
def material(name, color):
 m=bpy.data.materials.new(name); m.diffuse_color=COL[color]; return m
M={k:material("AE_"+k,k) for k in COL}
def clear():
 bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
 for d in bpy.data.collections:
  if d.name=="Collection": bpy.data.collections.remove(d)
def finish(obj,name,color):
 obj.name=name; obj.data.materials.append(M[color]); return obj
def cube(name,loc,scale,color):
 bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object
 o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 return finish(o,name,color)
def cyl(name,loc,radius,depth,color,vertices=12,rot=None):
 bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc, rotation=rot or (0,0,0))
 return finish(bpy.context.object,name,color)
def uv(name,loc,radius,color):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=4, radius=radius, location=loc)
 return finish(bpy.context.object,name,color)
def cone(name,loc,radius,depth,color):
 bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=radius, radius2=0, depth=depth, location=loc)
 return finish(bpy.context.object,name,color)
def export_asset(name):
 # Select all current asset objects and save one native .blend plus GLB.
 bpy.ops.object.select_all(action='SELECT')
 bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUTPUT_ROOT,name+".blend"))
 bpy.ops.export_scene.gltf(filepath=os.path.join(OUTPUT_ROOT,name+".glb"), export_format='GLB', use_selection=True)
def terminal():
 cube("Terminal_Main_Volume",(0,4,0),(34,8,13),"white")
 cube("Terminal_Roof",(0,8.6,0),(36,1.2,14),"blue")
 cube("Terminal_Front_Glazing",(0,4.4,6.72),(30,4.8,.35),"glass")
 cube("Terminal_Roof_Sign_Band",(0,9.5,-1),(13,1.5,5),"navy")
 cube("Terminal_Sign",(0,10.35,-1),(18,.5,4),"yellow")
 cube("Entrance_Canopy",(0,1.2,8.2),(16,2,3),"metal")
 for x in [-7,-3,3,7]: cube("Canopy_Column",(x,1.2,8.2),(.35,2.4,.35),"metal")
 for x in [-13,-9,-5,5,9,13]: cube("Facade_Window",(x,4.2,6.95),(1.5,2.4,.25),"glass")
def tower():
 cube("Tower_Base",(0,.5,0),(8,1,8),"concrete")
 cube("Tower_Shaft",(0,9,0),(3.2,17,3.2),"white")
 cube("Control_Cabin",(0,19,0),(7,3.2,7),"navy")
 cube("Cabin_Roof",(0,21,0),(7.5,.8,7.5),"metal")
 cube("Front_Glazing",(0,19,3.58),(6.6,1.8,.18),"glass")
 cube("Side_Glazing",(3.58,19,0),(.18,1.8,6.6),"glass")
 cyl("Antenna",(0,22,0),.25,2,"metal")
def aircraft():
 # Fuselage aligned along local Z; nose points +Z.
 cyl("Fuselage",(0,2,0),.72,18,"white",16)
 # cylinder vertical Z is correct; wings cross X.
 cube("Main_Wing",(0,1.8,0),(25,.45,4.2),"blue")
 cube("Vertical_Tail",(0,3.1,-8.2),(1,3.8,2.2),"blue")
 cube("Horizontal_Tail",(0,2.6,-7.8),(10,.35,2.4),"white")
 for x in [-5.2,5.2]:
  cyl("Engine_Nacelle",(x,2,0),.62,2.2,"metal",12,(math.pi/2,0,0))
  cyl("Propeller_Hub",(x,2,1.45),.1,1,"dark",10)
  for a in range(3):
   bpy.ops.mesh.primitive_cube_add(size=1,location=(x,2,2.05))
   o=bpy.context.object; o.dimensions=(.12,1.8,.22); o.rotation_euler[1]=a*2*math.pi/3
   bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); finish(o,"Propeller_Blade","dark")
 for x in [-1.3,1.3]:
  cyl("Landing_Gear",(x,.5,2.2),.22,1.1,"dark",8)
  cyl("Landing_Wheel",(x,.15,2.2),.35,.22,"dark",10,(math.pi/2,0,0))
 for side in [-.72,.72]:
  for z in [-5.5,-4.1,-2.7,-1.3,0.1,1.5,2.9,4.3,5.7]:
   uv("Passenger_Window",(side,2,z),.12,"glass")
def runway():
 cube("Runway_Surface",(0,-.15,0),(18,.25,90),"asphalt")
 cube("Left_Edge_Line",(-8.4,.02,0),(.45,.08,90),"white")
 cube("Right_Edge_Line",(8.4,.02,0),(.45,.08,90),"white")
 for z in range(-40,45,10): cube("Centerline_Dash",(0,.03,z),(.55,.08,4),"white")
 for x in [-5,-3,-1,1,3,5]: cube("Threshold_Marking",(x,.03,-40),(.65,.08,5),"white")
def taxiway():
 cube("Taxiway_Surface",(0,-.12,0),(10,.22,30),"asphalt")
 cube("Taxiway_Left_Edge",(-4.65,.02,0),(.25,.08,30),"yellow")
 cube("Taxiway_Right_Edge",(4.65,.02,0),(.25,.08,30),"yellow")
 cube("Taxiway_Centerline",(0,.03,0),(.25,.08,26),"yellow")
def apron():
 cube("Apron_Surface",(0,-.2,0),(65,.35,42),"concrete")
 for x in [-22,-7,8,23]:
  cube("Stand_Side_Line",(x,.02,-1),(.25,.08,23),"yellow")
  cube("Stand_Stop_Line",(x+4.5,.02,10),(9,.08,.25),"yellow")
def stand():
 cube("Stand_Surface",(0,-.15,0),(24,.25,28),"concrete")
 cube("Stand_Left",(-10,.02,0),(.25,.08,24),"yellow")
 cube("Stand_Right",(10,.02,0),(.25,.08,24),"yellow")
 cube("Stand_Centerline",(0,.02,0),(.25,.08,24),"yellow")
 cube("Stop_Bar",(0,.02,11),(20,.08,.25),"yellow")
def checkin():
 cube("Counter_Base",(0,.6,0),(5,1.2,1.5),"blue")
 cube("Counter_Top",(0,1.28,0),(5.3,.18,1.7),"white")
 for x in [-1.6,1.6]: cube("Monitor",(x,1.95,-.45),(.7,1,.12),"dark")
def seating():
 for x in [-2.4,-.8,.8,2.4]:
  cube("Seat",(x,.8,0),(1.25,.25,1.1),"blue")
  cube("Backrest",(x,1.35,-.48),(1.25,1.1,.22),"blue")
  cyl("Chair_Leg",(x-.48,.4,0),.08,.8,"metal",8)
  cyl("Chair_Leg",(x+.48,.4,0),.08,.8,"metal",8)
def light():
 cyl("Light_Pole",(0,2.5,0),.16,5,"metal",10)
 cube("Light_Head",(0,5.05,0),(1.5,.25,.7),"yellow")
 uv("Light_Lens",(0,4.9,.2),.25,"white")
def windsock():
 cyl("Windsock_Mast",(0,2.5,0),.1,5,"red",8)
 cyl("Mast_Base",(0,.1,0),.16,.2,"metal",10)
 cone("Windsock_Cone",(0,4.1,0),.45,1.8,"orange")
def gate():
 cube("Gate_Desk",(0,.55,0),(3.4,1.1,1.4),"navy")
 cube("Desk_Top",(0,1.18,0),(3.6,.16,1.6),"white")
 cube("Gate_Monitor",(0,1.75,-.45),(.9,.8,.12),"dark")
 cube("Gate_Sign",(0,2.35,-.45),(2.4,.35,.12),"blue")
def jetbridge():
 cube("Terminal_Connector",(0,1.6,0),(5,3.2,5),"white")
 cube("Bridge_Corridor",(8,2.3,0),(12,2.8,3.2),"white")
 cube("Bridge_Roof",(8,3.85,0),(12,.25,3.5),"blue")
 cube("Aircraft_Hood",(15,1.7,0),(2.4,3.4,3.8),"metal")
 cube("Support_Rail",(8,.18,-1.45),(11,.18,.18),"metal")

ASSETS = [
 ("STR-001_Main_Terminal",terminal),("STR-004_Control_Tower",tower),
 ("ACR-001_Regional_Turboprop",aircraft),("GRD-001_Runway_Segment",runway),
 ("GRD-004_Taxiway_Segment",taxiway),("GRD-007_Apron",apron),
 ("GRD-008_Aircraft_Parking_Stand",stand),("INT-001_Checkin_Counter",checkin),
 ("INT-006_Terminal_Seating_Row",seating),("GRD-009_Airport_Light",light),
 ("PRP-015_Windsock",windsock),("INT-005_Boarding_Gate_Desk",gate),
 ("STR-005_Jet_Bridge",jetbridge)
]
for name, build in ASSETS:
 clear(); build(); export_asset(name)
 print("Created",name)
print("Finished. Files saved to",OUTPUT_ROOT)
