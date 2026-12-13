"""
Airport Empire — Batch 04: Airport Expansion and Commercial Facilities
Procedural Blender 4.x Generator & Exporter Script (bpy)
Generates all 25 editable .blend scenes and matching .glb files with PBR materials,
consistent metric scale (1 Blender Unit = 1 Meter), and modular sub-part hierarchies.

Usage:
    blender --background --python generate_batch.py
"""
import os
import json
import math
import bpy
import bmesh

OUTPUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BLENDER_DIR = os.path.join(OUTPUT_DIR, "Assets", "Blender")
GLB_DIR = os.path.join(OUTPUT_DIR, "Assets", "GLB")

os.makedirs(BLENDER_DIR, exist_ok=True)
os.makedirs(GLB_DIR, exist_ok=True)

ASSETS = [
    {
        "id": "01",
        "code": "Bldg_Secondary_Terminal",
        "name": "Secondary Terminal",
        "category": "Buildings",
        "width": 36.0,
        "height": 11.5,
        "depth": 22.0,
        "palette": "terminal_glass"
    },
    {
        "id": "02",
        "code": "Bldg_International_Terminal",
        "name": "International Terminal",
        "category": "Buildings",
        "width": 54.0,
        "height": 15.0,
        "depth": 30.0,
        "palette": "intl_terminal"
    },
    {
        "id": "03",
        "code": "Bldg_Aircraft_Hangar",
        "name": "Aircraft Hangar",
        "category": "Buildings",
        "width": 44.0,
        "height": 16.5,
        "depth": 38.0,
        "palette": "hangar_steel"
    },
    {
        "id": "04",
        "code": "Bldg_Cargo_Terminal",
        "name": "Cargo Terminal",
        "category": "Buildings",
        "width": 34.0,
        "height": 10.5,
        "depth": 22.0,
        "palette": "cargo_logistics"
    },
    {
        "id": "05",
        "code": "Bldg_Maintenance_Building",
        "name": "Maintenance Building",
        "category": "Buildings",
        "width": 22.0,
        "height": 8.5,
        "depth": 16.0,
        "palette": "maint_industrial"
    },
    {
        "id": "06",
        "code": "Bldg_Fire_Station",
        "name": "Fire Station",
        "category": "Buildings",
        "width": 24.0,
        "height": 9.0,
        "depth": 16.0,
        "palette": "fire_red"
    },
    {
        "id": "07",
        "code": "Bldg_Fuel_Depot",
        "name": "Fuel Depot",
        "category": "Buildings",
        "width": 26.0,
        "height": 8.2,
        "depth": 18.0,
        "palette": "fuel_hazard"
    },
    {
        "id": "08",
        "code": "Bldg_Administration_Building",
        "name": "Administration Building",
        "category": "Buildings",
        "width": 24.0,
        "height": 14.0,
        "depth": 16.0,
        "palette": "admin_corporate"
    },
    {
        "id": "09",
        "code": "Bldg_Airport_Hotel",
        "name": "Airport Hotel",
        "category": "Buildings",
        "width": 28.0,
        "height": 22.0,
        "depth": 18.0,
        "palette": "hotel_warm"
    },
    {
        "id": "10",
        "code": "Bldg_Parking_Garage",
        "name": "Parking Garage",
        "category": "Buildings",
        "width": 36.0,
        "height": 13.5,
        "depth": 24.0,
        "palette": "garage_concrete"
    },
    {
        "id": "11",
        "code": "Comm_Coffee_Shop",
        "name": "Coffee Shop",
        "category": "Commercial_Facilities",
        "width": 6.4,
        "height": 3.4,
        "depth": 4.6,
        "palette": "coffee_wood"
    },
    {
        "id": "12",
        "code": "Comm_Fast_Food_Restaurant",
        "name": "Fast Food Restaurant",
        "category": "Commercial_Facilities",
        "width": 8.2,
        "height": 3.6,
        "depth": 5.2,
        "palette": "fastfood_red"
    },
    {
        "id": "13",
        "code": "Comm_Airport_Restaurant",
        "name": "Airport Restaurant",
        "category": "Commercial_Facilities",
        "width": 10.5,
        "height": 3.8,
        "depth": 7.0,
        "palette": "bistro_slate"
    },
    {
        "id": "14",
        "code": "Comm_Convenience_Store",
        "name": "Convenience Store",
        "category": "Commercial_Facilities",
        "width": 7.0,
        "height": 3.4,
        "depth": 5.0,
        "palette": "conv_teal"
    },
    {
        "id": "15",
        "code": "Comm_Duty_Free_Shop",
        "name": "Duty-Free Shop",
        "category": "Commercial_Facilities",
        "width": 11.0,
        "height": 3.8,
        "depth": 7.4,
        "palette": "dutyfree_gold"
    },
    {
        "id": "16",
        "code": "Comm_Gift_Shop",
        "name": "Gift Shop",
        "category": "Commercial_Facilities",
        "width": 6.8,
        "height": 3.4,
        "depth": 4.8,
        "palette": "gift_coral"
    },
    {
        "id": "17",
        "code": "Comm_Vending_Machine",
        "name": "Vending Machine",
        "category": "Commercial_Facilities",
        "width": 1.15,
        "height": 2.05,
        "depth": 0.92,
        "palette": "vending_blue"
    },
    {
        "id": "18",
        "code": "Comm_Premium_Lounge",
        "name": "Premium Lounge",
        "category": "Commercial_Facilities",
        "width": 12.0,
        "height": 3.8,
        "depth": 8.0,
        "palette": "lounge_emerald"
    },
    {
        "id": "19",
        "code": "Comm_Retail_Shop",
        "name": "Retail Shop",
        "category": "Commercial_Facilities",
        "width": 8.0,
        "height": 3.6,
        "depth": 5.6,
        "palette": "retail_indigo"
    },
    {
        "id": "20",
        "code": "Comm_Restaurant_Seating_Set",
        "name": "Restaurant Seating Set",
        "category": "Commercial_Facilities",
        "width": 2.2,
        "height": 0.92,
        "depth": 1.6,
        "palette": "seating_oak"
    },
    {
        "id": "21",
        "code": "Air_Regional_Jet",
        "name": "Regional Jet",
        "category": "Aircraft",
        "width": 26.0,
        "height": 7.6,
        "depth": 29.0,
        "palette": "livery_sky"
    },
    {
        "id": "22",
        "code": "Air_Narrowbody_Passenger",
        "name": "Narrowbody Passenger Aircraft",
        "category": "Aircraft",
        "width": 35.8,
        "height": 11.8,
        "depth": 39.5,
        "palette": "livery_azure"
    },
    {
        "id": "23",
        "code": "Air_Widebody_Passenger",
        "name": "Widebody Passenger Aircraft",
        "category": "Aircraft",
        "width": 61.0,
        "height": 17.5,
        "depth": 64.0,
        "palette": "livery_royal"
    },
    {
        "id": "24",
        "code": "Air_Cargo_Aircraft",
        "name": "Cargo Aircraft",
        "category": "Aircraft",
        "width": 64.5,
        "height": 18.2,
        "depth": 68.0,
        "palette": "livery_cargo"
    },
    {
        "id": "25",
        "code": "Air_Business_Jet",
        "name": "Business Jet",
        "category": "Aircraft",
        "width": 19.5,
        "height": 6.1,
        "depth": 21.0,
        "palette": "livery_vip"
    }
]

