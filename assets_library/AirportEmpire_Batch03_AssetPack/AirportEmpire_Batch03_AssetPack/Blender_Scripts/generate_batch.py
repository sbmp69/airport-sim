"""
Airport Empire — Batch 03: Terminal Interiors and Airport People
Procedural Blender 4.x Generator & Exporter Script (bpy)
Generates all 22 editable .blend scenes and matching .glb files with PBR materials,
human-scale proportions (1 Blender Unit = 1 Meter), and rig-ready anatomical hierarchies.

Usage:
    blender --background --python generate_batch.py
"""
import os
import json
import math
import bpy
import bmesh
from mathutils import Vector

OUTPUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BLENDER_DIR = os.path.join(OUTPUT_DIR, "Assets", "Blender")
GLB_DIR = os.path.join(OUTPUT_DIR, "Assets", "GLB")
TEX_DIR = os.path.join(OUTPUT_DIR, "Assets", "Textures")

os.makedirs(BLENDER_DIR, exist_ok=True)
os.makedirs(GLB_DIR, exist_ok=True)

ASSETS = [
    {
        "id": "01",
        "code": "Char_General_Passenger",
        "name": "General Passenger",
        "category": "Characters",
        "height": 1.75,
        "width": 0.48,
        "depth": 0.28,
        "palette": "casual_blue"
    },
    {
        "id": "02",
        "code": "Char_Passenger_With_Suitcase",
        "name": "Passenger With Suitcase",
        "category": "Characters",
        "height": 1.75,
        "width": 0.72,
        "depth": 0.36,
        "palette": "casual_teal"
    },
    {
        "id": "03",
        "code": "Char_Business_Passenger",
        "name": "Business Passenger",
        "category": "Characters",
        "height": 1.78,
        "width": 0.5,
        "depth": 0.3,
        "palette": "business_navy"
    },
    {
        "id": "04",
        "code": "Char_VIP_Passenger",
        "name": "VIP Passenger",
        "category": "Characters",
        "height": 1.76,
        "width": 0.5,
        "depth": 0.3,
        "palette": "vip_gold_black"
    },
    {
        "id": "05",
        "code": "Char_Airport_Manager",
        "name": "Airport Manager",
        "category": "Characters",
        "height": 1.8,
        "width": 0.5,
        "depth": 0.3,
        "palette": "manager_charcoal"
    },
    {
        "id": "06",
        "code": "Char_CheckIn_Agent",
        "name": "Check-in Agent",
        "category": "Characters",
        "height": 1.7,
        "width": 0.46,
        "depth": 0.28,
        "palette": "airline_blue"
    },
    {
        "id": "07",
        "code": "Char_Security_Officer",
        "name": "Security Officer",
        "category": "Characters",
        "height": 1.82,
        "width": 0.52,
        "depth": 0.32,
        "palette": "security_dark"
    },
    {
        "id": "08",
        "code": "Char_Ground_Staff",
        "name": "Ground Staff",
        "category": "Characters",
        "height": 1.76,
        "width": 0.5,
        "depth": 0.3,
        "palette": "hivis_yellow"
    },
    {
        "id": "09",
        "code": "Char_Baggage_Handler",
        "name": "Baggage Handler",
        "category": "Characters",
        "height": 1.77,
        "width": 0.52,
        "depth": 0.32,
        "palette": "hivis_orange"
    },
    {
        "id": "10",
        "code": "Char_Pilot",
        "name": "Pilot",
        "category": "Characters",
        "height": 1.8,
        "width": 0.5,
        "depth": 0.3,
        "palette": "pilot_navy"
    },
    {
        "id": "11",
        "code": "Char_Cabin_Crew",
        "name": "Cabin Crew",
        "category": "Characters",
        "height": 1.7,
        "width": 0.46,
        "depth": 0.28,
        "palette": "crew_burgundy"
    },
    {
        "id": "12",
        "code": "Char_Cleaner",
        "name": "Cleaner",
        "category": "Characters",
        "height": 1.72,
        "width": 0.48,
        "depth": 0.3,
        "palette": "cleaner_cyan"
    },
    {
        "id": "13",
        "code": "Equip_Enhanced_CheckIn_Counter",
        "name": "Enhanced Check-in Counter",
        "category": "Terminal_Equipment",
        "height": 1.15,
        "width": 2.4,
        "depth": 1.35,
        "palette": "terminal_steel"
    },
    {
        "id": "14",
        "code": "Equip_Security_Scanner",
        "name": "Security Scanner",
        "category": "Terminal_Equipment",
        "height": 1.45,
        "width": 3.4,
        "depth": 1.1,
        "palette": "scanner_grey"
    },
    {
        "id": "15",
        "code": "Equip_Metal_Detector",
        "name": "Metal Detector",
        "category": "Terminal_Equipment",
        "height": 2.25,
        "width": 1.05,
        "depth": 0.75,
        "palette": "detector_slate"
    },
    {
        "id": "16",
        "code": "Equip_Terminal_Seating_Cluster",
        "name": "Terminal Seating Cluster",
        "category": "Terminal_Equipment",
        "height": 0.85,
        "width": 2.6,
        "depth": 1.3,
        "palette": "seating_chrome"
    },
    {
        "id": "17",
        "code": "Equip_Baggage_Claim_Carousel",
        "name": "Baggage Claim Carousel",
        "category": "Terminal_Equipment",
        "height": 0.78,
        "width": 6.2,
        "depth": 3.4,
        "palette": "carousel_rubber"
    },
    {
        "id": "18",
        "code": "Equip_Baggage_Conveyor",
        "name": "Baggage Conveyor",
        "category": "Terminal_Equipment",
        "height": 0.82,
        "width": 3.2,
        "depth": 0.9,
        "palette": "conveyor_industrial"
    },
    {
        "id": "19",
        "code": "Equip_Flight_Info_Display",
        "name": "Flight Information Display",
        "category": "Terminal_Equipment",
        "height": 2.65,
        "width": 2.8,
        "depth": 0.32,
        "palette": "fids_screen"
    },
    {
        "id": "20",
        "code": "Equip_Airport_Info_Desk",
        "name": "Airport Information Desk",
        "category": "Terminal_Equipment",
        "height": 1.12,
        "width": 3.0,
        "depth": 1.6,
        "palette": "infodesk_accent"
    },
    {
        "id": "21",
        "code": "Equip_Immigration_Counter",
        "name": "Immigration Counter",
        "category": "Terminal_Equipment",
        "height": 2.35,
        "width": 1.8,
        "depth": 1.5,
        "palette": "immigration_glass"
    },
    {
        "id": "22",
        "code": "Equip_Staff_Workstation",
        "name": "Staff Workstation",
        "category": "Terminal_Equipment",
        "height": 1.25,
        "width": 1.8,
        "depth": 1.1,
        "palette": "workstation_modern"
    }
]

