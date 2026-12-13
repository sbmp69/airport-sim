# Airport Empire Batch 02 — Ground Support Vehicle Generator
import bpy, math, os
from mathutils import Vector
OUT=bpy.path.abspath("//AirportEmpire_Batch02_Blender_Output")
os.makedirs(OUT,exist_ok=True)
COL={"white":(.92,.93,.90,1),"blue":(.16,.36,.55,1),"navy":(.08,.17,.25,1),
"yellow":(.96,.70,.16,1),"orange":(.88,.42,.12,1),"red":(.72,.20,.16,1),
"metal":(.48,.54,.58,1),"dark":(.10,.12,.14,1),"glass":(.15,.48,.60,1),
"rubber":(.04,.05,.06,1),"gray":(.45,.49,.52,1),"green":(.35,.55,.34,1)}
M={}
for k,c in COL.items():
 m=bpy.data.materials.new("AE_"+k);m.diffuse_color=c;M[k]=m
def clear():
 bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def finish(n,c):
 o=bpy.context.object;o.name=n;o.data.materials.append(M[c]);return o
def cube(n,loc,dim,c):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.dimensions=dim
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return finish(n,c)
def cyl(n,loc,r,d,c,verts=12,rot=(0,0,0)):
 bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=d,location=loc,rotation=rot);return finish(n,c)
def wheel_pair(x,z,y=.42,r=.4):
 cyl("Tyre",(x,y,z),r,.28,"rubber",12,(0,math.pi/2,0))
 cyl("Hub",(x,y,z),r*.48,.30,"metal",12,(0,math.pi/2,0))
def save(n):
 bpy.ops.object.select_all(action='SELECT')
 bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,n+".blend"))
 bpy.ops.export_scene.gltf(filepath=os.path.join(OUT,n+".glb"),export_format='GLB',use_selection=True)
def pushback():
 cube("Tug_Chassis",(0,.95,0),(3.4,1.25,2.1),"yellow")
 cube("Driver_Cabin",(-.72,1.85,-.05),(1.5,1.45,1.8),"blue")
 cube("Windshield",(-.72,2.05,.88),(1.25,.85,.08),"glass")
 cube("Rear_Window",(-.72,2.05,-.88),(1.25,.85,.08),"glass")
 cube("Tow_Lift",(1.25,1.3,0),(.8,.35,1.6),"yellow")
 cube("Tow_Coupler",(1.7,1.1,0),(.45,.5,1.3),"metal")
 for x in [-1.05,1.15]:wheel_pair(x,1.05)
def tractor():
 cube("Tractor_Chassis",(0,.92,0),(3.6,1.15,1.8),"green")
 cube("Cabin",(-.9,1.75,0),(1.5,1.4,1.7),"white")
 cube("Windshield",(-.9,1.9,.87),(1.2,.8,.08),"glass")
 cube("Rear_Hitch",(1.35,1.25,0),(.7,.35,1.5),"yellow")
 for x in [-1.15,1.25]:wheel_pair(x,.9,.43,.4)
def baggage_train():
 cube("Tow_Frame",(0,.75,0),(2.2,.8,1.5),"blue")
 for i,z in enumerate([-2.3,-4.7,-7.1]):
  cube("Cart_Body",(0,.95,z),(2.7,.85,2.0),"yellow")
  cube("Cart_Rim",(0,1.48,z),(2.9,.18,2.15),"metal")
  cube("Load_Bed",(0,1.55,z),(2.2,.12,1.6),"dark")
  for x in [-.95,.95]:wheel_pair(x,z+1.0,.42,.32)
  cube("Tow_Bar",(0,.65,z+1.65),(.18,.18,1.2),"metal")
def belt_loader():
 cube("Loader_Chassis",(0,.75,0),(3.8,.7,1.7),"yellow")
 cube("Operator_Console",(-1.2,1.2,0),(1.2,.4,1.4),"blue")
 cube("Conveyor_Belt",(1,2,0),(1,.18,7.2),"dark")
 cube("Conveyor_Edge_A",(1,2.13,.85),(1.05,.2,7.3),"metal")
 cube("Conveyor_Edge_B",(1,2.13,-.85),(1.05,.2,7.3),"metal")
 cube("Top_Platform",(3,2,0),(1.2,.35,1.2),"yellow")
 for x in [-1.25,1.25]:wheel_pair(x,.85,.38,.34)
 for x in [.2,2.4]:cyl("Support",(x,1,0),.09,1.8,"metal",8)
