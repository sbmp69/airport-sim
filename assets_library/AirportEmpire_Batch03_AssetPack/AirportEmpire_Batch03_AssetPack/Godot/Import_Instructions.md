# Godot 4.8 Import & Setup Instructions — Airport Empire Batch 03

## 1. Directory Placement
1. Copy `Assets/GLB/` and `Assets/Textures/` into your Godot 4.8 project under:
   `res://assets/airport_empire/batch_03/`
2. Copy `Godot/Asset_Catalog.json` into `res://data/catalogs/batch_03_catalog.json` for runtime spawning and metadata lookup.

## 2. Scene Import Settings (`.glb`)
All 22 `.glb` files use **glTF 2.0 binary** format with **1.0 meter = 1 Godot unit**, **Y-Up**, and origin centered at ground level (`Y = 0.0`).
- **Root Type**: Set to `CharacterBody3D` for the 12 `Char_*` assets and `StaticBody3D` (or `AnimatableBody3D` for conveyors/carousels) for the 10 `Equip_*` assets.
- **Meshes -> Physics**:
  - Characters (`Char_*`): Attach a `CapsuleShape3D` (`radius = 0.26m`, `height = 1.75m`, offset `Y = 0.875m`).
  - Equipment (`Equip_*`): Enable **Generate Physics -> Convex** or **Trimesh Static** on structural hulls (`Counter_Base`, `Tunnel_Body`, `Main_Desk_Hull`, etc.).

## 3. Character Rigging & Retargeting (`Skeleton3D` / `AnimationTree`)
Each character (`Char_01` through `Char_12`) is built in a clean A-pose with discrete anatomical sub-nodes (`Pelvis`, `Torso_Lower`, `Torso_Chest`, `Neck`, `Head`, `UpperArm_L/R`, `Forearm_L/R`, `Hand_L/R`, `Thigh_L/R`, `Shin_L/R`, `Foot_L/R`) plus role props (`Suitcase_Body`, `Briefcase`, `Mop_Handle`, etc.):
1. Bind a standard `Skeleton3D` (`Humanoid` BoneMap) in Blender or Godot's **SkeletonProfileHumanoid** retargeter.
2. Parent role-specific props (`Backpack`, `Handheld_Wand`, `Clipboard_Tablet`) to `BoneAttachment3D` nodes (`Spine2`, `RightHand`, `LeftHand`).

## 4. Shared PBR Texture Assignment
To add micro-surface detail across terminal equipment and uniforms:
1. Open the imported `StandardMaterial3D` slots (`Mat_<Asset>_Primary`, `Secondary`, `Accent`, `Trim`).
2. Assign:
   - **Roughness Texture**: `T_AirportBatch03_Roughness.png`
   - **Metallic Texture**: `T_AirportBatch03_Metallic.png` (for steel/chrome equipment parts)
   - **Normal Map**: `T_AirportBatch03_Normal.png` (enable Normal Map, scale `0.35`)

## 5. Runtime Catalog Loader Example (GDScript — Godot 4.8)
```gdscript
extends Node

var catalog: Dictionary = {}

func _ready() -> void:
	var file := FileAccess.open("res://data/catalogs/batch_03_catalog.json", FileAccess.READ)
	if file:
		catalog = JSON.parse_string(file.get_as_text())

func instantiate_asset(asset_code: String) -> Node3D:
	var path := "res://assets/airport_empire/batch_03/GLB/%s.glb" % asset_code
	var packed: PackedScene = load(path)
	return packed.instantiate() as Node3D
```
