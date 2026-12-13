# Godot 4.8 Import & Integration Guide — Airport Empire Batch 05

## 1. Directory Placement
1. Copy `Assets/GLB/` and `Assets/Textures/` into:
   `res://assets/airport_empire/batch_05/`
2. Copy `Godot/Asset_Catalog.json` into:
   `res://data/catalogs/batch_05_catalog.json`

## 2. glTF 2.0 (`.glb`) Import Settings
All 30 models are authored in metric scale (**1.0 unit = 1.0 meter**), **Y-Up**, with origin pivots at floor/pavement level (`Y = 0.0`) and forward direction oriented along `+Z`.
- **Vehicles (`Veh_*`, 10 assets)**:
  - Set Root Type to `CharacterBody3D` or `VehicleBody3D` for apron pathfinding and stand servicing.
  - Attach `ConvexPolygonShape3D` or `BoxShape3D` colliders; lift/boom sub-meshes (`Main_Roller_Deck`, `Elevated_Work_Platform`, `Telescopic_Spray_Boom`, `Refrigerated_Van_Body`) are separated nodes for vertical height animation.
- **Airport Infrastructure (`Infra_*`, 10 assets)**:
  - Set Root Type to `StaticBody3D` or `Node3D` (for flush markings/lights).
  - Modular road/runway segments (`15m`–`48m`) tile cleanly along `X`/`Z` grid increments.
- **Operational Equipment (`Equip_*`, 10 assets)**:
  - Set Root Type to `RigidBody3D` (for cones, wheel chocks, extinguishers) or `AnimatableBody3D` (for towed GPU, ACU, ULD containers, and tow bar).

## 3. Shared PBR Texture Setup
Assign the 4 maps in `Assets/Textures/` to the imported `StandardMaterial3D` slots (`Primary`, `Secondary`, `Accent`, `Trim`):
- **Albedo**: `T_AirportBatch05_Albedo_Detail.png`
- **Roughness**: `T_AirportBatch05_Roughness.png`
- **Metallic**: `T_AirportBatch05_Metallic.png`
- **Normal Map**: `T_AirportBatch05_Normal.png` (Normal scale `0.35`)

## 4. GDScript Runtime Spawner (Godot 4.8)
```gdscript
extends Node

var catalog: Dictionary = {}

func _ready() -> void:
	var f := FileAccess.open("res://data/catalogs/batch_05_catalog.json", FileAccess.READ)
	if f:
		catalog = JSON.parse_string(f.get_as_text())

func spawn_ops_asset(asset_code: String, world_pos: Vector3) -> Node3D:
	var scene: PackedScene = load("res://assets/airport_empire/batch_05/GLB/%s.glb" % asset_code)
	var instance := scene.instantiate() as Node3D
	instance.position = world_pos
	return instance
```
