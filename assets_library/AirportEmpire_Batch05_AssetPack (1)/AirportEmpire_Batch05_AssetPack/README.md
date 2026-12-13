# Airport Empire — Batch 05: Advanced Airport Operations

Optimized low-poly 3D asset pack containing 30 validated operational assets across airside ground-support vehicles, runway/taxiway/apron infrastructure modules, and ramp operational equipment in editable `.blend` and Godot 4.8-ready `.glb` formats.

## Validated Asset Manifest (30/30)

### Vehicles (10)
| ID | Code | Display Name | Dimensions (W × H × D m) | Sub-Parts | Triangles |
|---|---|---|---|---|---|
| 01 | `Veh_Water_Service_Truck` | Water Service Truck | 2.71 × 2.43 × 6.94 | 11 | 336 |
| 02 | `Veh_Lavatory_Service_Truck` | Lavatory Service Truck | 2.71 × 2.38 × 6.62 | 11 | 388 |
| 03 | `Veh_Cargo_Loader` | Cargo Loader | 3.28 × 3.41 × 8.40 | 10 | 264 |
| 04 | `Veh_Aircraft_Maintenance_Truck` | Aircraft Maintenance Truck | 2.81 × 3.59 × 7.09 | 12 | 348 |
| 05 | `Veh_Deicing_Truck` | De-icing Truck | 2.90 × 4.33 × 8.12 | 12 | 384 |
| 06 | `Veh_Airport_Ambulance` | Airport Ambulance | 2.58 × 2.83 × 6.09 | 11 | 336 |
| 07 | `Veh_Airport_Police_Vehicle` | Airport Police Vehicle | 2.20 × 1.75 × 4.95 | 8 | 240 |
| 08 | `Veh_Aircraft_Catering_Lift` | Aircraft Catering Lift Truck | 2.85 × 4.53 × 8.34 | 12 | 348 |
| 09 | `Veh_Passenger_Shuttle_Van` | Passenger Shuttle Van | 2.44 × 2.69 × 6.90 | 8 | 240 |
| 10 | `Veh_Airport_Operations_Vehicle` | Airport Operations Vehicle | 2.28 × 2.01 × 5.20 | 8 | 240 |

### Airport Infrastructure (10)
| ID | Code | Display Name | Dimensions (W × H × D m) | Sub-Parts | Triangles |
|---|---|---|---|---|---|
| 11 | `Infra_Runway_Threshold_Markings` | Runway Threshold Markings | 30.00 × 0.06 × 36.00 | 11 | 132 |
| 12 | `Infra_Runway_Centerline_Lights` | Runway Centerline Lights | 0.44 × 0.06 × 12.44 | 6 | 180 |
| 13 | `Infra_Runway_Edge_Lights` | Runway Edge Lights | 0.40 × 0.48 × 12.40 | 9 | 408 |
| 14 | `Infra_Taxiway_Intersection` | Taxiway Intersection | 24.00 × 0.04 × 24.00 | 6 | 72 |
| 15 | `Infra_Holding_Position_Markings` | Holding Position Markings | 23.40 × 0.66 × 4.50 | 6 | 72 |
| 16 | `Infra_Aircraft_Deicing_Pad` | Aircraft De-icing Pad | 42.00 × 2.25 × 46.00 | 5 | 60 |
| 17 | `Infra_Cargo_Apron` | Cargo Apron | 48.00 × 0.10 × 44.00 | 5 | 60 |
| 18 | `Infra_Remote_Aircraft_Stand` | Remote Aircraft Stand | 40.00 × 4.15 × 44.00 | 5 | 60 |
| 19 | `Infra_Airport_Perimeter_Fence` | Airport Perimeter Fence | 6.00 × 2.84 × 0.37 | 8 | 180 |
| 20 | `Infra_Airport_Service_Road` | Airport Service Road | 8.00 × 0.06 × 16.00 | 6 | 72 |

### Operational Equipment (10)
| ID | Code | Display Name | Dimensions (W × H × D m) | Sub-Parts | Triangles |
|---|---|---|---|---|---|
| 21 | `Equip_Traffic_Cones` | Traffic Cones | 1.48 × 0.74 × 0.38 | 9 | 324 |
| 22 | `Equip_Safety_Barriers` | Safety Barriers | 4.12 × 0.97 × 0.56 | 4 | 48 |
| 23 | `Equip_Ground_Marshall_Wands` | Ground Marshall Wands | 0.34 × 0.58 × 0.05 | 6 | 240 |
| 24 | `Equip_Baggage_Containers` | Baggage Containers | 3.40 × 1.62 × 1.56 | 8 | 96 |
| 25 | `Equip_Cargo_Pallets` | Cargo Pallets | 3.22 × 1.55 × 2.48 | 4 | 48 |
| 26 | `Equip_Aircraft_Wheel_Chocks` | Aircraft Wheel Chocks | 0.76 × 0.22 × 0.65 | 5 | 60 |
| 27 | `Equip_Fire_Extinguishers` | Fire Extinguishers | 0.86 × 1.04 × 0.48 | 6 | 224 |
| 28 | `Equip_Ground_Power_Unit` | Ground Power Unit | 1.80 × 1.49 × 3.15 | 8 | 240 |
| 29 | `Equip_Aircraft_AC_Unit` | Aircraft Air Conditioning Unit | 1.98 × 1.81 × 3.41 | 8 | 284 |
| 30 | `Equip_Aircraft_Tow_Bar` | Aircraft Tow Bar | 0.72 × 0.36 × 4.28 | 6 | 252 |

## Package Layout
- `Assets/Blender/` — 30 editable Blender 4.x `.blend` files
- `Assets/GLB/` — 30 validated glTF 2.0 binary `.glb` files
- `Assets/Textures/` — 4 PBR surface maps (Albedo Detail, Roughness, Metallic, Normal)
- `Blender_Scripts/generate_batch.py` — Standalone `bpy` procedural generator & exporter
- `Godot/Import_Instructions.md` — Godot 4.8 setup, physics, and GDScript spawner guide
- `Godot/Asset_Catalog.json` — Complete JSON manifest with bounding boxes & mesh statistics
- `Previews/asset_preview.png` — 30-asset isometric overview render sheet
- `ANTIGRAVITY_IMPORT_PROMPT.txt` — Automated scene import & airside operations layout prompt