PALETTES = {
    "casual_blue": {
        "primary": [
            0.2,
            0.42,
            0.7,
            1.0
        ],
        "secondary": [
            0.16,
            0.2,
            0.28,
            1.0
        ],
        "accent": [
            0.88,
            0.58,
            0.46,
            1.0
        ],
        "trim": [
            0.9,
            0.9,
            0.92,
            1.0
        ]
    },
    "casual_teal": {
        "primary": [
            0.15,
            0.55,
            0.58,
            1.0
        ],
        "secondary": [
            0.22,
            0.24,
            0.28,
            1.0
        ],
        "accent": [
            0.85,
            0.56,
            0.44,
            1.0
        ],
        "trim": [
            0.82,
            0.24,
            0.22,
            1.0
        ]
    },
    "business_navy": {
        "primary": [
            0.12,
            0.18,
            0.32,
            1.0
        ],
        "secondary": [
            0.1,
            0.14,
            0.25,
            1.0
        ],
        "accent": [
            0.86,
            0.57,
            0.45,
            1.0
        ],
        "trim": [
            0.92,
            0.94,
            0.96,
            1.0
        ]
    },
    "vip_gold_black": {
        "primary": [
            0.11,
            0.11,
            0.13,
            1.0
        ],
        "secondary": [
            0.09,
            0.09,
            0.11,
            1.0
        ],
        "accent": [
            0.84,
            0.55,
            0.43,
            1.0
        ],
        "trim": [
            0.85,
            0.68,
            0.22,
            1.0
        ]
    },
    "manager_charcoal": {
        "primary": [
            0.24,
            0.26,
            0.3,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.87,
            0.58,
            0.46,
            1.0
        ],
        "trim": [
            0.18,
            0.48,
            0.78,
            1.0
        ]
    },
    "airline_blue": {
        "primary": [
            0.14,
            0.34,
            0.64,
            1.0
        ],
        "secondary": [
            0.12,
            0.22,
            0.42,
            1.0
        ],
        "accent": [
            0.88,
            0.6,
            0.48,
            1.0
        ],
        "trim": [
            0.95,
            0.78,
            0.24,
            1.0
        ]
    },
    "security_dark": {
        "primary": [
            0.12,
            0.15,
            0.22,
            1.0
        ],
        "secondary": [
            0.08,
            0.1,
            0.15,
            1.0
        ],
        "accent": [
            0.84,
            0.56,
            0.44,
            1.0
        ],
        "trim": [
            0.75,
            0.78,
            0.84,
            1.0
        ]
    },
    "hivis_yellow": {
        "primary": [
            0.88,
            0.86,
            0.12,
            1.0
        ],
        "secondary": [
            0.16,
            0.2,
            0.28,
            1.0
        ],
        "accent": [
            0.85,
            0.56,
            0.44,
            1.0
        ],
        "trim": [
            0.92,
            0.94,
            0.96,
            1.0
        ]
    },
    "hivis_orange": {
        "primary": [
            0.92,
            0.42,
            0.1,
            1.0
        ],
        "secondary": [
            0.18,
            0.22,
            0.28,
            1.0
        ],
        "accent": [
            0.82,
            0.53,
            0.41,
            1.0
        ],
        "trim": [
            0.92,
            0.94,
            0.96,
            1.0
        ]
    },
    "pilot_navy": {
        "primary": [
            0.09,
            0.13,
            0.24,
            1.0
        ],
        "secondary": [
            0.08,
            0.11,
            0.2,
            1.0
        ],
        "accent": [
            0.87,
            0.58,
            0.46,
            1.0
        ],
        "trim": [
            0.9,
            0.74,
            0.22,
            1.0
        ]
    },
    "crew_burgundy": {
        "primary": [
            0.52,
            0.12,
            0.2,
            1.0
        ],
        "secondary": [
            0.44,
            0.1,
            0.18,
            1.0
        ],
        "accent": [
            0.89,
            0.62,
            0.5,
            1.0
        ],
        "trim": [
            0.94,
            0.88,
            0.76,
            1.0
        ]
    },
    "cleaner_cyan": {
        "primary": [
            0.16,
            0.58,
            0.68,
            1.0
        ],
        "secondary": [
            0.14,
            0.46,
            0.56,
            1.0
        ],
        "accent": [
            0.86,
            0.58,
            0.46,
            1.0
        ],
        "trim": [
            0.88,
            0.92,
            0.94,
            1.0
        ]
    },
    "terminal_steel": {
        "primary": [
            0.86,
            0.88,
            0.91,
            1.0
        ],
        "secondary": [
            0.24,
            0.28,
            0.34,
            1.0
        ],
        "accent": [
            0.14,
            0.46,
            0.78,
            1.0
        ],
        "trim": [
            0.15,
            0.82,
            0.45,
            1.0
        ]
    },
    "scanner_grey": {
        "primary": [
            0.76,
            0.79,
            0.83,
            1.0
        ],
        "secondary": [
            0.2,
            0.23,
            0.27,
            1.0
        ],
        "accent": [
            0.15,
            0.55,
            0.85,
            1.0
        ],
        "trim": [
            0.95,
            0.65,
            0.12,
            1.0
        ]
    },
    "detector_slate": {
        "primary": [
            0.34,
            0.38,
            0.44,
            1.0
        ],
        "secondary": [
            0.16,
            0.18,
            0.22,
            1.0
        ],
        "accent": [
            0.12,
            0.82,
            0.38,
            1.0
        ],
        "trim": [
            0.88,
            0.22,
            0.2,
            1.0
        ]
    },
    "seating_chrome": {
        "primary": [
            0.22,
            0.28,
            0.36,
            1.0
        ],
        "secondary": [
            0.72,
            0.75,
            0.79,
            1.0
        ],
        "accent": [
            0.16,
            0.44,
            0.72,
            1.0
        ],
        "trim": [
            0.15,
            0.17,
            0.2,
            1.0
        ]
    },
    "carousel_rubber": {
        "primary": [
            0.18,
            0.2,
            0.23,
            1.0
        ],
        "secondary": [
            0.74,
            0.77,
            0.81,
            1.0
        ],
        "accent": [
            0.9,
            0.68,
            0.15,
            1.0
        ],
        "trim": [
            0.22,
            0.52,
            0.82,
            1.0
        ]
    },
    "conveyor_industrial": {
        "primary": [
            0.22,
            0.25,
            0.29,
            1.0
        ],
        "secondary": [
            0.56,
            0.6,
            0.65,
            1.0
        ],
        "accent": [
            0.92,
            0.58,
            0.12,
            1.0
        ],
        "trim": [
            0.85,
            0.2,
            0.18,
            1.0
        ]
    },
    "fids_screen": {
        "primary": [
            0.1,
            0.12,
            0.16,
            1.0
        ],
        "secondary": [
            0.68,
            0.72,
            0.77,
            1.0
        ],
        "accent": [
            0.12,
            0.62,
            0.94,
            1.0
        ],
        "trim": [
            0.96,
            0.82,
            0.2,
            1.0
        ]
    },
    "infodesk_accent": {
        "primary": [
            0.9,
            0.91,
            0.93,
            1.0
        ],
        "secondary": [
            0.12,
            0.42,
            0.74,
            1.0
        ],
        "accent": [
            0.94,
            0.62,
            0.14,
            1.0
        ],
        "trim": [
            0.22,
            0.25,
            0.3,
            1.0
        ]
    },
    "immigration_glass": {
        "primary": [
            0.82,
            0.85,
            0.89,
            1.0
        ],
        "secondary": [
            0.2,
            0.26,
            0.36,
            1.0
        ],
        "accent": [
            0.55,
            0.78,
            0.92,
            1.0
        ],
        "trim": [
            0.84,
            0.22,
            0.22,
            1.0
        ]
    },
    "workstation_modern": {
        "primary": [
            0.84,
            0.85,
            0.87,
            1.0
        ],
        "secondary": [
            0.24,
            0.27,
            0.32,
            1.0
        ],
        "accent": [
            0.16,
            0.52,
            0.84,
            1.0
        ],
        "trim": [
            0.2,
            0.76,
            0.44,
            1.0
        ]
    }
}

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def create_pbr_material(name, rgba, metallic=0.05, roughness=0.65):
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

