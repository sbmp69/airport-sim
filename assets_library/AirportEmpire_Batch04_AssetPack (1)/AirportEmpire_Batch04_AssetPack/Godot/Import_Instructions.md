# Godot 4.8 Import & Integration Guide — Airport Empire Batch 04

## 1. Project Folder Structure
1. Copy `Assets/GLB/` and `Assets/Textures/` into:
   `res://assets/airport_empire/batch_04/`
2. Copy `Godot/Asset_Catalog.json` into:
   `res://data/catalogs/batch_04_catalog.json`

## 2. glTF 2.0 (`.glb`) Import Settings
All 25 models are authored in metric scale (**1.0 unit = 1.0 meter**), **Y-Up**, with origin pivots at floor/runway level (`Y = 0.0`) and primary facades/noses oriented toward `+Z`.
- **Buildings (`Bldg_*`, 10 assets)**:
  - Set Root Type to `StaticBody3D`.
  - Enable **Generate Physics -> Trimesh Static** on structural hulls (`Main_Concourse_Hall`, `Central_Atrium`, `Apron_Slab`, `Parking_Slab_L*`) for accurate apron/interior navmesh baking.
- **Commercial Facilities (`Comm_*`, 10 assets)**:
  - Set Root Type to `StaticBody3D` with **Convex** collision shapes so shops snap cleanly onto terminal floor grids (`1.0m` or `0.5m` grid increments).
- **Aircraft (`Air_*`, 5 assets)**:
  - Set Root Type to `CharacterBody3D` or `AnimatableBody3D` for taxiing, pushback, and takeoff splines.
  - Attach simplified `BoxShape3D` or `ConvexPolygonShape3D` colliders covering fuselage and wingspan clearance.

## 3. Shared PBR Texture Setup
Assign the 4 textures in `Assets/Textures/` to the imported `StandardMaterial3D` slots (`Primary`, `Secondary`, `Accent`, `Trim`):
- **Albedo**: `T_AirportBatch04_Albedo_Surface.png` (as detail/overlay or modulated base)
- **Roughness**: `T_AirportBatch04_Roughness.png`
- **Metallic**: `T_AirportBatch04_Metallic.png` (for aircraft skins, hangar steel, and brushed counters)
- **Normal Map**: `T_AirportBatch04_Normal.png` (Normal scale `0.35`)

## 4. GDScript Runtime Spawner (Godot 4.8)
```gdscript
extends Node

var catalog: Dictionary = {}

func _ready() -> void:
	var f := FileAccess.open("res://data/catalogs/batch_04_catalog.json", FileAccess.READ)
	if f:
		catalog = JSON.parse_string(f.get_as_text())

func spawn_facility(asset_code: String, world_pos: Vector3) -> Node3D:
	var scene: PackedScene = load("res://assets/airport_empire/batch_04/GLB/%s.glb" % asset_code)
	var instance := scene.instantiate() as Node3D
	instance.position = world_pos
	return instance
```
