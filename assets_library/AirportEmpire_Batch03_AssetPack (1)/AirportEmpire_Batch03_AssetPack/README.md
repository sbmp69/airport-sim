# Airport Empire — Batch 03: Terminal Interiors & Airport People

Complete 22-asset production pack containing 12 rig-ready airport characters and 10 human-scaled terminal interior equipment props in both editable `.blend` and validated `.glb` formats.

## Asset Manifest (22/22 Validated)

### Characters (12)
| ID | Code | Display Name | Dimensions (W × H × D m) | Parts | Triangles |
|---|---|---|---|---|---|
| 01 | `Char_General_Passenger` | General Passenger | 0.59 × 1.72 × 0.39 | 20 | 864 |
| 02 | `Char_Passenger_With_Suitcase` | Passenger With Suitcase | 0.82 × 1.72 × 0.34 | 21 | 876 |
| 03 | `Char_Business_Passenger` | Business Passenger | 0.66 × 1.74 × 0.41 | 21 | 876 |
| 04 | `Char_VIP_Passenger` | VIP Passenger | 0.59 × 1.73 × 0.27 | 21 | 876 |
| 05 | `Char_Airport_Manager` | Airport Manager | 0.60 × 1.76 × 0.29 | 21 | 876 |
| 06 | `Char_CheckIn_Agent` | Check-in Agent | 0.57 × 1.67 × 0.26 | 21 | 876 |
| 07 | `Char_Security_Officer` | Security Officer | 0.61 × 1.84 × 0.39 | 22 | 940 |
| 08 | `Char_Ground_Staff` | Ground Staff | 0.59 × 1.73 × 0.28 | 22 | 888 |
| 09 | `Char_Baggage_Handler` | Baggage Handler | 0.59 × 1.77 × 0.28 | 21 | 928 |
| 10 | `Char_Pilot` | Pilot | 0.71 × 1.83 × 0.31 | 22 | 940 |
| 11 | `Char_Cabin_Crew` | Cabin Crew | 0.57 × 1.71 × 0.26 | 21 | 928 |
| 12 | `Char_Cleaner` | Cleaner | 0.71 × 1.69 × 0.27 | 22 | 940 |

### Terminal Equipment (10)
| ID | Code | Display Name | Dimensions (W × H × D m) | Parts | Triangles |
|---|---|---|---|---|---|
| 13 | `Equip_Enhanced_CheckIn_Counter` | Enhanced Check-in Counter | 2.36 × 1.44 × 1.00 | 6 | 72 |
| 14 | `Equip_Security_Scanner` | Security Scanner | 3.40 × 1.50 × 1.24 | 7 | 136 |
| 15 | `Equip_Metal_Detector` | Metal Detector | 1.04 × 2.25 × 0.76 | 6 | 72 |
| 16 | `Equip_Terminal_Seating_Cluster` | Terminal Seating Cluster | 2.50 × 0.89 × 0.56 | 15 | 180 |
| 17 | `Equip_Baggage_Claim_Carousel` | Baggage Claim Carousel | 6.20 × 1.43 × 3.40 | 4 | 48 |
| 18 | `Equip_Baggage_Conveyor` | Baggage Conveyor | 3.20 × 0.83 × 0.95 | 7 | 84 |
| 19 | `Equip_Flight_Info_Display` | Flight Information Display | 2.76 × 2.60 × 0.56 | 6 | 72 |
| 20 | `Equip_Airport_Info_Desk` | Airport Information Desk | 3.00 × 2.20 × 1.56 | 5 | 60 |
| 21 | `Equip_Immigration_Counter` | Immigration Counter | 1.80 × 2.35 × 1.52 | 6 | 72 |
| 22 | `Equip_Staff_Workstation` | Staff Workstation | 1.76 × 1.25 × 0.96 | 7 | 84 |

## Directory Structure
- `Assets/Blender/` — 22 editable `.blend` files
- `Assets/GLB/` — 22 validated glTF 2.0 binary `.glb` files
- `Assets/Textures/` — 4 PBR micro-detail maps (Albedo Grain, Roughness, Metallic, Normal)
- `Blender_Scripts/generate_batch.py` — Full `bpy` procedural generator & batch exporter
- `Godot/Import_Instructions.md` — Godot 4.8 import, physics, and rigging guide
- `Godot/Asset_Catalog.json` — Machine-readable asset manifest & bounding-box metadata
- `Previews/asset_preview.png` — 22-asset orthographic isometric render grid
- `ANTIGRAVITY_IMPORT_PROMPT.txt` — Automated scene assembly & import prompt