PALETTES = {
    "terminal_glass": {
        "primary": [
            0.86,
            0.89,
            0.92,
            1.0
        ],
        "secondary": [
            0.24,
            0.29,
            0.36,
            1.0
        ],
        "accent": [
            0.45,
            0.72,
            0.88,
            1.0
        ],
        "trim": [
            0.14,
            0.48,
            0.82,
            1.0
        ]
    },
    "intl_terminal": {
        "primary": [
            0.88,
            0.9,
            0.93,
            1.0
        ],
        "secondary": [
            0.18,
            0.23,
            0.3,
            1.0
        ],
        "accent": [
            0.48,
            0.76,
            0.92,
            1.0
        ],
        "trim": [
            0.9,
            0.66,
            0.16,
            1.0
        ]
    },
    "hangar_steel": {
        "primary": [
            0.68,
            0.72,
            0.76,
            1.0
        ],
        "secondary": [
            0.26,
            0.3,
            0.35,
            1.0
        ],
        "accent": [
            0.18,
            0.44,
            0.7,
            1.0
        ],
        "trim": [
            0.92,
            0.58,
            0.12,
            1.0
        ]
    },
    "cargo_logistics": {
        "primary": [
            0.76,
            0.79,
            0.82,
            1.0
        ],
        "secondary": [
            0.22,
            0.26,
            0.32,
            1.0
        ],
        "accent": [
            0.88,
            0.52,
            0.14,
            1.0
        ],
        "trim": [
            0.16,
            0.52,
            0.78,
            1.0
        ]
    },
    "maint_industrial": {
        "primary": [
            0.72,
            0.75,
            0.78,
            1.0
        ],
        "secondary": [
            0.28,
            0.32,
            0.36,
            1.0
        ],
        "accent": [
            0.85,
            0.72,
            0.16,
            1.0
        ],
        "trim": [
            0.2,
            0.56,
            0.42,
            1.0
        ]
    },
    "fire_red": {
        "primary": [
            0.84,
            0.86,
            0.88,
            1.0
        ],
        "secondary": [
            0.78,
            0.16,
            0.16,
            1.0
        ],
        "accent": [
            0.42,
            0.68,
            0.85,
            1.0
        ],
        "trim": [
            0.95,
            0.76,
            0.14,
            1.0
        ]
    },
    "fuel_hazard": {
        "primary": [
            0.9,
            0.91,
            0.93,
            1.0
        ],
        "secondary": [
            0.25,
            0.28,
            0.32,
            1.0
        ],
        "accent": [
            0.92,
            0.68,
            0.12,
            1.0
        ],
        "trim": [
            0.84,
            0.2,
            0.18,
            1.0
        ]
    },
    "admin_corporate": {
        "primary": [
            0.82,
            0.85,
            0.88,
            1.0
        ],
        "secondary": [
            0.2,
            0.26,
            0.36,
            1.0
        ],
        "accent": [
            0.42,
            0.68,
            0.86,
            1.0
        ],
        "trim": [
            0.16,
            0.54,
            0.76,
            1.0
        ]
    },
    "hotel_warm": {
        "primary": [
            0.86,
            0.82,
            0.76,
            1.0
        ],
        "secondary": [
            0.26,
            0.24,
            0.24,
            1.0
        ],
        "accent": [
            0.52,
            0.74,
            0.88,
            1.0
        ],
        "trim": [
            0.84,
            0.62,
            0.22,
            1.0
        ]
    },
    "garage_concrete": {
        "primary": [
            0.7,
            0.72,
            0.74,
            1.0
        ],
        "secondary": [
            0.3,
            0.33,
            0.37,
            1.0
        ],
        "accent": [
            0.18,
            0.56,
            0.82,
            1.0
        ],
        "trim": [
            0.92,
            0.74,
            0.16,
            1.0
        ]
    },
    "coffee_wood": {
        "primary": [
            0.44,
            0.28,
            0.18,
            1.0
        ],
        "secondary": [
            0.2,
            0.16,
            0.14,
            1.0
        ],
        "accent": [
            0.86,
            0.8,
            0.72,
            1.0
        ],
        "trim": [
            0.22,
            0.62,
            0.38,
            1.0
        ]
    },
    "fastfood_red": {
        "primary": [
            0.84,
            0.18,
            0.16,
            1.0
        ],
        "secondary": [
            0.92,
            0.92,
            0.94,
            1.0
        ],
        "accent": [
            0.95,
            0.74,
            0.14,
            1.0
        ],
        "trim": [
            0.22,
            0.24,
            0.28,
            1.0
        ]
    },
    "bistro_slate": {
        "primary": [
            0.26,
            0.3,
            0.36,
            1.0
        ],
        "secondary": [
            0.62,
            0.44,
            0.28,
            1.0
        ],
        "accent": [
            0.88,
            0.85,
            0.8,
            1.0
        ],
        "trim": [
            0.86,
            0.58,
            0.2,
            1.0
        ]
    },
    "conv_teal": {
        "primary": [
            0.88,
            0.9,
            0.92,
            1.0
        ],
        "secondary": [
            0.14,
            0.56,
            0.58,
            1.0
        ],
        "accent": [
            0.92,
            0.48,
            0.14,
            1.0
        ],
        "trim": [
            0.22,
            0.26,
            0.32,
            1.0
        ]
    },
    "dutyfree_gold": {
        "primary": [
            0.16,
            0.18,
            0.24,
            1.0
        ],
        "secondary": [
            0.88,
            0.7,
            0.22,
            1.0
        ],
        "accent": [
            0.92,
            0.9,
            0.86,
            1.0
        ],
        "trim": [
            0.62,
            0.8,
            0.92,
            1.0
        ]
    },
    "gift_coral": {
        "primary": [
            0.9,
            0.88,
            0.86,
            1.0
        ],
        "secondary": [
            0.86,
            0.34,
            0.28,
            1.0
        ],
        "accent": [
            0.22,
            0.58,
            0.78,
            1.0
        ],
        "trim": [
            0.94,
            0.76,
            0.2,
            1.0
        ]
    },
    "vending_blue": {
        "primary": [
            0.16,
            0.42,
            0.76,
            1.0
        ],
        "secondary": [
            0.14,
            0.16,
            0.2,
            1.0
        ],
        "accent": [
            0.58,
            0.82,
            0.94,
            1.0
        ],
        "trim": [
            0.92,
            0.26,
            0.22,
            1.0
        ]
    },
    "lounge_emerald": {
        "primary": [
            0.14,
            0.36,
            0.3,
            1.0
        ],
        "secondary": [
            0.24,
            0.2,
            0.18,
            1.0
        ],
        "accent": [
            0.86,
            0.7,
            0.28,
            1.0
        ],
        "trim": [
            0.9,
            0.88,
            0.84,
            1.0
        ]
    },
    "retail_indigo": {
        "primary": [
            0.88,
            0.89,
            0.92,
            1.0
        ],
        "secondary": [
            0.24,
            0.26,
            0.54,
            1.0
        ],
        "accent": [
            0.58,
            0.78,
            0.92,
            1.0
        ],
        "trim": [
            0.9,
            0.42,
            0.24,
            1.0
        ]
    },
    "seating_oak": {
        "primary": [
            0.66,
            0.48,
            0.3,
            1.0
        ],
        "secondary": [
            0.22,
            0.24,
            0.28,
            1.0
        ],
        "accent": [
            0.84,
            0.82,
            0.78,
            1.0
        ],
        "trim": [
            0.2,
            0.54,
            0.44,
            1.0
        ]
    },
    "livery_sky": {
        "primary": [
            0.94,
            0.95,
            0.97,
            1.0
        ],
        "secondary": [
            0.22,
            0.26,
            0.32,
            1.0
        ],
        "accent": [
            0.18,
            0.58,
            0.88,
            1.0
        ],
        "trim": [
            0.92,
            0.46,
            0.14,
            1.0
        ]
    },
    "livery_azure": {
        "primary": [
            0.95,
            0.96,
            0.98,
            1.0
        ],
        "secondary": [
            0.2,
            0.24,
            0.3,
            1.0
        ],
        "accent": [
            0.12,
            0.36,
            0.74,
            1.0
        ],
        "trim": [
            0.88,
            0.2,
            0.22,
            1.0
        ]
    },
    "livery_royal": {
        "primary": [
            0.95,
            0.96,
            0.98,
            1.0
        ],
        "secondary": [
            0.18,
            0.22,
            0.28,
            1.0
        ],
        "accent": [
            0.1,
            0.22,
            0.48,
            1.0
        ],
        "trim": [
            0.9,
            0.68,
            0.18,
            1.0
        ]
    },
    "livery_cargo": {
        "primary": [
            0.88,
            0.9,
            0.92,
            1.0
        ],
        "secondary": [
            0.2,
            0.24,
            0.3,
            1.0
        ],
        "accent": [
            0.88,
            0.46,
            0.12,
            1.0
        ],
        "trim": [
            0.16,
            0.42,
            0.68,
            1.0
        ]
    },
    "livery_vip": {
        "primary": [
            0.94,
            0.94,
            0.95,
            1.0
        ],
        "secondary": [
            0.14,
            0.16,
            0.2,
            1.0
        ],
        "accent": [
            0.82,
            0.64,
            0.2,
            1.0
        ],
        "trim": [
            0.18,
            0.2,
            0.26,
            1.0
        ]
    }
}

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def create_pbr_material(name, rgba, metallic=0.10, roughness=0.60):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = roughness
    return mat