def bus():
 cube("Bus_Body",(0,2,0),(10,2.8,3),"white")
 cube("Window_Band",(0,2.65,1.52),(9.5,1.5,.12),"glass")
 cube("Window_Band",(0,2.65,-1.52),(9.5,1.5,.12),"glass")
 cube("Front_Windshield",(4.9,2.25,0),(1.8,1.65,.12),"glass")
 cube("Roof",(0,3.55,0),(9.8,.3,3.1),"blue")
 cube("Passenger_Door",(-3.8,2.5,1.6),(.2,1.5,.12),"dark")
 for x in [-3.5,3.5]:wheel_pair(x,1.5,.55,.55)
def stairs():
 cube("Stair_Chassis",(0,.35,0),(2.8,.45,2.4),"metal")
 cube("Stair_Support",(0,1.5,-.2),(2,2,1.8),"blue")
 cube("Stair_Ramp",(0,2.8,1.8),(2,.2,7),"metal")
 cube("Stair_Treads",(0,3,1.8),(2.1,.18,7.2),"dark")
 for i in range(9):cube("Stair_Step",(0,1+i*.22,-1.2+i*.36),(2,.18,.55),"yellow")
 for x in [-1.15,1.15]:cube("Hand_Rail",(x,2,1.8),(.12,2.4,.12),"white")
 for x in [-.9,.9]:wheel_pair(x,1.2,.38,.32)
def catering():
 cube("Truck_Chassis",(0,1,0),(5,1.5,2.2),"white")
 cube("Driver_Cab",(-1.55,2.55,0),(1.7,1.8,2),"blue")
 cube("Cab_Windshield",(-1.55,2.7,1.02),(1.5,1,.08),"glass")
 cube("Catering_Box",(1,2.75,0),(3,2.1,2.15),"white")
 cube("Roof_Lift",(1,3.9,0),(1.2,.2,1.3),"metal")
 for x in [-1.5,1.5]:wheel_pair(x,1.1,.4,.4)
def tanker():
 cube("Truck_Chassis",(0,.8,0),(5.4,1,2),"white")
 cube("Driver_Cab",(-1.9,2,0),(1.6,1.7,1.9),"blue")
 cube("Windshield",(-1.9,2.15,.97),(1.4,.9,.08),"glass")
 cyl("Fuel_Tank",(.75,2,0),1,3.8,"white",16,(0,0,math.pi/2))
 cube("Tank_Walkway",(.75,3,0),(1,.25,2.1),"yellow")
 cube("Fuel_Hose_Reel",(2.4,1.4,0),(.6,.8,.2),"red")
 for x in [-2,1.8]:wheel_pair(x,1,.38,.4)
def firetruck():
 cube("Fire_Chassis",(0,1.15,0),(6,1.7,2.4),"red")
 cube("Fire_Cab",(-1.8,2.55,0),(2,1.9,2.2),"white")
 cube("Fire_Windshield",(-1.8,2.7,1.12),(1.7,1,.08),"glass")
 cube("Equipment_Body",(1,2.5,0),(3.4,1.4,2.2),"red")
 cube("Roof_Ladder",(1,3.35,0),(3,.22,.5),"metal")
 cyl("Water_Cannon",(1.2,3.55,0),.18,2.8,"metal",10,(0,0,math.pi/2))
 for x in [-2,2]:wheel_pair(x,1.2,.42,.48)
def van():
 cube("Van_Body",(0,1,0),(4.4,1.6,2),"white")
 cube("Van_Cab",(-1.35,2.6,0),(1.7,1.8,1.9),"blue")
 cube("Van_Windshield",(-1.35,2.75,1),(1.5,1,.08),"glass")
 cube("Service_Stripe",(.8,1.85,0),(2.3,.3,2.1),"orange")
 for x in [-1.4,1.4]:wheel_pair(x,1,.38,.4)
ASSETS=[("VEH-001_Pushback_Tug",pushback),("VEH-002_Baggage_Tractor",tractor),
("VEH-003_Baggage_Cart_Train",baggage_train),("VEH-004_Belt_Loader",belt_loader),
("VEH-005_Airport_Passenger_Bus",bus),("VEH-006_Passenger_Boarding_Stairs",stairs),
("VEH-007_Catering_Truck",catering),("VEH-008_Aircraft_Fuel_Tanker",tanker),
("VEH-009_Airport_Fire_Truck",firetruck),("VEH-010_Airport_Service_Van",van)]
for name,fn in ASSETS:
 clear();fn();save(name);print("Generated",name)
print("Done:",OUT)
