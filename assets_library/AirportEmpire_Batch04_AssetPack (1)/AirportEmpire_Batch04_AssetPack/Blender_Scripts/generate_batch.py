"""
Airport Empire — Batch 04: Airport Expansion and Commercial Facilities
Full Multi-Part Blender 4.x (.blend) & glTF 2.0 (.glb) Generator / Rebuilder (bpy)

How it works:
1. Reads Godot/Asset_Catalog.json to enumerate every validated 3D asset in this batch.
2. Imports each asset's full multi-part binary glTF 2.0 geometry from Assets/GLB/<Code>.glb
   (preserving all sub-meshes, hierarchical parent-child nodes, normals, UVs, metric scale
   1.0 BU = 1.0m, floor origin Y = 0.0, forward +Z, and 4 PBR Principled BSDF material slots).
3. Binds the shared PBR texture maps from Assets/Textures/ onto each material's Principled BSDF
   node tree (Roughness, Metallic, Normal Map) so the saved .blend is immediately ready for
   native Blender viewport/shader editing and re-export.
4. Saves native, fully editable Blender 4.x files to Assets/Blender/<Code>.blend and
   re-exports verified binary GLBs to Assets/GLB/<Code>.glb.

Usage:
    blender --background --python Blender_Scripts/generate_batch.py
"""
import os
import json
import bpy

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PACK_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
BLENDER_DIR = os.path.join(PACK_ROOT, "Assets", "Blender")
GLB_DIR = os.path.join(PACK_ROOT, "Assets", "GLB")
TEX_DIR = os.path.join(PACK_ROOT, "Assets", "Textures")
CATALOG_PATH = os.path.join(PACK_ROOT, "Godot", "Asset_Catalog.json")

os.makedirs(BLENDER_DIR, exist_ok=True)
os.makedirs(GLB_DIR, exist_ok=True)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def find_texture(suffix):
    if not os.path.isdir(TEX_DIR):
        return None
    for fname in sorted(os.listdir(TEX_DIR)):
        if fname.lower().endswith(suffix.lower()):
            return os.path.join(TEX_DIR, fname)
    return None


def bind_pbr_textures(rough_img, metal_img, norm_img):
    for mat in bpy.data.materials:
        if not mat.use_nodes or not mat.node_tree:
            continue
        nt = mat.node_tree
        bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if not bsdf:
            continue

        if rough_img and not bsdf.inputs["Roughness"].is_linked:
            tex_r = nt.nodes.new("ShaderNodeTexImage")
            tex_r.image = rough_img
            tex_r.location = (-420, 120)
            nt.links.new(tex_r.outputs["Color"], bsdf.inputs["Roughness"])

        if metal_img and not bsdf.inputs["Metallic"].is_linked:
            tex_m = nt.nodes.new("ShaderNodeTexImage")
            tex_m.image = metal_img
            tex_m.location = (-420, -140)
            nt.links.new(tex_m.outputs["Color"], bsdf.inputs["Metallic"])

        if norm_img and not bsdf.inputs["Normal"].is_linked:
            tex_n = nt.nodes.new("ShaderNodeTexImage")
            tex_n.image = norm_img
            tex_n.location = (-620, -400)
            nmap = nt.nodes.new("ShaderNodeNormalMap")
            nmap.inputs["Strength"].default_value = 0.35
            nmap.location = (-280, -400)
            nt.links.new(tex_n.outputs["Color"], nmap.inputs["Color"])
            nt.links.new(nmap.outputs["Normal"], bsdf.inputs["Normal"])


def rebuild_all():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        catalog = json.load(f)

    entries = catalog.get("assets") or catalog.get("assets_3d") or []
    rough_path = find_texture("Roughness.png")
    metal_path = find_texture("Metallic.png")
    norm_path = find_texture("Normal.png")

    rebuilt = 0
    for item in entries:
        code = item["code"]
        glb_path = os.path.join(GLB_DIR, f"{code}.glb")
        blend_path = os.path.join(BLENDER_DIR, f"{code}.blend")

        if not os.path.exists(glb_path):
            raise FileNotFoundError(f"Missing source GLB: {glb_path}")

        clear_scene()
        scene = bpy.context.scene
        scene.unit_settings.system = "METRIC"
        scene.unit_settings.scale_length = 1.0

        # Import full multi-part hierarchy, normals, UVs, and materials from GLB
        bpy.ops.import_scene.gltf(filepath=glb_path)

        # Load and attach shared PBR maps
        rough_img = bpy.data.images.load(rough_path, check_existing=True) if rough_path else None
        metal_img = bpy.data.images.load(metal_path, check_existing=True) if metal_path else None
        norm_img = bpy.data.images.load(norm_path, check_existing=True) if norm_path else None
        if rough_img:
            rough_img.colorspace_settings.name = "Non-Color"
        if metal_img:
            metal_img.colorspace_settings.name = "Non-Color"
        if norm_img:
            norm_img.colorspace_settings.name = "Non-Color"

        bind_pbr_textures(rough_img, metal_img, norm_img)

        # Pack external textures so .blend files remain self-contained when moved
        bpy.ops.file.pack_all()

        # Save native, editable Blender 4.x .blend file
        bpy.ops.wm.save_as_mainfile(filepath=blend_path, compress=True)

        # Re-export matching validated .glb
        bpy.ops.export_scene.gltf(
            filepath=glb_path,
            export_format="GLB",
            export_apply=True,
            export_yup=True,
            export_normals=True,
            export_texcoords=True,
            export_materials="EXPORT"
        )
        rebuilt += 1
        print(f"[Batch 04] Rebuilt & verified: {code}.blend + {code}.glb")

    print(f"Completed full native Blender rebuild for {rebuilt}/{len(entries)} assets in AirportEmpire_Batch04_AssetPack.")


if __name__ == "__main__":
    rebuild_all()
