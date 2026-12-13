"""
Airport Empire — Batch 06: Environment, Decorations and UI Assets
Procedural Blender 4.x Generator & Exporter Script (bpy)
Generates all 25 editable 3D .blend scenes and matching .glb files with PBR materials
and consistent metric scale (1 Blender Unit = 1 Meter).

Usage:
    blender --background --python generate_batch.py
"""
import os
import json
import bpy
import bmesh

OUTPUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BLENDER_DIR = os.path.join(OUTPUT_DIR, "Assets", "Blender")
GLB_DIR = os.path.join(OUTPUT_DIR, "Assets", "GLB")

os.makedirs(BLENDER_DIR, exist_ok=True)
os.makedirs(GLB_DIR, exist_ok=True)

ASSETS_3D = [
    {
        "id": "01",
        "code": "Env_Grass_Terrain",
        "name": "Grass Terrain",
        "category": "Environment",
        "width": 20.0,
        "height": 0.25,
        "depth": 20.0,
        "palette": "env_grass"
    },
    {
        "id": "02",
        "code": "Env_Airport_Boundary_Terrain",
        "name": "Airport Boundary Terrain",
        "category": "Environment",
        "width": 24.0,
        "height": 0.45,
        "depth": 20.0,
        "palette": "env_boundary"
    },
    {
        "id": "03",
        "code": "Env_Trees",
        "name": "Trees",
        "category": "Environment",
        "width": 6.4,
        "height": 6.2,
        "depth": 3.2,
        "palette": "env_trees"
    },
    {
        "id": "04",
        "code": "Env_Bushes",
        "name": "Bushes",
        "category": "Environment",
        "width": 3.4,
        "height": 1.15,
        "depth": 1.4,
        "palette": "env_bushes"
    },
    {
        "id": "05",
        "code": "Env_Decorative_Plants",
        "name": "Decorative Plants",
        "category": "Environment",
        "width": 2.4,
        "height": 1.45,
        "depth": 0.9,
        "palette": "env_plants"
    },
    {
        "id": "06",
        "code": "Env_Water_Body",
        "name": "Water Body",
        "category": "Environment",
        "width": 24.0,
        "height": 0.35,
        "depth": 18.0,
        "palette": "env_water"
    },
    {
        "id": "07",
        "code": "Env_Mountain_Background",
        "name": "Mountain Background",
        "category": "Environment",
        "width": 60.0,
        "height": 24.0,
        "depth": 26.0,
        "palette": "env_mountain"
    },
    {
        "id": "08",
        "code": "Env_City_Skyline",
        "name": "City Skyline",
        "category": "Environment",
        "width": 52.0,
        "height": 28.0,
        "depth": 18.0,
        "palette": "env_skyline"
    },
    {
        "id": "09",
        "code": "Env_Parking_Lot_Environment",
        "name": "Parking Lot Environment",
        "category": "Environment",
        "width": 24.0,
        "height": 3.2,
        "depth": 18.0,
        "palette": "env_parking"
    },
    {
        "id": "10",
        "code": "Env_Airport_Road_Network",
        "name": "Airport Road Network",
        "category": "Environment",
        "width": 20.0,
        "height": 0.12,
        "depth": 20.0,
        "palette": "env_road"
    },
    {
        "id": "11",
        "code": "Env_Streetlights",
        "name": "Streetlights",
        "category": "Environment",
        "width": 4.2,
        "height": 6.5,
        "depth": 1.2,
        "palette": "env_light"
    },
    {
        "id": "12",
        "code": "Env_Weather_Cloud_Visuals",
        "name": "Weather/Cloud Visuals",
        "category": "Environment",
        "width": 14.0,
        "height": 3.2,
        "depth": 8.0,
        "palette": "env_clouds"
    },
    {
        "id": "13",
        "code": "Prop_Airport_Bins",
        "name": "Airport Bins",
        "category": "Airport_Props",
        "width": 1.8,
        "height": 1.05,
        "depth": 0.55,
        "palette": "prop_bins"
    },
    {
        "id": "14",
        "code": "Prop_Passenger_Trolleys",
        "name": "Passenger Trolleys",
        "category": "Airport_Props",
        "width": 1.45,
        "height": 1.02,
        "depth": 1.15,
        "palette": "prop_trolley"
    },
    {
        "id": "15",
        "code": "Prop_Terminal_Benches",
        "name": "Terminal Benches",
        "category": "Airport_Props",
        "width": 2.4,
        "height": 0.84,
        "depth": 0.65,
        "palette": "prop_bench"
    },
    {
        "id": "16",
        "code": "Prop_Airport_Clocks",
        "name": "Airport Clocks",
        "category": "Airport_Props",
        "width": 1.4,
        "height": 3.2,
        "depth": 0.45,
        "palette": "prop_clock"
    },
    {
        "id": "17",
        "code": "Prop_Directional_Signs",
        "name": "Directional Signs",
        "category": "Airport_Props",
        "width": 2.6,
        "height": 2.85,
        "depth": 0.35,
        "palette": "prop_dirsign"
    },
    {
        "id": "18",
        "code": "Prop_Airport_Flags",
        "name": "Airport Flags",
        "category": "Airport_Props",
        "width": 2.6,
        "height": 5.2,
        "depth": 0.4,
        "palette": "prop_flags"
    },
    {
        "id": "19",
        "code": "Prop_Planters",
        "name": "Planters",
        "category": "Airport_Props",
        "width": 2.2,
        "height": 1.15,
        "depth": 0.75,
        "palette": "prop_planter"
    },
    {
        "id": "20",
        "code": "Prop_Advertising_Boards",
        "name": "Advertising Boards",
        "category": "Airport_Props",
        "width": 1.45,
        "height": 2.35,
        "depth": 0.38,
        "palette": "prop_adboard"
    },
    {
        "id": "21",
        "code": "Prop_Information_Signs",
        "name": "Information Signs",
        "category": "Airport_Props",
        "width": 1.1,
        "height": 2.2,
        "depth": 0.35,
        "palette": "prop_infosign"
    },
    {
        "id": "22",
        "code": "Prop_Queue_Barriers",
        "name": "Queue Barriers",
        "category": "Airport_Props",
        "width": 2.4,
        "height": 0.96,
        "depth": 0.4,
        "palette": "prop_queue"
    },
    {
        "id": "23",
        "code": "Prop_Luggage_Suitcases",
        "name": "Luggage Suitcases",
        "category": "Airport_Props",
        "width": 1.35,
        "height": 0.85,
        "depth": 0.65,
        "palette": "prop_luggage"
    },
    {
        "id": "24",
        "code": "Prop_Luggage_Trolleys",
        "name": "Luggage Trolleys",
        "category": "Airport_Props",
        "width": 1.65,
        "height": 1.12,
        "depth": 1.35,
        "palette": "prop_lugtrolley"
    },
    {
        "id": "25",
        "code": "Prop_Airport_Baggage_Containers",
        "name": "Airport Baggage Containers",
        "category": "Airport_Props",
        "width": 3.4,
        "height": 1.62,
        "depth": 1.56,
        "palette": "prop_uld"
    }
]

