# Airport Empire — Batch 01 Asset Pack

This pack contains 12 separate stylized low-poly GLB assets generated for Godot 4.8.

## Included
- STR-001_Main_Terminal.glb
- STR-004_Control_Tower.glb
- ACR-001_Regional_Turboprop.glb
- GRD-001_Runway_Segment.glb
- GRD-004_Taxiway_Segment.glb
- GRD-007_Apron.glb
- GRD-008_Aircraft_Parking_Stand.glb
- INT-001_Checkin_Counter.glb
- INT-006_Terminal_Seating_Row.glb
- GRD-009_Airport_Light.glb
- PRP-015_Windsock.glb
- INT-005_Boarding_Gate_Desk.glb
- STR-005_Jet_Bridge.glb

## Import
Copy the `glb` folder into your Godot project's `assets/3d/` directory.
Godot imports GLB files automatically. Open each asset and inspect scale, materials, pivots and orientation.

## Blender source generation
The `blender_scripts` folder contains a Blender Python script that creates a separate `.blend` file for each asset using procedural geometry. Run it inside Blender using:
Blender > Scripting > Open > build_batch01_blend_files.py > Run Script.

The script saves `.blend` files and exports GLB files into the output folder configured at the top of the script.

## Important
These are first-pass stylized procedural assets, not final art-polished production models. Inspect them in Blender and Godot, especially the aircraft proportions, runway orientation and jet bridge alignment, before using them in gameplay.