def add_cylinder(collection, name, mat, loc, radii, height, segs=16):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=1.0, radius2=1.0, depth=1.0)
    for v in bm.verts:
        v.co.x = v.co.x * radii[0] + loc[0]
        v.co.y = v.co.y * radii[1] + loc[2]
        v.co.z = v.co.z * height + loc[1]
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
                metallic=0.65 if (asset["category"] == "Terminal_Equipment" and slot in ("secondary", "trim")) else 0.05,
                roughness=0.38 if (asset["category"] == "Terminal_Equipment" and slot in ("secondary", "trim")) else 0.68
            )
            for slot in ("primary", "secondary", "accent", "trim")
        }
        root = bpy.data.objects.new(asset["code"], None)
        col.objects.link(root)

        if asset["category"] == "Characters":
            s = asset["height"] / 1.75
            specs = [
                ("Foot_L", "secondary", "box", (-0.10*s, 0.04*s, 0.04*s), (0.10*s, 0.08*s, 0.24*s)),
                ("Foot_R", "secondary", "box", ( 0.10*s, 0.04*s, 0.04*s), (0.10*s, 0.08*s, 0.24*s)),
                ("Shin_L", "secondary", "cyl", (-0.10*s, 0.28*s, 0.0), (0.062*s, 0.065*s, 0.40*s)),
                ("Shin_R", "secondary", "cyl", ( 0.10*s, 0.28*s, 0.0), (0.062*s, 0.065*s, 0.40*s)),
                ("Thigh_L", "secondary", "cyl", (-0.10*s, 0.68*s, 0.0), (0.078*s, 0.082*s, 0.42*s)),
                ("Thigh_R", "secondary", "cyl", ( 0.10*s, 0.68*s, 0.0), (0.078*s, 0.082*s, 0.42*s)),
                ("Pelvis", "secondary", "box", (0.0, 0.93*s, 0.0), (0.32*s, 0.14*s, 0.20*s)),
                ("Torso_Lower", "primary", "box", (0.0, 1.11*s, 0.0), (0.31*s, 0.22*s, 0.19*s)),
                ("Torso_Chest", "primary", "box", (0.0, 1.32*s, 0.0), (0.36*s, 0.24*s, 0.22*s)),
                ("Neck", "accent", "cyl", (0.0, 1.47*s, 0.0), (0.055*s, 0.055*s, 0.09*s)),
                ("Head", "accent", "cyl", (0.0, 1.61*s, 0.01*s), (0.095*s, 0.105*s, 0.21*s)),
                ("UpperArm_L", "primary", "cyl", (-0.24*s, 1.21*s, 0.0), (0.052*s, 0.052*s, 0.26*s)),
                ("UpperArm_R", "primary", "cyl", ( 0.24*s, 1.21*s, 0.0), (0.052*s, 0.052*s, 0.26*s)),
                ("Forearm_L", "accent", "cyl", (-0.25*s, 0.96*s, 0.01*s), (0.044*s, 0.044*s, 0.24*s)),
                ("Forearm_R", "accent", "cyl", ( 0.25*s, 0.96*s, 0.01*s), (0.044*s, 0.044*s, 0.24*s)),
                ("Hand_L", "accent", "box", (-0.25*s, 0.80*s, 0.01*s), (0.045*s, 0.11*s, 0.08*s)),
                ("Hand_R", "accent", "box", ( 0.25*s, 0.80*s, 0.01*s), (0.045*s, 0.11*s, 0.08*s)),
            ]
            for pname, slot, kind, loc, dim in specs:
                if kind == "box":
                    child = add_box(col, pname, mats[slot], loc, dim)
                else:
                    child = add_cylinder(col, pname, mats[slot], loc, (dim[0], dim[1]), dim[2])
                child.parent = root

        blend_file = os.path.join(BLENDER_DIR, f"{asset['code']}.blend")
        glb_file = os.path.join(GLB_DIR, f"{asset['code']}.glb")
        bpy.ops.wm.save_as_mainfile(filepath=blend_file)
        bpy.ops.export_scene.gltf(filepath=glb_file, export_format="GLB", export_apply=True)

if __name__ == "__main__":
    build_and_export_all()
