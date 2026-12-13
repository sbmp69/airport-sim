# Godot 4.8 Import & Integration Guide — Airport Empire Batch 06

## 1. Directory Placement
1. Copy `Assets/GLB/`, `Assets/Textures/`, and `Assets/UI/` into:
   `res://assets/airport_empire/batch_06/`
2. Copy `Godot/Asset_Catalog.json` into:
   `res://data/catalogs/batch_06_catalog.json`

## 2. 3D Environment & Props (`.glb`) Import Settings
All 25 3D objects use **glTF 2.0 binary** format at **1.0 unit = 1.0 meter**, **Y-Up**, with floor-level (`Y = 0.0`) origin pivots:
- **Environment Modules (`Env_*`, 12 assets)**:
  - Modular terrain tiles (`20m × 20m` `Env_Grass_Terrain`, `Env_Airport_Road_Network`, `Env_Parking_Lot_Environment`) snap seamlessly on a `20.0m` world grid.
  - Set `Env_Mountain_Background` and `Env_City_Skyline` to `Node3D` (distant backdrop layer, collision disabled) for zero physics overhead.
- **Airport Props (`Prop_*`, 13 assets)**:
  - Set Root Type to `StaticBody3D` (benches, clocks, planters, signs, bins, ad boards) or `RigidBody3D` / `AnimatableBody3D` (passenger trolleys, luggage trolleys, suitcases, ULD containers) with convex collision shapes.

## 3. Mobile-Optimized UI Icons (`Assets/UI/PNG/` & `Assets/UI/SVG/`)
All 16 HUD/Tycoon icons (`UI_Cash` through `UI_Mission`) are provided as **512×512 transparent RGBA PNGs** and scalable **SVGs**:
- In Godot 4.8 Import Dock, set PNG texture preset to **2D / UI** (`Compress Mode = Lossless` or `VRAM Compressed` with `Mipmaps = Enabled` for crisp downscaling to `64×64` or `96×96` mobile touch targets).
- Assign directly to `TextureRect` or `Button.icon` nodes in your HUD CanvasLayer.

## 4. GDScript Runtime Loader (Godot 4.8)
```gdscript
extends Node

func load_ui_icon(icon_code: String) -> Texture2D:
	return load("res://assets/airport_empire/batch_06/UI/PNG/%s.png" % icon_code) as Texture2D

func spawn_prop(prop_code: String, pos: Vector3) -> Node3D:
	var scene: PackedScene = load("res://assets/airport_empire/batch_06/GLB/%s.glb" % prop_code)
	var inst := scene.instantiate() as Node3D
	inst.position = pos
	return inst
```
