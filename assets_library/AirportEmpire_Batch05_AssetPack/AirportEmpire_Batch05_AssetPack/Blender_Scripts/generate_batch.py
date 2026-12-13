"""
Airport Empire — Batch 05: Advanced Airport Operations
Procedural Blender 4.x Generator & Exporter Script (bpy)
Generates all 30 editable .blend scenes and matching .glb files with PBR materials,
consistent metric scale (1 Blender Unit = 1 Meter), and reusable modular sub-parts.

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

ASSETS = [
    {
        "id": "01",
        "code": "Veh_Water_Service_Truck",
        "name": "Water Service Truck",
        "category": "Vehicles",
        "width": 2.45,
        "height": 2.75,
        "depth": 6.8,
        "palette": "service_blue"
    },
    {
        "id": "02",
        "code": "Veh_Lavatory_Service_Truck",
        "name": "Lavatory Service Truck",
        "category": "Vehicles",
        "width": 2.45,
        "height": 2.65,
        "depth": 6.6,
        "palette": "service_teal"
    },
    {
        "id": "03",
        "code": "Veh_Cargo_Loader",
        "name": "Cargo Loader",
        "category": "Vehicles",
        "width": 3.2,
        "height": 3.45,
        "depth": 8.4,
        "palette": "loader_amber"
    },
    {
        "id": "04",
        "code": "Veh_Aircraft_Maintenance_Truck",
        "name": "Aircraft Maintenance Truck",
        "category": "Vehicles",
        "width": 2.55,
        "height": 3.6,
        "depth": 7.5,
        "palette": "maint_orange"
    },
    {
        "id": "05",
        "code": "Veh_Deicing_Truck",
        "name": "De-icing Truck",
        "category": "Vehicles",
        "width": 2.65,
        "height": 4.2,
        "depth": 8.6,
        "palette": "deice_lime"
    },
    {
        "id": "06",
        "code": "Veh_Airport_Ambulance",
        "name": "Airport Ambulance",
        "category": "Vehicles",
        "width": 2.35,
        "height": 2.75,
        "depth": 6.4,
        "palette": "ems_red_white"
    },
    {
        "id": "07",
        "code": "Veh_Airport_Police_Vehicle",
        "name": "Airport Police Vehicle",
        "category": "Vehicles",
        "width": 2.05,
        "height": 1.75,
        "depth": 4.95,
        "palette": "police_navy"
    },
    {
        "id": "08",
        "code": "Veh_Aircraft_Catering_Lift",
        "name": "Aircraft Catering Lift Truck",
        "category": "Vehicles",
        "width": 2.6,
        "height": 4.4,
        "depth": 8.8,
        "palette": "catering_white"
    },
    {
        "id": "09",
        "code": "Veh_Passenger_Shuttle_Van",
        "name": "Passenger Shuttle Van",
        "category": "Vehicles",
        "width": 2.3,
        "height": 2.65,
        "depth": 6.9,
        "palette": "shuttle_sky"
    },
    {
        "id": "10",
        "code": "Veh_Airport_Operations_Vehicle",
        "name": "Airport Operations Vehicle",
        "category": "Vehicles",
        "width": 2.1,
        "height": 1.95,
        "depth": 5.2,
        "palette": "ops_yellow"
    },
    {
        "id": "11",
        "code": "Infra_Runway_Threshold_Markings",
        "name": "Runway Threshold Markings",
        "category": "Airport_Infrastructure",
        "width": 30.0,
        "height": 0.04,
        "depth": 36.0,
        "palette": "asphalt_white"
    },
    {
        "id": "12",
        "code": "Infra_Runway_Centerline_Lights",
        "name": "Runway Centerline Lights",
        "category": "Airport_Infrastructure",
        "width": 0.45,
        "height": 0.06,
        "depth": 15.0,
        "palette": "light_white"
    },
    {
        "id": "13",
        "code": "Infra_Runway_Edge_Lights",
        "name": "Runway Edge Lights",
        "category": "Airport_Infrastructure",
        "width": 0.42,
        "height": 0.48,
        "depth": 15.0,
        "palette": "light_amber"
    },
    {
        "id": "14",
        "code": "Infra_Taxiway_Intersection",
        "name": "Taxiway Intersection",
        "category": "Airport_Infrastructure",
        "width": 24.0,
        "height": 0.05,
        "depth": 24.0,
        "palette": "taxiway_yellow"
    },
    {
        "id": "15",
        "code": "Infra_Holding_Position_Markings",
        "name": "Holding Position Markings",
        "category": "Airport_Infrastructure",
        "width": 22.0,
        "height": 0.45,
        "depth": 4.5,
        "palette": "hold_red_yellow"
    },
    {
        "id": "16",
        "code": "Infra_Aircraft_Deicing_Pad",
        "name": "Aircraft De-icing Pad",
        "category": "Airport_Infrastructure",
        "width": 42.0,
        "height": 0.65,
        "depth": 46.0,
        "palette": "deice_pad"
    },
    {
        "id": "17",
        "code": "Infra_Cargo_Apron",
        "name": "Cargo Apron",
        "category": "Airport_Infrastructure",
        "width": 48.0,
        "height": 0.4,
        "depth": 44.0,
        "palette": "concrete_apron"
    },
    {
        "id": "18",
        "code": "Infra_Remote_Aircraft_Stand",
        "name": "Remote Aircraft Stand",
        "category": "Airport_Infrastructure",
        "width": 40.0,
        "height": 3.4,
        "depth": 44.0,
        "palette": "stand_markings"
    },
    {
        "id": "19",
        "code": "Infra_Airport_Perimeter_Fence",
        "name": "Airport Perimeter Fence",
        "category": "Airport_Infrastructure",
        "width": 6.0,
        "height": 2.85,
        "depth": 0.35,
        "palette": "fence_galv"
    },
    {
        "id": "20",
        "code": "Infra_Airport_Service_Road",
        "name": "Airport Service Road",
        "category": "Airport_Infrastructure",
        "width": 8.0,
        "height": 0.06,
        "depth": 16.0,
        "palette": "road_marking"
    },
    {
        "id": "21",
        "code": "Equip_Traffic_Cones",
        "name": "Traffic Cones",
        "category": "Operational_Equipment",
        "width": 1.6,
        "height": 0.75,
        "depth": 0.45,
        "palette": "cone_orange"
    },
    {
        "id": "22",
        "code": "Equip_Safety_Barriers",
        "name": "Safety Barriers",
        "category": "Operational_Equipment",
        "width": 4.2,
        "height": 1.05,
        "depth": 0.65,
        "palette": "barrier_red_white"
    },
    {
        "id": "23",
        "code": "Equip_Ground_Marshall_Wands",
        "name": "Ground Marshall Wands",
        "category": "Operational_Equipment",
        "width": 0.45,
        "height": 0.58,
        "depth": 0.12,
        "palette": "wand_glow"
    },
    {
        "id": "24",
        "code": "Equip_Baggage_Containers",
        "name": "Baggage Containers",
        "category": "Operational_Equipment",
        "width": 3.6,
        "height": 1.65,
        "depth": 1.6,
        "palette": "uld_alu"
    },
    {
        "id": "25",
        "code": "Equip_Cargo_Pallets",
        "name": "Cargo Pallets",
        "category": "Operational_Equipment",
        "width": 3.18,
        "height": 1.55,
        "depth": 2.44,
        "palette": "pallet_net"
    },
    {
        "id": "26",
        "code": "Equip_Aircraft_Wheel_Chocks",
        "name": "Aircraft Wheel Chocks",
        "category": "Operational_Equipment",
        "width": 0.9,
        "height": 0.24,
        "depth": 0.65,
        "palette": "chock_rubber"
    },
    {
        "id": "27",
        "code": "Equip_Fire_Extinguishers",
        "name": "Fire Extinguishers",
        "category": "Operational_Equipment",
        "width": 0.85,
        "height": 1.15,
        "depth": 0.65,
        "palette": "extinguisher_red"
    },
    {
        "id": "28",
        "code": "Equip_Ground_Power_Unit",
        "name": "Ground Power Unit",
        "category": "Operational_Equipment",
        "width": 1.65,
        "height": 1.55,
        "depth": 3.1,
        "palette": "gpu_yellow"
    },
    {
        "id": "29",
        "code": "Equip_Aircraft_AC_Unit",
        "name": "Aircraft Air Conditioning Unit",
        "category": "Operational_Equipment",
        "width": 1.85,
        "height": 1.8,
        "depth": 3.5,
        "palette": "acu_teal"
    },
    {
        "id": "30",
        "code": "Equip_Aircraft_Tow_Bar",
        "name": "Aircraft Tow Bar",
        "category": "Operational_Equipment",
        "width": 0.65,
        "height": 0.42,
        "depth": 4.2,
        "palette": "towbar_yellow"
    }
]

PALETTES = {
    "service_blue": {
        "primary": [
            0.92,
            0.94,
            0.96,
            1.0
        ],
        "secondary": [
            0.16,
            0.19,
            0.23,
            1.0
        ],
        "accent": [
            0.14,
            0.48,
            0.84,
            1.0
        ],
        "trim": [
            0.94,
            0.72,
            0.14,
            1.0
        ]
    },
    "service_teal": {
        "primary": [
            0.92,
            0.94,
            0.96,
            1.0
        ],
        "secondary": [
            0.16,
            0.19,
            0.23,
            1.0
        ],
        "accent": [
            0.12,
            0.58,
            0.56,
            1.0
        ],
        "trim": [
            0.94,
            0.72,
            0.14,
            1.0
        ]
    },
    "loader_amber": {
        "primary": [
            0.92,
            0.66,
            0.12,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.52,
            0.56,
            0.62,
            1.0
        ],
        "trim": [
            0.86,
            0.2,
            0.18,
            1.0
        ]
    },
    "maint_orange": {
        "primary": [
            0.9,
            0.44,
            0.12,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.76,
            0.8,
            0.84,
            1.0
        ],
        "trim": [
            0.94,
            0.78,
            0.16,
            1.0
        ]
    },
    "deice_lime": {
        "primary": [
            0.82,
            0.86,
            0.16,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.22,
            0.56,
            0.78,
            1.0
        ],
        "trim": [
            0.9,
            0.36,
            0.12,
            1.0
        ]
    },
    "ems_red_white": {
        "primary": [
            0.95,
            0.96,
            0.97,
            1.0
        ],
        "secondary": [
            0.16,
            0.18,
            0.22,
            1.0
        ],
        "accent": [
            0.86,
            0.14,
            0.16,
            1.0
        ],
        "trim": [
            0.18,
            0.56,
            0.92,
            1.0
        ]
    },
    "police_navy": {
        "primary": [
            0.12,
            0.16,
            0.28,
            1.0
        ],
        "secondary": [
            0.94,
            0.95,
            0.97,
            1.0
        ],
        "accent": [
            0.16,
            0.52,
            0.94,
            1.0
        ],
        "trim": [
            0.88,
            0.18,
            0.2,
            1.0
        ]
    },
    "catering_white": {
        "primary": [
            0.94,
            0.95,
            0.96,
            1.0
        ],
        "secondary": [
            0.2,
            0.23,
            0.28,
            1.0
        ],
        "accent": [
            0.18,
            0.44,
            0.74,
            1.0
        ],
        "trim": [
            0.92,
            0.66,
            0.14,
            1.0
        ]
    },
    "shuttle_sky": {
        "primary": [
            0.92,
            0.94,
            0.96,
            1.0
        ],
        "secondary": [
            0.18,
            0.21,
            0.26,
            1.0
        ],
        "accent": [
            0.24,
            0.62,
            0.88,
            1.0
        ],
        "trim": [
            0.45,
            0.74,
            0.9,
            1.0
        ]
    },
    "ops_yellow": {
        "primary": [
            0.94,
            0.76,
            0.14,
            1.0
        ],
        "secondary": [
            0.16,
            0.18,
            0.22,
            1.0
        ],
        "accent": [
            0.16,
            0.18,
            0.22,
            1.0
        ],
        "trim": [
            0.92,
            0.32,
            0.12,
            1.0
        ]
    },
    "asphalt_white": {
        "primary": [
            0.2,
            0.22,
            0.25,
            1.0
        ],
        "secondary": [
            0.94,
            0.95,
            0.96,
            1.0
        ],
        "accent": [
            0.14,
            0.86,
            0.36,
            1.0
        ],
        "trim": [
            0.88,
            0.2,
            0.18,
            1.0
        ]
    },
    "light_white": {
        "primary": [
            0.22,
            0.25,
            0.29,
            1.0
        ],
        "secondary": [
            0.92,
            0.74,
            0.16,
            1.0
        ],
        "accent": [
            0.98,
            0.98,
            0.94,
            1.0
        ],
        "trim": [
            0.88,
            0.2,
            0.18,
            1.0
        ]
    },
    "light_amber": {
        "primary": [
            0.22,
            0.25,
            0.29,
            1.0
        ],
        "secondary": [
            0.92,
            0.74,
            0.16,
            1.0
        ],
        "accent": [
            0.96,
            0.68,
            0.14,
            1.0
        ],
        "trim": [
            0.18,
            0.52,
            0.88,
            1.0
        ]
    },
    "taxiway_yellow": {
        "primary": [
            0.22,
            0.24,
            0.27,
            1.0
        ],
        "secondary": [
            0.94,
            0.76,
            0.14,
            1.0
        ],
        "accent": [
            0.14,
            0.82,
            0.42,
            1.0
        ],
        "trim": [
            0.16,
            0.46,
            0.86,
            1.0
        ]
    },
    "hold_red_yellow": {
        "primary": [
            0.22,
            0.24,
            0.27,
            1.0
        ],
        "secondary": [
            0.94,
            0.76,
            0.14,
            1.0
        ],
        "accent": [
            0.86,
            0.16,
            0.16,
            1.0
        ],
        "trim": [
            0.94,
            0.95,
            0.96,
            1.0
        ]
    },
    "deice_pad": {
        "primary": [
            0.42,
            0.45,
            0.49,
            1.0
        ],
        "secondary": [
            0.2,
            0.23,
            0.27,
            1.0
        ],
        "accent": [
            0.92,
            0.72,
            0.14,
            1.0
        ],
        "trim": [
            0.16,
            0.62,
            0.84,
            1.0
        ]
    },
    "concrete_apron": {
        "primary": [
            0.58,
            0.6,
            0.63,
            1.0
        ],
        "secondary": [
            0.24,
            0.27,
            0.31,
            1.0
        ],
        "accent": [
            0.92,
            0.74,
            0.14,
            1.0
        ],
        "trim": [
            0.86,
            0.22,
            0.18,
            1.0
        ]
    },
    "stand_markings": {
        "primary": [
            0.54,
            0.56,
            0.6,
            1.0
        ],
        "secondary": [
            0.22,
            0.25,
            0.3,
            1.0
        ],
        "accent": [
            0.94,
            0.74,
            0.14,
            1.0
        ],
        "trim": [
            0.16,
            0.78,
            0.42,
            1.0
        ]
    },
    "fence_galv": {
        "primary": [
            0.66,
            0.7,
            0.74,
            1.0
        ],
        "secondary": [
            0.28,
            0.32,
            0.36,
            1.0
        ],
        "accent": [
            0.52,
            0.64,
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
    "road_marking": {
        "primary": [
            0.2,
            0.22,
            0.25,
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
            0.45,
            0.48,
            0.52,
            1.0
        ]
    },
    "cone_orange": {
        "primary": [
            0.92,
            0.38,
            0.1,
            1.0
        ],
        "secondary": [
            0.14,
            0.16,
            0.19,
            1.0
        ],
        "accent": [
            0.95,
            0.96,
            0.97,
            1.0
        ],
        "trim": [
            0.94,
            0.74,
            0.14,
            1.0
        ]
    },
    "barrier_red_white": {
        "primary": [
            0.88,
            0.18,
            0.18,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.94,
            0.95,
            0.96,
            1.0
        ],
        "trim": [
            0.94,
            0.74,
            0.14,
            1.0
        ]
    },
    "wand_glow": {
        "primary": [
            0.94,
            0.34,
            0.1,
            1.0
        ],
        "secondary": [
            0.14,
            0.16,
            0.2,
            1.0
        ],
        "accent": [
            0.98,
            0.62,
            0.14,
            1.0
        ],
        "trim": [
            0.82,
            0.85,
            0.88,
            1.0
        ]
    },
    "uld_alu": {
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
    },
    "pallet_net": {
        "primary": [
            0.68,
            0.72,
            0.76,
            1.0
        ],
        "secondary": [
            0.24,
            0.42,
            0.64,
            1.0
        ],
        "accent": [
            0.88,
            0.54,
            0.16,
            1.0
        ],
        "trim": [
            0.92,
            0.76,
            0.16,
            1.0
        ]
    },
    "chock_rubber": {
        "primary": [
            0.14,
            0.15,
            0.18,
            1.0
        ],
        "secondary": [
            0.94,
            0.74,
            0.14,
            1.0
        ],
        "accent": [
            0.9,
            0.34,
            0.12,
            1.0
        ],
        "trim": [
            0.72,
            0.76,
            0.8,
            1.0
        ]
    },
    "extinguisher_red": {
        "primary": [
            0.86,
            0.14,
            0.16,
            1.0
        ],
        "secondary": [
            0.16,
            0.18,
            0.22,
            1.0
        ],
        "accent": [
            0.78,
            0.82,
            0.86,
            1.0
        ],
        "trim": [
            0.94,
            0.76,
            0.14,
            1.0
        ]
    },
    "gpu_yellow": {
        "primary": [
            0.92,
            0.72,
            0.14,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.24,
            0.28,
            0.34,
            1.0
        ],
        "trim": [
            0.88,
            0.22,
            0.18,
            1.0
        ]
    },
    "acu_teal": {
        "primary": [
            0.16,
            0.56,
            0.62,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.86,
            0.72,
            0.22,
            1.0
        ],
        "trim": [
            0.88,
            0.9,
            0.92,
            1.0
        ]
    },
    "towbar_yellow": {
        "primary": [
            0.92,
            0.74,
            0.14,
            1.0
        ],
        "secondary": [
            0.18,
            0.2,
            0.24,
            1.0
        ],
        "accent": [
            0.86,
            0.2,
            0.18,
            1.0
        ],
        "trim": [
            0.74,
            0.78,
            0.82,
            1.0
        ]
    }
}

def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def create_pbr_material(name, rgba, metallic=0.10, roughness=0.58):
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
                metallic=0.68 if slot in ("secondary", "trim") else 0.08,
                roughness=0.85 if (asset["category"] == "Airport_Infrastructure" and slot == "primary") else 0.45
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