PALETTES = {
    "env_grass": {
        "primary": [
            0.28,
            0.58,
            0.24,
            1.0
        ],
        "secondary": [
            0.22,
            0.48,
            0.2,
            1.0
        ],
        "accent": [
            0.36,
            0.68,
            0.28,
            1.0
        ],
        "trim": [
            0.48,
            0.36,
            0.24,
            1.0
        ]
    },
    "env_boundary": {
        "primary": [
            0.32,
            0.54,
            0.24,
            1.0
        ],
        "secondary": [
            0.46,
            0.42,
            0.34,
            1.0
        ],
        "accent": [
            0.64,
            0.68,
            0.72,
            1.0
        ],
        "trim": [
            0.88,
            0.22,
            0.18,
            1.0
        ]
    },
    "env_trees": {
        "primary": [
            0.22,
            0.52,
            0.22,
            1.0
        ],
        "secondary": [
            0.42,
            0.28,
            0.16,
            1.0
        ],
        "accent": [
            0.32,
            0.66,
            0.26,
            1.0
        ],
        "trim": [
            0.18,
            0.42,
            0.18,
            1.0
        ]
    },
    "env_bushes": {
        "primary": [
            0.24,
            0.56,
            0.22,
            1.0
        ],
        "secondary": [
            0.32,
            0.64,
            0.26,
            1.0
        ],
        "accent": [
            0.86,
            0.36,
            0.46,
            1.0
        ],
        "trim": [
            0.4,
            0.28,
            0.18,
            1.0
        ]
    },
    "env_plants": {
        "primary": [
            0.22,
            0.6,
            0.28,
            1.0
        ],
        "secondary": [
            0.76,
            0.78,
            0.82,
            1.0
        ],
        "accent": [
            0.92,
            0.64,
            0.2,
            1.0
        ],
        "trim": [
            0.38,
            0.26,
            0.18,
            1.0
        ]
    },
    "env_water": {
        "primary": [
            0.14,
            0.54,
            0.78,
            1.0
        ],
        "secondary": [
            0.76,
            0.72,
            0.58,
            1.0
        ],
        "accent": [
            0.34,
            0.74,
            0.92,
            1.0
        ],
        "trim": [
            0.26,
            0.56,
            0.24,
            1.0
        ]
    },
    "env_mountain": {
        "primary": [
            0.44,
            0.48,
            0.54,
            1.0
        ],
        "secondary": [
            0.32,
            0.44,
            0.32,
            1.0
        ],
        "accent": [
            0.94,
            0.96,
            0.98,
            1.0
        ],
        "trim": [
            0.56,
            0.6,
            0.66,
            1.0
        ]
    },
    "env_skyline": {
        "primary": [
            0.54,
            0.6,
            0.68,
            1.0
        ],
        "secondary": [
            0.24,
            0.28,
            0.34,
            1.0
        ],
        "accent": [
            0.56,
            0.78,
            0.94,
            1.0
        ],
        "trim": [
            0.92,
            0.74,
            0.2,
            1.0
        ]
    },
    "env_parking": {
        "primary": [
            0.24,
            0.26,
            0.3,
            1.0
        ],
        "secondary": [
            0.92,
            0.94,
            0.96,
            1.0
        ],
        "accent": [
            0.16,
            0.52,
            0.84,
            1.0
        ],
        "trim": [
            0.94,
            0.74,
            0.14,
            1.0
        ]
    },
    "env_road": {
        "primary": [
            0.2,
            0.22,
            0.26,
            1.0
        ],
        "secondary": [
            0.94,
            0.95,
            0.96,
            1.0
        ],
        "accent": [
            0.94,
            0.74,
            0.14,
            1.0
        ],
        "trim": [
            0.28,
            0.56,
            0.24,
            1.0
        ]
    },
    "env_light": {
        "primary": [
            0.68,
            0.72,
            0.76,
            1.0
        ],
        "secondary": [
            0.24,
            0.28,
            0.32,
            1.0
        ],
        "accent": [
            0.98,
            0.92,
            0.68,
            1.0
        ],
        "trim": [
            0.16,
            0.52,
            0.84,
            1.0
        ]
    },
    "env_clouds": {
        "primary": [
            0.96,
            0.97,
            0.99,
            1.0
        ],
        "secondary": [
            0.82,
            0.86,
            0.92,
            1.0
        ],
        "accent": [
            0.98,
            0.84,
            0.24,
            1.0
        ],
        "trim": [
            0.52,
            0.62,
            0.74,
            1.0
        ]
    },
    "prop_bins": {
        "primary": [
            0.74,
            0.78,
            0.82,
            1.0
        ],
        "secondary": [
            0.18,
            0.22,
            0.26,
            1.0
        ],
        "accent": [
            0.16,
            0.52,
            0.86,
            1.0
        ],
        "trim": [
            0.18,
            0.72,
            0.38,
            1.0
        ]
    },
    "prop_trolley": {
        "primary": [
            0.76,
            0.8,
            0.84,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.14,
            0.48,
            0.84,
            1.0
        ],
        "trim": [
            0.88,
            0.22,
            0.2,
            1.0
        ]
    },
    "prop_bench": {
        "primary": [
            0.24,
            0.3,
            0.38,
            1.0
        ],
        "secondary": [
            0.74,
            0.78,
            0.82,
            1.0
        ],
        "accent": [
            0.58,
            0.4,
            0.24,
            1.0
        ],
        "trim": [
            0.18,
            0.2,
            0.24,
            1.0
        ]
    },
    "prop_clock": {
        "primary": [
            0.2,
            0.24,
            0.3,
            1.0
        ],
        "secondary": [
            0.95,
            0.96,
            0.98,
            1.0
        ],
        "accent": [
            0.14,
            0.48,
            0.84,
            1.0
        ],
        "trim": [
            0.88,
            0.22,
            0.2,
            1.0
        ]
    },
    "prop_dirsign": {
        "primary": [
            0.12,
            0.36,
            0.68,
            1.0
        ],
        "secondary": [
            0.72,
            0.76,
            0.8,
            1.0
        ],
        "accent": [
            0.96,
            0.82,
            0.16,
            1.0
        ],
        "trim": [
            0.95,
            0.96,
            0.98,
            1.0
        ]
    },
    "prop_flags": {
        "primary": [
            0.82,
            0.85,
            0.88,
            1.0
        ],
        "secondary": [
            0.24,
            0.28,
            0.32,
            1.0
        ],
        "accent": [
            0.14,
            0.48,
            0.84,
            1.0
        ],
        "trim": [
            0.92,
            0.66,
            0.14,
            1.0
        ]
    },
    "prop_planter": {
        "primary": [
            0.84,
            0.86,
            0.88,
            1.0
        ],
        "secondary": [
            0.24,
            0.58,
            0.24,
            1.0
        ],
        "accent": [
            0.34,
            0.68,
            0.28,
            1.0
        ],
        "trim": [
            0.42,
            0.28,
            0.18,
            1.0
        ]
    },
    "prop_adboard": {
        "primary": [
            0.2,
            0.24,
            0.3,
            1.0
        ],
        "secondary": [
            0.72,
            0.76,
            0.8,
            1.0
        ],
        "accent": [
            0.18,
            0.62,
            0.92,
            1.0
        ],
        "trim": [
            0.94,
            0.72,
            0.16,
            1.0
        ]
    },
    "prop_infosign": {
        "primary": [
            0.14,
            0.46,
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
            0.96,
            0.97,
            0.98,
            1.0
        ],
        "trim": [
            0.94,
            0.72,
            0.16,
            1.0
        ]
    },
    "prop_queue": {
        "primary": [
            0.74,
            0.78,
            0.82,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.14,
            0.46,
            0.82,
            1.0
        ],
        "trim": [
            0.92,
            0.68,
            0.14,
            1.0
        ]
    },
    "prop_luggage": {
        "primary": [
            0.16,
            0.42,
            0.72,
            1.0
        ],
        "secondary": [
            0.2,
            0.22,
            0.26,
            1.0
        ],
        "accent": [
            0.84,
            0.24,
            0.22,
            1.0
        ],
        "trim": [
            0.92,
            0.72,
            0.18,
            1.0
        ]
    },
    "prop_lugtrolley": {
        "primary": [
            0.74,
            0.78,
            0.82,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.18,
            0.54,
            0.78,
            1.0
        ],
        "trim": [
            0.92,
            0.58,
            0.14,
            1.0
        ]
    },
    "prop_uld": {
        "primary": [
            0.74,
            0.78,
            0.82,
            1.0
        ],
        "secondary": [
            0.24,
            0.28,
            0.34,
            1.0
        ],
        "accent": [
            0.16,
            0.48,
            0.82,
            1.0
        ],
        "trim": [
            0.92,
            0.68,
            0.14,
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
    for asset in ASSETS_3D:
        clear_scene()
        col = bpy.data.collections.new(asset["code"])
        bpy.context.scene.collection.children.link(col)
        pal = PALETTES[asset["palette"]]
        mats = {
            slot: create_pbr_material(
                f"Mat_{asset['code']}_{slot.capitalize()}",
                pal[slot],
                metallic=0.55 if (asset["category"] == "Airport_Props" and slot in ("primary", "secondary")) else 0.08,
                roughness=0.45 if asset["category"] == "Airport_Props" else 0.68
            )
            for slot in ("primary", "secondary", "accent", "trim")
        }
        root = bpy.data.objects.new(asset["code"], None)
        col.objects.link(root)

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