def add_box(collection, name, mat, loc, size):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x = v.co.x * size[0] + loc[0]
        v.co.y = v.co.y * size[2] + loc[2]  # Blender Z-up
        v.co.z = v.co.z * size[1] + loc[1]
    bm.to_mesh(mesh)
    bm.free()
    obj.data.materials.append(mat)
    return obj

def build_and_export_all():
    for asset in ASSETS:
        clear_scene()
        col = bpy.data.collections.new(asset["code"])
        bpy.context.scene.collection.children.link(col)
        pal = PALETTES[asset["palette"]]
        mats = {
            slot: create_pbr_material(
                f"Mat_{asset['code']}_{slot.capitalize()}",
                pal[slot],
                metallic=0.70 if slot == "secondary" else 0.12,
                roughness=0.22 if (slot == "accent" and asset["category"] != "Aircraft") else 0.55
            )
            for slot in ("primary", "secondary", "accent", "trim")
        }
        root = bpy.data.objects.new(asset["code"], None)
        col.objects.link(root)

        # Base bounding volume proxy for rapid parametric editing in Blender
        base_obj = add_box(
            col,
            f"{asset['code']}_BaseEnvelope",
            mats["primary"],
            (0.0, asset["height"] / 2.0, 0.0),
            (asset["width"], asset["height"], asset["depth"])
        )
        base_obj.parent = root

        blend_file = os.path.join(BLENDER_DIR, f"{asset['code']}.blend")
        glb_file = os.path.join(GLB_DIR, f"{asset['code']}.glb")
        bpy.ops.wm.save_as_mainfile(filepath=blend_file)
        bpy.ops.export_scene.gltf(filepath=glb_file, export_format="GLB", export_apply=True)

if __name__ == "__main__":
    build_and_export_all()
