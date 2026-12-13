# Airport Empire — Batch 04: Airport Expansion & Commercial Facilities

Modular low-poly 3D asset pack containing 25 validated assets across terminal expansion buildings, commercial retail/dining facilities, and commercial/cargo/VIP aircraft in editable `.blend` and Godot 4.8-ready `.glb` formats.

## Validated Asset Manifest (25/25)

### Buildings (10)
| ID | Code | Display Name | Dimensions (W × H × D m) | Sub-Parts | Triangles |
|---|---|---|---|---|---|
| 01 | `Bldg_Secondary_Terminal` | Secondary Terminal | 36.8 × 11.0 × 25.9 | 8 | 96 |
| 02 | `Bldg_International_Terminal` | International Terminal | 54.0 × 13.2 × 34.3 | 10 | 120 |
| 03 | `Bldg_Aircraft_Hangar` | Aircraft Hangar | 44.0 × 16.6 × 38.0 | 8 | 156 |
| 04 | `Bldg_Cargo_Terminal` | Cargo Terminal | 34.6 × 10.4 × 22.8 | 12 | 144 |
| 05 | `Bldg_Maintenance_Building` | Maintenance Building | 22.0 × 8.5 × 16.0 | 7 | 84 |
| 06 | `Bldg_Fire_Station` | Fire Station | 24.0 × 10.6 × 16.0 | 8 | 96 |
| 07 | `Bldg_Fuel_Depot` | Fuel Depot | 26.0 × 7.6 × 18.0 | 9 | 552 |
| 08 | `Bldg_Administration_Building` | Administration Building | 24.0 × 14.2 × 17.6 | 7 | 84 |
| 09 | `Bldg_Airport_Hotel` | Airport Hotel | 28.0 × 22.0 × 20.1 | 8 | 96 |
| 10 | `Bldg_Parking_Garage` | Parking Garage | 36.3 × 14.4 × 24.2 | 15 | 180 |

### Commercial Facilities (10)
| ID | Code | Display Name | Dimensions (W × H × D m) | Sub-Parts | Triangles |
|---|---|---|---|---|---|
| 11 | `Comm_Coffee_Shop` | Coffee Shop | 6.40 × 3.38 × 4.70 | 6 | 72 |
| 12 | `Comm_Fast_Food_Restaurant` | Fast Food Restaurant | 8.20 × 3.60 × 5.40 | 6 | 72 |
| 13 | `Comm_Airport_Restaurant` | Airport Restaurant | 10.50 × 3.77 × 7.00 | 6 | 72 |
| 14 | `Comm_Convenience_Store` | Convenience Store | 7.00 × 3.38 × 5.00 | 6 | 72 |
| 15 | `Comm_Duty_Free_Shop` | Duty-Free Shop | 11.00 × 3.80 × 7.40 | 7 | 84 |
| 16 | `Comm_Gift_Shop` | Gift Shop | 6.80 × 3.38 × 4.80 | 6 | 108 |
| 17 | `Comm_Vending_Machine` | Vending Machine | 1.15 × 2.04 × 0.94 | 5 | 60 |
| 18 | `Comm_Premium_Lounge` | Premium Lounge | 12.00 × 3.77 × 8.00 | 7 | 84 |
| 19 | `Comm_Retail_Shop` | Retail Shop | 8.00 × 3.58 × 5.60 | 6 | 72 |
| 20 | `Comm_Restaurant_Seating_Set` | Restaurant Seating Set | 1.35 × 0.91 × 1.69 | 15 | 180 |

### Aircraft (5)
| ID | Code | Display Name | Dimensions (W × H × D m) | Sub-Parts | Triangles |
|---|---|---|---|---|---|
| 21 | `Air_Regional_Jet` | Regional Jet | 26.2 × 7.6 × 29.0 | 19 | 852 |
| 22 | `Air_Narrowbody_Passenger` | Narrowbody Passenger Aircraft | 36.0 × 11.8 × 39.5 | 19 | 852 |
| 23 | `Air_Widebody_Passenger` | Widebody Passenger Aircraft | 61.2 × 17.5 × 64.0 | 19 | 852 |
| 24 | `Air_Cargo_Aircraft` | Cargo Aircraft | 64.7 × 18.2 × 68.0 | 22 | 1076 |
| 25 | `Air_Business_Jet` | Business Jet | 19.7 × 6.1 × 21.0 | 19 | 852 |

## Package Layout
- `Assets/Blender/` — 25 editable Blender 4.x `.blend` files
- `Assets/GLB/` — 25 validated glTF 2.0 binary `.glb` files
- `Assets/Textures/` — 4 PBR surface maps (Albedo Surface, Roughness, Metallic, Normal)
- `Blender_Scripts/generate_batch.py` — Standalone `bpy` procedural generator & exporter
- `Godot/Import_Instructions.md` — Godot 4.8 setup, physics, and GDScript spawner guide
- `Godot/Asset_Catalog.json` — Complete JSON manifest with bounding boxes & mesh statistics
- `Previews/asset_preview.png` — 25-asset isometric overview render sheet
- `ANTIGRAVITY_IMPORT_PROMPT.txt` — Automated scene import & terminal layout prompt
