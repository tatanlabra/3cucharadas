#!/usr/bin/env python3
"""Data-driven Blender 5.3.0 (Cycles CPU) 3D UV maquette of Valparaíso — Editorial & Dark Cyberpunk.

Upgrades over v1:
  - Minimum pin clearance guarantees ALL 10 schools + 1 Rodelillo daytime center (11 beacons)
    rise clearly above adjacent UV blocks with zero occlusion (fixes Esc. España on low u=0.11).
  - Supports --style editorial (warm museum ceramic/copper) AND --style cyberpunk
    (Tokyo-Night deep indigo/violet/magenta/neon-cyan holographic aesthetic).
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from pathlib import Path

os.environ.setdefault("PROJ_DATA", "/usr/share/proj")

REPO = Path("/home/ende/Descargas/programaciones/activos/3cucharadas")
WORK_DIR = Path("/tmp/post5-valpo-blender")
DATA_JSON = WORK_DIR / "valparaiso_uv_3d.json"
OUT_DIR = REPO / "difusion/paquetes/vaciamiento-escolar-reconversion-cuidados/linkedin/assets"


def render_style(style: str) -> dict:
    import bmesh
    import bpy
    import mathutils

    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    is_cyber = style == "cyberpunk"

    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for m in list(bpy.data.materials):
        bpy.data.materials.remove(m, do_unlink=True)

    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 36
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.use_denoising = True
    try:
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
        scene.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    except Exception:
        pass
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transparent_max_bounces = 8
    try:
        scene.cycles.use_light_tree = False
    except Exception:
        pass
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_depth = "8"
    scene.view_settings.view_transform = "AgX"
    for look in ("AgX - High Contrast", "AgX - Punchy", "None"):
        try:
            scene.view_settings.look = look
            break
        except Exception:
            continue
    scene.view_settings.exposure = 0.14 if is_cyber else 0.16

    world = bpy.data.worlds.new(f"World_{style}")
    scene.world = world
    world.use_nodes = True
    nt_w = world.node_tree
    nt_w.nodes.clear()
    w_out = nt_w.nodes.new("ShaderNodeOutputWorld")
    w_bg = nt_w.nodes.new("ShaderNodeBackground")
    w_tex = nt_w.nodes.new("ShaderNodeTexCoord")
    w_sep = nt_w.nodes.new("ShaderNodeSeparateXYZ")
    w_ramp = nt_w.nodes.new("ShaderNodeValToRGB")
    w_ramp.color_ramp.elements[0].position = 0.0
    w_ramp.color_ramp.elements[1].position = 0.55
    if is_cyber:
        w_ramp.color_ramp.elements[0].color = (0.012, 0.016, 0.055, 1.0)
        w_ramp.color_ramp.elements[1].color = (0.003, 0.004, 0.015, 1.0)
    else:
        w_ramp.color_ramp.elements[0].color = (0.015, 0.025, 0.042, 1.0)
        w_ramp.color_ramp.elements[1].color = (0.005, 0.008, 0.016, 1.0)
    w_bg.inputs["Strength"].default_value = 0.90
    nt_w.links.new(w_tex.outputs["Generated"], w_sep.inputs["Vector"])
    nt_w.links.new(w_sep.outputs["Z"], w_ramp.inputs["Fac"])
    nt_w.links.new(w_ramp.outputs["Color"], w_bg.inputs["Color"])
    nt_w.links.new(w_bg.outputs["Background"], w_out.inputs["Surface"])

    def make_prism_mat(name, base_rgb, em_rgb, em_str, roughness, metallic, coat=0.25):
        mat = bpy.data.materials.new(name)
        try:
            mat.cycles.emission_sampling = "NONE"
        except Exception:
            pass
        mat.use_nodes = True
        nt = mat.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")

        z_shade = nt.nodes.new("ShaderNodeMapRange")
        z_shade.clamp = True
        z_shade.inputs["From Min"].default_value = 0.0
        z_shade.inputs["From Max"].default_value = 0.55
        z_shade.inputs["To Min"].default_value = 0.40
        z_shade.inputs["To Max"].default_value = 1.0

        comb = nt.nodes.new("ShaderNodeCombineColor")
        mix = nt.nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        mix.blend_type = "MULTIPLY"
        mix.inputs["Factor"].default_value = 1.0
        mix.inputs[6].default_value = (*base_rgb, 1.0)

        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
        if "Coat Weight" in bsdf.inputs:
            bsdf.inputs["Coat Weight"].default_value = coat
            bsdf.inputs["Coat Roughness"].default_value = 0.12
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = (*em_rgb, 1.0)
            bsdf.inputs["Emission Strength"].default_value = em_str

        nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])
        nt.links.new(sep.outputs["Z"], z_shade.inputs["Value"])
        nt.links.new(z_shade.outputs["Result"], comb.inputs["Red"])
        nt.links.new(z_shade.outputs["Result"], comb.inputs["Green"])
        nt.links.new(z_shade.outputs["Result"], comb.inputs["Blue"])
        nt.links.new(comb.outputs["Color"], mix.inputs[7])
        nt.links.new(mix.outputs[2], bsdf.inputs["Base Color"])
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
        return mat

    def make_emissive_mat(name, rgb, strength):
        mat = bpy.data.materials.new(name)
        try:
            mat.cycles.emission_sampling = "NONE"
        except Exception:
            pass
        mat.use_nodes = True
        nt = mat.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*rgb, 1.0)
        em.inputs["Strength"].default_value = strength
        nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
        return mat

    def make_pin_mat(name, base_rgb, em_rgb, em_str):
        mat = bpy.data.materials.new(name)
        try:
            mat.cycles.emission_sampling = "NONE"
        except Exception:
            pass
        mat.use_nodes = True
        nt = mat.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
        bsdf.inputs["Base Color"].default_value = (*base_rgb, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.14
        bsdf.inputs["Metallic"].default_value = 0.08
        if "Coat Weight" in bsdf.inputs:
            bsdf.inputs["Coat Weight"].default_value = 0.85
            bsdf.inputs["Coat Roughness"].default_value = 0.06
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = (*em_rgb, 1.0)
            bsdf.inputs["Emission Strength"].default_value = em_str
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
        return mat

    if is_cyber:
        # Tokyo-Night / Cyberpunk jewel palette: midnight navy -> electric teal -> ultraviolet -> neon magenta -> plasma amber
        RAMP = [
            ((0.012, 0.030, 0.090), (0.01, 0.05, 0.18), 0.03, 0.28, 0.34),
            ((0.014, 0.075, 0.185), (0.02, 0.16, 0.36), 0.05, 0.26, 0.32),
            ((0.018, 0.175, 0.320), (0.03, 0.36, 0.65), 0.09, 0.25, 0.30),
            ((0.045, 0.285, 0.460), (0.06, 0.56, 0.85), 0.14, 0.24, 0.28),
            ((0.160, 0.140, 0.520), (0.28, 0.24, 0.92), 0.18, 0.23, 0.26),
            ((0.360, 0.090, 0.560), (0.62, 0.16, 0.96), 0.24, 0.22, 0.24),
            ((0.680, 0.065, 0.380), (0.96, 0.10, 0.58), 0.34, 0.20, 0.20),
            ((0.900, 0.220, 0.100), (1.00, 0.32, 0.14), 0.48, 0.18, 0.16),
        ]
    else:
        RAMP = [
            ((0.06, 0.14, 0.21), (0.04, 0.12, 0.20), 0.015, 0.40, 0.18),
            ((0.10, 0.23, 0.30), (0.06, 0.18, 0.26), 0.020, 0.38, 0.20),
            ((0.18, 0.34, 0.40), (0.10, 0.24, 0.30), 0.025, 0.36, 0.22),
            ((0.40, 0.47, 0.49), (0.20, 0.26, 0.28), 0.025, 0.35, 0.20),
            ((0.64, 0.58, 0.49), (0.32, 0.28, 0.22), 0.035, 0.33, 0.24),
            ((0.77, 0.50, 0.28), (0.50, 0.30, 0.14), 0.065, 0.28, 0.42),
            ((0.85, 0.36, 0.19), (0.78, 0.30, 0.14), 0.120, 0.24, 0.52),
            ((0.90, 0.24, 0.18), (0.95, 0.28, 0.18), 0.200, 0.20, 0.46),
        ]

    mats = [make_prism_mat(f"UV_{style}_{i}", *spec, coat=0.35 if is_cyber else 0.22) for i, spec in enumerate(RAMP)]
    root = bpy.data.objects.new(f"ValpoRoot_{style}", None)
    scene.collection.objects.link(root)

    def uv_height(u: float) -> float:
        return 0.14 + 1.28 * (u ** 1.25)

    bm_bins = [bmesh.new() for _ in range(len(RAMP))]
    for item in data["uv_polys"]:
        u = max(0.0, min(0.9999, float(item["u"])))
        bidx = min(len(RAMP) - 1, int(u * len(RAMP)))
        h = uv_height(u)
        ring = item["ring"]
        bm = bm_bins[bidx]
        n = len(ring)
        bot_v = [bm.verts.new((x, y, 0.0)) for x, y in ring]
        top_v = [bm.verts.new((x, y, h)) for x, y in ring]
        try:
            bm.faces.new(top_v)
        except ValueError:
            pass
        for i in range(n):
            j = (i + 1) % n
            try:
                bm.faces.new((bot_v[i], bot_v[j], top_v[j], top_v[i]))
            except ValueError:
                pass

    for idx, bm in enumerate(bm_bins):
        mesh = bpy.data.meshes.new(f"UV_{style}_M_{idx}")
        bm.normal_update()
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"UV_{style}_O_{idx}", mesh)
        obj.data.materials.append(mats[idx])
        obj.parent = root
        scene.collection.objects.link(obj)

    shore_rgb = (0.04, 0.90, 1.0) if is_cyber else (0.35, 0.80, 0.94)
    mat_shore = make_emissive_mat(f"Shore_{style}", shore_rgb, 3.2 if is_cyber else 1.85)
    bm_shore = bmesh.new()
    for pts in data["outline_lines"]:
        for i in range(len(pts) - 1):
            x0, y0 = pts[i]
            x1, y1 = pts[i + 1]
            dx, dy = x1 - x0, y1 - y0
            sl = math.hypot(dx, dy)
            if sl < 0.01:
                continue
            nx, ny = -dy / sl * 0.015, dx / sl * 0.015
            v0 = bm_shore.verts.new((x0 - nx, y0 - ny, 0.04))
            v1 = bm_shore.verts.new((x1 - nx, y1 - ny, 0.04))
            v2 = bm_shore.verts.new((x1 + nx, y1 + ny, 0.04))
            v3 = bm_shore.verts.new((x0 + nx, y0 + ny, 0.04))
            try:
                bm_shore.faces.new((v0, v1, v2, v3))
            except ValueError:
                pass
    m_shore = bpy.data.meshes.new(f"ShoreM_{style}")
    bm_shore.to_mesh(m_shore)
    bm_shore.free()
    o_shore = bpy.data.objects.new(f"ShoreO_{style}", m_shore)
    o_shore.data.materials.append(mat_shore)
    o_shore.visible_shadow = False
    o_shore.parent = root
    scene.collection.objects.link(o_shore)

    if is_cyber:
        pin_mats = {
            "ruta3": make_pin_mat("CPinR3", (1.00, 0.05, 0.45), (1.00, 0.08, 0.50), 2.1),   # neon magenta
            "ruta2": make_pin_mat("CPinR2", (0.00, 0.85, 1.00), (0.00, 0.92, 1.00), 2.0),   # electric cyan
            "ruta1": make_pin_mat("CPinR1", (1.00, 0.62, 0.04), (1.00, 0.68, 0.06), 1.9),   # cyber amber
            "cediam": make_pin_mat("CPinCD", (0.05, 0.95, 0.36), (0.08, 1.00, 0.42), 2.2),  # acid emerald
        }
    else:
        pin_mats = {
            "ruta3": make_pin_mat("EPinR3", (0.92, 0.04, 0.10), (1.00, 0.06, 0.14), 1.75),
            "ruta2": make_pin_mat("EPinR2", (0.02, 0.72, 0.80), (0.02, 0.88, 0.96), 1.65),
            "ruta1": make_pin_mat("EPinR1", (0.95, 0.56, 0.03), (1.00, 0.64, 0.04), 1.60),
            "cediam": make_pin_mat("EPinCD", (0.04, 0.82, 0.28), (0.06, 0.96, 0.34), 2.00),
        }
    stem_mat = make_prism_mat(f"Stem_{style}", (0.86, 0.90, 0.96), (0.40, 0.65, 0.85), 0.55 if is_cyber else 0.42, 0.16, 0.88, coat=0.45)

    # Guarantee ALL 10 schools rise cleanly above nearby tall UV prisms (zero occluded pins!)
    for s in data["schools"]:
        base_z = uv_height(float(s["u"]))
        top_z = max(base_z + 0.78, 1.68) + 0.44 * min(1.0, float(s["seats"]) / 530.0)
        pin_h = top_z - base_z
        x, y = float(s["x"]), float(s["y"])
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.026, depth=pin_h, location=(x, y, base_z + pin_h * 0.5))
        cyl = bpy.context.active_object
        cyl.data.materials.append(stem_mat)
        cyl.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.122, location=(x, y, top_z + 0.08))
        sph = bpy.context.active_object
        sph.data.materials.append(pin_mats[s["kind"]])
        sph.parent = root
        bpy.ops.mesh.primitive_torus_add(major_radius=0.155, minor_radius=0.019, location=(x, y, base_z + 0.03))
        tor = bpy.context.active_object
        tor.data.materials.append(pin_mats[s["kind"]])
        tor.parent = root

    for c in data["cediam"]:
        base_z = uv_height(float(c["u"]))
        top_z = max(base_z + 1.45, 2.05)
        pin_h = top_z - base_z
        x, y = float(c["x"]), float(c["y"])
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.032, depth=pin_h, location=(x, y, base_z + pin_h * 0.5))
        cyl = bpy.context.active_object
        cyl.data.materials.append(stem_mat)
        cyl.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.165, location=(x, y, top_z + 0.10))
        sph = bpy.context.active_object
        sph.data.materials.append(pin_mats["cediam"])
        sph.parent = root
        for rr in (0.28, 0.54):
            bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.020, location=(x, y, base_z + 0.05))
            tor = bpy.context.active_object
            tor.data.materials.append(pin_mats["cediam"])
            tor.parent = root

    # Glossy coastal grid floor
    bpy.ops.mesh.primitive_plane_add(size=90.0, location=(0.0, 0.0, -0.02))
    floor = bpy.context.active_object
    mat_floor = bpy.data.materials.new(f"Floor_{style}")
    try:
        mat_floor.cycles.emission_sampling = "NONE"
    except Exception:
        pass
    mat_floor.use_nodes = True
    nt = mat_floor.node_tree
    nt.nodes.clear()
    out_f = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf_f = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex_f = nt.nodes.new("ShaderNodeTexCoord")
    sep_f = nt.nodes.new("ShaderNodeSeparateXYZ")

    def axis_grid(src_socket, step=1.15, width=0.011):
        mod = nt.nodes.new("ShaderNodeMath")
        mod.operation = "PINGPONG"
        mod.inputs[1].default_value = step * 0.5
        lt = nt.nodes.new("ShaderNodeMath")
        lt.operation = "LESS_THAN"
        lt.inputs[1].default_value = width
        nt.links.new(src_socket, mod.inputs[0])
        nt.links.new(mod.outputs["Value"], lt.inputs[0])
        return lt.outputs["Value"]

    gmax = nt.nodes.new("ShaderNodeMath")
    gmax.operation = "MAXIMUM"
    nt.links.new(axis_grid(sep_f.outputs["X"]), gmax.inputs[0])
    nt.links.new(axis_grid(sep_f.outputs["Y"]), gmax.inputs[1])

    vlen = nt.nodes.new("ShaderNodeVectorMath")
    vlen.operation = "LENGTH"
    nt.links.new(tex_f.outputs["Object"], vlen.inputs[0])
    fade = nt.nodes.new("ShaderNodeMapRange")
    fade.clamp = True
    fade.inputs["From Min"].default_value = 3.0
    fade.inputs["From Max"].default_value = 12.8
    fade.inputs["To Min"].default_value = 1.0
    fade.inputs["To Max"].default_value = 0.0
    nt.links.new(vlen.outputs["Value"], fade.inputs["Value"])

    gvis = nt.nodes.new("ShaderNodeMath")
    gvis.operation = "MULTIPLY"
    nt.links.new(gmax.outputs["Value"], gvis.inputs[0])
    nt.links.new(fade.outputs["Result"], gvis.inputs[1])

    escale = nt.nodes.new("ShaderNodeMath")
    escale.operation = "MULTIPLY"
    escale.inputs[1].default_value = 0.22 if is_cyber else 0.11
    nt.links.new(gvis.outputs["Value"], escale.inputs[0])

    bsdf_f.inputs["Base Color"].default_value = (0.005, 0.008, 0.022, 1.0) if is_cyber else (0.008, 0.015, 0.025, 1.0)
    bsdf_f.inputs["Roughness"].default_value = 0.18 if is_cyber else 0.22
    bsdf_f.inputs["Metallic"].default_value = 0.34 if is_cyber else 0.28
    if "Coat Weight" in bsdf_f.inputs:
        bsdf_f.inputs["Coat Weight"].default_value = 0.60
        bsdf_f.inputs["Coat Roughness"].default_value = 0.07
    if "Emission Color" in bsdf_f.inputs:
        bsdf_f.inputs["Emission Color"].default_value = (0.08, 0.65, 1.0, 1.0) if is_cyber else (0.20, 0.52, 0.72, 1.0)
        nt.links.new(escale.outputs["Value"], bsdf_f.inputs["Emission Strength"])
    nt.links.new(tex_f.outputs["Object"], sep_f.inputs["Vector"])
    nt.links.new(bsdf_f.outputs["BSDF"], out_f.inputs["Surface"])
    floor.data.materials.append(mat_floor)

    def add_area_light(name, loc, target, energy, size, rgb):
        ld = bpy.data.lights.new(name, type="AREA")
        ld.energy = energy
        ld.size = size
        ld.color = rgb
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = (mathutils.Vector(target) - mathutils.Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(lo)

    if is_cyber:
        add_area_light("CyberCyanKey", (-9.5, 10.5, 6.4), (0.0, -0.3, 0.6), 1650.0, 3.8, (0.14, 0.86, 1.0))
        add_area_light("CyberMagentaRim", (10.5, -8.5, 6.2), (0.0, 0.0, 0.6), 1450.0, 4.4, (1.0, 0.18, 0.62))
        add_area_light("CyberWarmAccent", (-2.0, -10.0, 7.5), (0.0, 0.0, 0.5), 520.0, 5.5, (1.0, 0.68, 0.34))
        add_area_light("CyberZenith", (0.0, 2.0, 14.0), (0.0, 0.0, 0.4), 380.0, 8.5, (0.36, 0.48, 1.0))
    else:
        add_area_light("WarmCoastalKey", (-9.5, 10.5, 6.2), (0.0, -0.3, 0.5), 1850.0, 3.6, (1.0, 0.88, 0.74))
        add_area_light("CoolBayRim", (10.5, -8.5, 6.5), (0.0, 0.0, 0.6), 1300.0, 4.8, (0.34, 0.72, 1.0))
        add_area_light("SoftZenithFill", (0.0, 2.0, 14.0), (0.0, 0.0, 0.4), 480.0, 8.5, (0.86, 0.91, 1.0))

    suffix = "cyberpunk" if is_cyber else "hero"
    suffix_plate = "cyberpunk" if is_cyber else "plate"

    # SHOT 1: Dramatic bay-to-hills cover shot
    root.rotation_euler = (0.0, 0.0, math.radians(12.0))
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1320
    cam1_d = bpy.data.cameras.new(f"Cam1_{style}")
    cam1_d.lens = 46.0
    cam1_d.shift_y = 0.04  # raises the relief slightly so less empty sky sits on Slide 01
    cam1_d.dof.use_dof = False
    cam1_o = bpy.data.objects.new(f"Cam1_{style}", cam1_d)
    scene.collection.objects.link(cam1_o)
    cam1_o.location = (-4.8, 12.6, 6.6)
    cam1_o.rotation_euler = (mathutils.Vector((0.1, -0.3, 0.75)) - cam1_o.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam1_o

    out_cover = OUT_DIR / (f"valparaiso_uv_cover_{suffix}.png")
    scene.render.filepath = str(out_cover)
    bpy.ops.render.render(write_still=True)

    # SHOT 2: Elevated 3/4 analytical plate — all 11 beacons cleanly visible inside frame
    root.rotation_euler = (0.0, 0.0, math.radians(-8.0))
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 1040
    cam2_d = bpy.data.cameras.new(f"Cam2_{style}")
    cam2_d.lens = 42.5
    cam2_d.shift_x = 0.02
    cam2_d.shift_y = -0.01
    cam2_d.dof.use_dof = False
    cam2_o = bpy.data.objects.new(f"Cam2_{style}", cam2_d)
    scene.collection.objects.link(cam2_o)
    cam2_o.location = (2.4, 12.2, 10.4)
    cam2_o.rotation_euler = (mathutils.Vector((-0.15, -0.25, 0.55)) - cam2_o.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam2_o

    out_plate = OUT_DIR / (f"valparaiso_uv_cuidados_{suffix_plate}.png")
    scene.render.filepath = str(out_plate)
    bpy.ops.render.render(write_still=True)

    return {
        "style": style,
        "cover": {"path": str(out_cover), "bytes": out_cover.stat().st_size},
        "plate": {"path": str(out_plate), "bytes": out_plate.stat().st_size},
    }


def main() -> None:
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser()
    ap.add_argument("--style", default="both", choices=["editorial", "cyberpunk", "both"])
    args = ap.parse_args(argv)
    styles = ["editorial", "cyberpunk"] if args.style == "both" else [args.style]
    results = [render_style(s) for s in styles]
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
