# Airport Empire — Batch 02: Ground Support Vehicles

Contains 10 separate stylized procedural GLB assets:
- VEH-001 Pushback Tug
- VEH-002 Baggage Tractor
- VEH-003 Baggage Cart Train
- VEH-004 Belt Loader
- VEH-005 Airport Passenger Bus
- VEH-006 Passenger Boarding Stairs
- VEH-007 Catering Truck
- VEH-008 Aircraft Fuel Tanker
- VEH-009 Airport Fire Truck
- VEH-010 Airport Service Van

## Godot
Copy `glb/` into `res://assets/3d/vehicles/`. Godot imports GLB automatically.
Inspect scale, orientation, pivots, materials and bounds before use.

## Blender source
Run `blender_scripts/build_batch02_blend_files.py` in Blender's Scripting workspace.
It creates one editable `.blend` and one `.glb` per vehicle in
`AirportEmpire_Batch02_Blender_Output` beside the script/project location.

These are first-pass stylized procedural models. They are not rigged or animated.
Check vehicle wheel placement and geometry in Blender/Godot before gameplay use.
