"""
cartoon3d.py —— hep-nature-figure Nature Physics 3D Asset & Shader Library (v8.0)
=================================================================================
Zero-AI, parametric, Nature Physics 3D scientific illustration engine.
v8.0 "Structured Luminosity" (有骨架的通透感 — calibrated via 2-round ChatGPT + Pro visual audit):
  1. Warm luminous Principled Volume QGP (#F7D85B -> #F2A14A -> #D96A43 -> #E8A08B, low grey absorption,
     controlled warm emission — radiant & translucent, NEVER muddy grey smoke and NEVER white blowout!)
  2. Dual-layer Cylindrical QGP (Thin Fresnel Skeleton Shell + Warm Interior Volume + Bronze End-Rings)
  3. Hot-kernel event vertex (#B44A36 base + #E98652 warm emission 0.75 — energetic, not LED lightbulb!)
  4. Tapered curved jet tracks as hero + ultra-lightweight zero-ring cones (alpha 0.14-0.22: "线比面重要")
  5. Unified sans-serif Nature SVG typography + mandatory pre-render 3D physics_gate.py
"""
import json
import math
import random
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


# ── Curated Nature Editorial Palette (linear-friendly sRGB tuples) ──────────
PALETTE = {
    "coral":     (0.84, 0.21, 0.16),
    "crimson":   (0.74, 0.11, 0.14),
    "amber":     (0.96, 0.46, 0.08),
    "gold":      (0.98, 0.72, 0.14),
    "indigo":    (0.24, 0.22, 0.76),
    "royal":     (0.16, 0.42, 0.82),
    "slate":     (0.36, 0.50, 0.68),
    "teal":      (0.08, 0.52, 0.50),
    "plum":      (0.56, 0.20, 0.56),
    "pearl":     (0.84, 0.88, 0.93),
    "charcoal":  (0.18, 0.22, 0.28),
    "graphite":  (0.34, 0.38, 0.44),
}

# v20.2 ChatGPT-calibrated Nature Editorial Palette (linear sRGB equivalents)
EDITORIAL_PALETTE = {
    "qgp_core":     (0.70, 0.18, 0.06),  # #D97543
    "medium_rim":   (0.87, 0.41, 0.17),  # #F0AC72
    "participants": (0.51, 0.12, 0.10),  # #BD6258
    "spectators":   (0.16, 0.24, 0.34),  # #71869E
    "current":      (0.02, 0.24, 0.15),  # #25866C
    "bfield":       (0.08, 0.07, 0.35),  # #514CA0
}


# ── 1. Nature Editorial Studio Scene & Softbox Lighting ─────────────────────
def setup_studio(res_x=1800, res_y=1200, ortho_scale=16.0, samples=32, cam_elev_deg=26.0, cam_azim_deg=-22.0,
                 target=(0.0, 0.0, 0.0)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 3
    scene.cycles.transparent_max_bounces = 12
    scene.cycles.volume_bounces = 0
    scene.cycles.volume_step_rate = 1.6
    scene.cycles.volume_max_steps = 64

    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.film_transparent = True  # Composite over pure #FFFFFF white!

    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = -0.18

    # Procedural Studio Softbox Gradient World (cool-white zenith -> soft neutral horizon -> warm bounce)
    world = bpy.data.worlds.new("NatureEditorialWorld")
    scene.world = world
    world.use_nodes = True
    wn, wl = world.node_tree.nodes, world.node_tree.links
    wn.clear()
    w_out = wn.new("ShaderNodeOutputWorld")
    w_bg = wn.new("ShaderNodeBackground")
    w_tc = wn.new("ShaderNodeTexCoord")
    w_sep = wn.new("ShaderNodeSeparateXYZ")
    w_ramp = wn.new("ShaderNodeValToRGB")
    w_ramp.color_ramp.elements[0].position = 0.0
    w_ramp.color_ramp.elements[0].color = (0.78, 0.80, 0.86, 1.0)  # Soft cool studio floor bounce
    w_ramp.color_ramp.elements[1].position = 0.85
    w_ramp.color_ramp.elements[1].color = (0.86, 0.93, 1.0, 1.0)   # Clean crisp overhead softbox
    e_mid = w_ramp.color_ramp.elements.new(0.48)
    e_mid.color = (0.98, 0.96, 0.93, 1.0)                          # Warm neutral horizon band
    w_bg.inputs["Strength"].default_value = 0.42
    wl.new(w_tc.outputs["Generated"], w_sep.inputs["Vector"])
    wl.new(w_sep.outputs["Z"], w_ramp.inputs["Fac"])
    wl.new(w_ramp.outputs["Color"], w_bg.inputs["Color"])
    wl.new(w_bg.outputs["Background"], w_out.inputs["Surface"])

    # Orthographic camera aimed at origin
    cam_data = bpy.data.cameras.new("OrthoCam")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = ortho_scale
    cam_obj = bpy.data.objects.new("OrthoCam", cam_data)
    scene.collection.objects.link(cam_obj)
    dist = 28.0
    el = math.radians(cam_elev_deg)
    az = math.radians(cam_azim_deg)
    tgt = Vector(target)
    cam_pos = tgt + Vector((
        dist * math.cos(el) * math.sin(az),
        -dist * math.cos(el) * math.cos(az),
        dist * math.sin(el),
    ))
    cam_obj.location = cam_pos
    direction = (tgt - cam_pos).normalized()
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam_obj

    # 3-Point Nature Editorial Softboxes (large diffused area lights for silky specular wrap!)
    def _light(name, loc, energy, size, col):
        ld = bpy.data.lights.new(name, type="AREA")
        ld.shape = "DISK"
        ld.energy = energy
        ld.size = size
        ld.color = col
        lo = bpy.data.objects.new(name, ld)
        scene.collection.objects.link(lo)
        lo.location = Vector(loc)
        d = (Vector((0, 0, 0)) - lo.location).normalized()
        lo.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

    _light("KeySoftbox",  (-11.0, -12.0, 15.0), 1750.0, 12.0, (1.0, 0.97, 0.92))
    _light("FillSoftbox", ( 13.0,  -9.0,  5.0),  560.0, 14.0, (0.86, 0.94, 1.0))
    _light("RimSoftbox",  (  4.0,  14.0, 12.0),  820.0,  9.5, (1.0, 0.95, 0.88))

    # Blender 4.5 Compositor: Clean AlphaOver on pure #FFFFFF white (Glare/Bloom REMOVED per GPT audit to eliminate blowout!)
    scene.use_nodes = True
    cn, cl = scene.node_tree.nodes, scene.node_tree.links
    cn.clear()
    rl = cn.new("CompositorNodeRLayers")
    ao_node = cn.new("CompositorNodeAlphaOver")
    ao_node.inputs[1].default_value = (1.14, 1.14, 1.14, 1.0)  # Exact RGB(255,255,255) at exposure=-0.18
    comp = cn.new("CompositorNodeComposite")
    cl.new(rl.outputs["Image"], ao_node.inputs[2])
    cl.new(ao_node.outputs["Image"], comp.inputs["Image"])
    return scene, cam_obj


# ── 2. Nature Editorial Materials (AO + SSS + Satin Clearcoat) ──────────────
def make_glossy_cartoon_mat(name, color, roughness=0.46, coat=0.18, emission=0.0, sss=0.18, ao_dist=0.75):
    """Editorial satin-jade 3D material with Ambient Occlusion crevice shading & subtle SSS."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")

    # Ambient Occlusion multiplies crevice depth into Base Color (instant Pixar/Nature sculpt!)
    ao = nodes.new("ShaderNodeAmbientOcclusion")
    ao.samples = 8
    ao.inputs["Distance"].default_value = ao_dist
    ao.inputs["Color"].default_value = (*color, 1.0)

    ao_ramp = nodes.new("ShaderNodeValToRGB")
    ao_ramp.color_ramp.elements[0].position = 0.15
    ao_ramp.color_ramp.elements[0].color = (0.48, 0.46, 0.52, 1.0)  # Soft cool crevice shadow
    ao_ramp.color_ramp.elements[1].position = 0.95
    ao_ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)

    mix_col = nodes.new("ShaderNodeMix")
    mix_col.data_type = "RGBA"
    mix_col.blend_type = "MULTIPLY"
    mix_col.inputs["Factor"].default_value = 0.82
    mix_col.inputs["A"].default_value = (*color, 1.0)

    links.new(ao.outputs["AO"], ao_ramp.inputs["Fac"])
    links.new(ao_ramp.outputs["Color"], mix_col.inputs["B"])
    links.new(mix_col.outputs["Result"], bsdf.inputs["Base Color"])

    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Specular IOR Level"].default_value = 0.55
    bsdf.inputs["Coat Weight"].default_value = coat
    bsdf.inputs["Coat Roughness"].default_value = 0.16
    if sss > 0.0:
        bsdf.inputs["Subsurface Weight"].default_value = sss
        bsdf.inputs["Subsurface Radius"].default_value = (0.35, 0.22, 0.18)
        bsdf.inputs["Subsurface Scale"].default_value = 0.18
    if emission > 0.0:
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission

    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_translucent_qgp_mat(name, mode="crisp_dome"):
    """Turbulent multi-octave luminous QGP plasma shader (no more featureless plastic eggs!).
       - 'crisp_dome': luminous turbulent golden-amber-crimson 3D plasma dome with Fresnel rim glow
       - 'feathered': airy turbulent fiery-vermilion plasma cloud fading softly to zero edge
    """
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")

    lw = nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.42 if mode == "crisp_dome" else 0.48

    # 3D procedural plasma turbulence
    tc = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2.6 if mode == "crisp_dome" else 2.2
    noise.inputs["Detail"].default_value = 5.0
    noise.inputs["Roughness"].default_value = 0.58
    noise.inputs["Distortion"].default_value = 1.15
    links.new(tc.outputs["Object"], noise.inputs["Vector"])

    # Blend Facing (radial dome gradient) + 28% procedural plasma swirl
    mix_fac = nodes.new("ShaderNodeMix")
    mix_fac.data_type = "FLOAT"
    mix_fac.inputs["Factor"].default_value = 0.28 if mode == "crisp_dome" else 0.22
    links.new(lw.outputs["Facing"], mix_fac.inputs["A"])
    links.new(noise.outputs["Fac"], mix_fac.inputs["B"])

    col_ramp = nodes.new("ShaderNodeValToRGB")
    if mode == "crisp_dome":
        # Set [0] and [1] BEFORE calling .new() so index 1 never shifts!
        col_ramp.color_ramp.elements[0].position = 0.08
        col_ramp.color_ramp.elements[0].color = (1.0, 0.82, 0.18, 1.0)   # Hot golden-amber center
        col_ramp.color_ramp.elements[1].position = 1.0
        col_ramp.color_ramp.elements[1].color = (0.58, 0.05, 0.02, 1.0)  # Deep ruby rim
        e1 = col_ramp.color_ramp.elements.new(0.45)
        e1.color = (1.0, 0.40, 0.03, 1.0)                                # Luminous amber-orange
        e2 = col_ramp.color_ramp.elements.new(0.76)
        e2.color = (0.88, 0.14, 0.02, 1.0)                               # Rich fiery vermilion
    else:
        # Rich molten crimson-amber plasma — [0] and [1] set BEFORE .new()!
        col_ramp.color_ramp.elements[0].position = 0.04
        col_ramp.color_ramp.elements[0].color = (1.0, 0.48, 0.04, 1.0)   # Incandescent molten amber core
        col_ramp.color_ramp.elements[1].position = 0.98
        col_ramp.color_ramp.elements[1].color = (0.62, 0.04, 0.02, 1.0)  # Deep molten crimson outer wisp
        e1 = col_ramp.color_ramp.elements.new(0.42)
        e1.color = (0.94, 0.16, 0.02, 1.0)                               # Vivid fiery vermilion
        e2 = col_ramp.color_ramp.elements.new(0.72)
        e2.color = (0.78, 0.07, 0.02, 1.0)                               # Rich crimson mid-edge
    links.new(mix_fac.outputs["Result"], col_ramp.inputs["Fac"])

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.24
    bsdf.inputs["Specular IOR Level"].default_value = 0.42
    bsdf.inputs["Coat Weight"].default_value = 0.30 if mode == "crisp_dome" else 0.0
    bsdf.inputs["Emission Strength"].default_value = 0.58 if mode == "crisp_dome" else 0.52
    links.new(col_ramp.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(col_ramp.outputs["Color"], bsdf.inputs["Emission Color"])

    transp = nodes.new("ShaderNodeBsdfTransparent")
    op_ramp = nodes.new("ShaderNodeValToRGB")
    op_ramp.color_ramp.interpolation = "EASE"
    if mode == "crisp_dome":
        op_ramp.color_ramp.elements[0].position = 0.0
        op_ramp.color_ramp.elements[0].color = (0.90, 0.90, 0.90, 1.0)
        op_ramp.color_ramp.elements[1].position = 1.0
        op_ramp.color_ramp.elements[1].color = (0.98, 0.98, 0.98, 1.0)
    else:
        # CRITICAL FIX: Set [0] and [1] BEFORE .new() so opacity genuinely reaches 0.0 at grazing edge!
        op_ramp.color_ramp.elements[0].position = 0.0
        op_ramp.color_ramp.elements[0].color = (0.62, 0.62, 0.62, 1.0)
        op_ramp.color_ramp.elements[1].position = 0.88
        op_ramp.color_ramp.elements[1].color = (0.0, 0.0, 0.0, 1.0)
        em = op_ramp.color_ramp.elements.new(0.46)
        em.color = (0.36, 0.36, 0.36, 1.0)
    links.new(lw.outputs["Facing"], op_ramp.inputs["Fac"])

    mix = nodes.new("ShaderNodeMixShader")
    links.new(op_ramp.outputs["Color"], mix.inputs["Fac"])
    links.new(transp.outputs["BSDF"], mix.inputs[1])
    links.new(bsdf.outputs["BSDF"], mix.inputs[2])
    links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return mat


def make_soft_glow_mat(name, color=(1.0, 0.85, 0.28), strength=2.6, peak_alpha=0.88):
    """Feathered radial optical glow sphere (Facing -> 0.0 at rim: ZERO hard disc/sticker border!)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    lw = nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.50
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "EASE"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (peak_alpha, peak_alpha, peak_alpha, 1.0)
    ramp.color_ramp.elements[1].position = 0.78
    ramp.color_ramp.elements[1].color = (0.0, 0.0, 0.0, 1.0)
    e_mid = ramp.color_ramp.elements.new(0.38)
    e_mid.color = (peak_alpha * 0.42, peak_alpha * 0.42, peak_alpha * 0.42, 1.0)
    links.new(lw.outputs["Facing"], ramp.inputs["Fac"])
    emit = nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (*color, 1.0)
    emit.inputs["Strength"].default_value = strength
    transp = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    links.new(ramp.outputs["Color"], mix.inputs["Fac"])
    links.new(transp.outputs["BSDF"], mix.inputs[1])
    links.new(emit.outputs["Emission"], mix.inputs[2])
    links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return mat


def make_midplane_mat(name="ReactionPlaneWhite", opacity=0.50):
    """Shadeless pure-white architectural frosted glass midplane."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    emit = nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    emit.inputs["Strength"].default_value = 1.12
    transp = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    mix.inputs["Fac"].default_value = opacity
    links.new(transp.outputs["BSDF"], mix.inputs[1])
    links.new(emit.outputs["Emission"], mix.inputs[2])
    links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return mat


def make_fresnel_glass_mat(name="FresnelShell", color=(0.55, 0.68, 0.86), edge_opacity=0.34, core_opacity=0.05):
    """Ultra-clean frosted glass envelope (nearly invisible center, crisp editorial Fresnel rim)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    lw = nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.35
    op_ramp = nodes.new("ShaderNodeValToRGB")
    op_ramp.color_ramp.interpolation = "EASE"
    op_ramp.color_ramp.elements[0].position = 0.0
    op_ramp.color_ramp.elements[0].color = (core_opacity, core_opacity, core_opacity, 1.0)
    op_ramp.color_ramp.elements[1].position = 0.92
    op_ramp.color_ramp.elements[1].color = (edge_opacity, edge_opacity, edge_opacity, 1.0)
    links.new(lw.outputs["Facing"], op_ramp.inputs["Fac"])
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.18
    bsdf.inputs["Coat Weight"].default_value = 0.60
    transp = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    links.new(op_ramp.outputs["Color"], mix.inputs["Fac"])
    links.new(transp.outputs["BSDF"], mix.inputs[1])
    links.new(bsdf.outputs["BSDF"], mix.inputs[2])
    links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return mat


# ── 3. Reusable 3D Nature Editorial Components ──────────────────────────────
def add_reaction_plane(width=11.0, depth=11.0, nx=8, ny=8, z_height=0.0, opacity=0.50, grid_col=(0.74, 0.78, 0.84)):
    """Architectural frosted-white 3D reaction-plane grid with ultra-delicate hairline bars."""
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0.0, 0.0, z_height))
    plane = bpy.context.active_object
    plane.name = "ReactionPlane_Surface"
    plane.scale = (width, depth, 1.0)
    plane.visible_shadow = False
    plane.data.materials.append(make_midplane_mat("ReactionPlaneMat", opacity=opacity))

    mat_grid = make_glossy_cartoon_mat("GridLineMat", grid_col, roughness=0.5, coat=0.0, emission=0.45, sss=0.0)
    def _bar(name, p0, p1, r=0.011):
        v = Vector(p1) - Vector(p0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=r, depth=v.length, location=(Vector(p0) + Vector(p1)) * 0.5)
        o = bpy.context.active_object
        o.name = name
        o.visible_shadow = False
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(v.normalized())
        o.data.materials.append(mat_grid)

    for i in range(nx + 1):
        x = -width * 0.5 + width * i / nx
        r = 0.018 if i in (0, nx) else 0.010
        _bar(f"GridX_{i}", (x, -depth * 0.5, z_height + 0.004), (x, depth * 0.5, z_height + 0.004), r)
    for j in range(ny + 1):
        y = -depth * 0.5 + depth * j / ny
        r = 0.018 if j in (0, ny) else 0.010
        _bar(f"GridY_{j}", (-width * 0.5, y, z_height + 0.004), (width * 0.5, y, z_height + 0.004), r)
    return plane


def make_volume_qgp_mat(name="QGP_PrincipledVolume", density_scale=1.55, emission_scale=0.58, shape="sphere"):
    """v17.0 Vibrant Luminous Principled Volume QGP (User + GPT v18 calibration):
    Rich incandescent gold-core -> saturated tangerine -> deep crimson-vermilion radial volume
    with unmistakable chromatic brilliance on pure #FFFFFF white (never pale/washed-out, never muddy grey).
    """
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")

    tc = nodes.new("ShaderNodeTexCoord")
    if shape == "cylinder_x":
        sep = nodes.new("ShaderNodeSeparateXYZ")
        links.new(tc.outputs["Object"], sep.inputs["Vector"])
        comb = nodes.new("ShaderNodeCombineXYZ")
        links.new(sep.outputs["X"], comb.inputs["X"])
        links.new(sep.outputs["Y"], comb.inputs["Y"])
        comb.inputs["Z"].default_value = 0.0
        vlen = nodes.new("ShaderNodeVectorMath")
        vlen.operation = "LENGTH"
        links.new(comb.outputs["Vector"], vlen.inputs[0])
    else:
        vlen = nodes.new("ShaderNodeVectorMath")
        vlen.operation = "LENGTH"
        links.new(tc.outputs["Object"], vlen.inputs[0])

    # Concentrated radial density profile with strong mid-shell chromatic presence
    d_ramp = nodes.new("ShaderNodeValToRGB")
    d_ramp.color_ramp.interpolation = "EASE"
    d_ramp.color_ramp.elements[0].position = 0.0
    d_ramp.color_ramp.elements[0].color = (1.0, 1.0, 1.0, 1.0)
    d_ramp.color_ramp.elements[1].position = 0.96
    d_ramp.color_ramp.elements[1].color = (0.0, 0.0, 0.0, 1.0)
    e_mid = d_ramp.color_ramp.elements.new(0.46)
    e_mid.color = (0.64, 0.64, 0.64, 1.0)
    links.new(vlen.outputs["Value"], d_ramp.inputs["Fac"])

    # Subtle organic turbulence
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2.4
    noise.inputs["Detail"].default_value = 3.5
    noise.inputs["Roughness"].default_value = 0.45
    links.new(tc.outputs["Object"], noise.inputs["Vector"])

    n_map = nodes.new("ShaderNodeMapRange")
    n_map.inputs["From Min"].default_value = 0.25
    n_map.inputs["From Max"].default_value = 0.78
    n_map.inputs["To Min"].default_value = 0.80
    n_map.inputs["To Max"].default_value = 1.22
    links.new(noise.outputs["Fac"], n_map.inputs["Value"])

    d_mul1 = nodes.new("ShaderNodeMath")
    d_mul1.operation = "MULTIPLY"
    links.new(d_ramp.outputs["Color"], d_mul1.inputs[0])
    links.new(n_map.outputs["Result"], d_mul1.inputs[1])

    d_mul2 = nodes.new("ShaderNodeMath")
    d_mul2.operation = "MULTIPLY"
    d_mul2.inputs[1].default_value = density_scale
    links.new(d_mul1.outputs["Value"], d_mul2.inputs[0])

    # v17.0 Vibrant Nature-grade thermal plasma ramp: golden core -> fiery orange -> rich crimson aura
    c_ramp = nodes.new("ShaderNodeValToRGB")
    c_ramp.color_ramp.elements[0].position = 0.05
    c_ramp.color_ramp.elements[0].color = (1.00, 0.76, 0.14, 1.0)   # Luminous molten gold core
    c_ramp.color_ramp.elements[1].position = 0.92
    c_ramp.color_ramp.elements[1].color = (0.78, 0.09, 0.04, 1.0)   # Deep crimson outer plasma
    c_mid1 = c_ramp.color_ramp.elements.new(0.32)
    c_mid1.color = (0.98, 0.34, 0.03, 1.0)                          # Vivid fiery orange
    c_mid2 = c_ramp.color_ramp.elements.new(0.64)
    c_mid2.color = (0.88, 0.14, 0.03, 1.0)                          # Rich vermilion-red
    links.new(vlen.outputs["Value"], c_ramp.inputs["Fac"])

    em_mul = nodes.new("ShaderNodeMath")
    em_mul.operation = "MULTIPLY"
    em_mul.inputs[1].default_value = emission_scale
    links.new(d_ramp.outputs["Color"], em_mul.inputs[0])

    vol = nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Anisotropy"].default_value = 0.12
    links.new(c_ramp.outputs["Color"], vol.inputs["Color"])
    links.new(d_mul2.outputs["Value"], vol.inputs["Density"])
    links.new(c_ramp.outputs["Color"], vol.inputs["Emission Color"])
    links.new(em_mul.outputs["Value"], vol.inputs["Emission Strength"])

    links.new(vol.outputs["Volume"], out.inputs["Volume"])
    return mat


def _make_hydro_contour_mat(name="QGP_HydroContourMat"):
    """Event-by-event hydro / IP-Glasma thermal energy-density contour shader:
    hot white-yellow peaks -> crimson -> indigo/cyan cooler outer boundary (lumpy organic QGP!).
    """
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    lw = nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.45
    tc = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 3.4
    noise.inputs["Detail"].default_value = 4.0
    noise.inputs["Distortion"].default_value = 0.85
    links.new(tc.outputs["Object"], noise.inputs["Vector"])

    # Combine radial facing + lumpy noise for realistic hot-spot density contours
    mix_f = nodes.new("ShaderNodeMix")
    mix_f.data_type = "FLOAT"
    mix_f.inputs["Factor"].default_value = 0.42
    links.new(lw.outputs["Facing"], mix_f.inputs["A"])
    links.new(noise.outputs["Fac"], mix_f.inputs["B"])

    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.14
    ramp.color_ramp.elements[0].color = (1.0, 0.94, 0.45, 1.0)    # White-yellow energy-density hot spots
    ramp.color_ramp.elements[1].position = 0.92
    ramp.color_ramp.elements[1].color = (0.14, 0.46, 0.82, 1.0)   # Cool cyan-blue outer edge
    e1 = ramp.color_ramp.elements.new(0.42)
    e1.color = (0.94, 0.24, 0.08, 1.0)                            # Hot crimson-orange mid contour
    e2 = ramp.color_ramp.elements.new(0.68)
    e2.color = (0.20, 0.72, 0.56, 1.0)                            # Teal-emerald cooler transition
    links.new(mix_f.outputs["Result"], ramp.inputs["Fac"])

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.26
    bsdf.inputs["Coat Weight"].default_value = 0.35
    bsdf.inputs["Emission Strength"].default_value = 0.45
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Emission Color"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def _make_hadronizing_cool_mat(name="QGP_HadronizingCoolMat"):
    """Cool freeze-out / hadronizing medium (ALICE-style sculpted silver-slate / glacial-blue blob)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    lw = nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.42
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.86, 0.90, 0.95, 1.0)   # Bright alabaster-ice core
    ramp.color_ramp.elements[1].position = 0.96
    ramp.color_ramp.elements[1].color = (0.36, 0.44, 0.54, 1.0)   # Sculpted cool slate rim
    e1 = ramp.color_ramp.elements.new(0.55)
    e1.color = (0.62, 0.69, 0.78, 1.0)
    links.new(lw.outputs["Facing"], ramp.inputs["Fac"])

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.32
    bsdf.inputs["Coat Weight"].default_value = 0.30
    bsdf.inputs["Subsurface Weight"].default_value = 0.25
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def _displace_organic(obj, strength=0.22, noise_scale=1.6, seed=1):
    """Apply subtle organic lumpy displacement to break smooth mathematical-ellipsoid look."""
    tex = bpy.data.textures.new(f"OrgDispTex_{seed}", type="CLOUDS")
    tex.noise_scale = noise_scale
    tex.noise_depth = 2
    mod = obj.modifiers.new("OrganicDisplace", "DISPLACE")
    mod.texture = tex
    mod.strength = strength
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier="OrganicDisplace")


def add_qgp_fireball(center=(0, 0, 0), radii=(2.8, 2.2, 2.7), mode="thermal_volume"):
    """Multi-Morphology QGP Engine (v9.0) — different physics scenes get distinct QGP looks:
       - 'thermal_volume' (alias 'feathered'): molten crimson-amber Principled Volume (EM/jet quenching)
       - 'anisotropic_dome' (alias 'crisp_dome'): crisp golden-orange 3D dome (elliptic flow / pressure)
       - 'hydro_contour_core': lumpy organically-displaced thermal energy-density contour core (IP-Glasma/hydro)
       - 'vortical_swirl': flattened rotating indigo-cyan turbulent fluid disc (vorticity / spin)
       - 'hadronizing_cool_cloud': lumpy cool silver-slate freeze-out medium (ALICE hadronization)
    """
    if mode == "vortical_swirl":
        return add_swirl_qgp_disc(center=center, radii=(radii[0], radii[1], min(radii[2], 0.36)))

    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=40, radius=1.0, location=center)
    obj = bpy.context.active_object
    obj.name = f"QGP_{mode}"
    obj.scale = radii
    bpy.ops.object.shade_smooth()

    if mode in ("thermal_volume", "feathered", "rich_partonic_plasma"):
        obj.visible_shadow = False
        obj.data.materials.append(make_volume_qgp_mat("QGP_VolumeMat", density_scale=1.55, emission_scale=0.58, shape="sphere"))
    elif mode in ("anisotropic_dome", "crisp_dome"):
        obj.data.materials.append(make_translucent_qgp_mat(f"QGPMat_{mode}", mode="crisp_dome"))
    elif mode == "hydro_contour_core":
        _displace_organic(obj, strength=0.22, noise_scale=1.5, seed=11)
        obj.data.materials.append(_make_hydro_contour_mat("QGP_HydroContourMat"))
    elif mode == "hadronizing_cool_cloud":
        _displace_organic(obj, strength=0.20, noise_scale=1.7, seed=22)
        obj.data.materials.append(_make_hadronizing_cool_mat("QGP_HadronizingCoolMat"))
    else:
        obj.data.materials.append(make_translucent_qgp_mat(f"QGPMat_{mode}", mode="crisp_dome"))
    return obj


def add_qgp_cylinder_v8(center=(0, 0, 0), radius=2.45, length=9.0, ring_col=(0.48, 0.36, 0.28),
                        density_scale=0.81, emission_scale=0.24):
    """v8.1/v11.1 Dual-Layer Cylindrical QGP: Thin Fresnel Skeleton Shell + Rich Interior Volume + End-Rings."""
    # Layer 1: Inner molten volume (caller can dial down density_scale when wake/jet is hero)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=1.0, depth=2.0, location=center)
    vol = bpy.context.active_object
    vol.name = "QGP_CylVolume"
    vol.scale = (radius * 0.94, radius * 0.94, length * 0.48)
    vol.rotation_euler = (0.0, math.pi * 0.5, 0.0)
    vol.visible_shadow = False
    bpy.ops.object.shade_smooth()
    vol.data.materials.append(make_volume_qgp_mat("QGPCylVolMat", density_scale=density_scale, emission_scale=emission_scale, shape="cylinder_x"))

    # Layer 2: Thin architectural Fresnel glass shell (provides crisp container silhouette without plastic glare!)
    bpy.ops.mesh.primitive_cylinder_add(vertices=72, radius=radius, depth=length, end_fill_type="NOTHING", location=center)
    sh = bpy.context.active_object
    sh.name = "QGP_CylShell"
    sh.rotation_euler = (0.0, math.pi * 0.5, 0.0)
    sh.visible_shadow = False
    bpy.ops.object.shade_smooth()
    sh.data.materials.append(make_fresnel_glass_mat("QGPCylShellMat", color=(0.91, 0.69, 0.55), edge_opacity=0.34, core_opacity=0.04))

    # Layer 3: Warm bronze end-cap rings & central dashed cross-section ring (#7A6251)
    cx = center[0]
    half_l = length * 0.5
    for x_ring, name_r, dashed in [(cx - half_l, "RingLeft", False), (cx, "RingCenter", True), (cx + half_l, "RingRight", False)]:
        n_seg = 48
        if dashed:
            for k in range(0, n_seg, 2):
                a0 = 2.0 * math.pi * k / n_seg
                a1 = 2.0 * math.pi * (k + 1.15) / n_seg
                pts = [(x_ring, radius * math.cos(a0 + (a1 - a0) * t / 4.0), radius * math.sin(a0 + (a1 - a0) * t / 4.0)) for t in range(5)]
                add_3d_curve_tube(f"{name_r}_{k}", pts, radius=0.024, color=ring_col)
        else:
            pts = [(x_ring, radius * math.cos(2.0 * math.pi * k / n_seg), radius * math.sin(2.0 * math.pi * k / n_seg)) for k in range(n_seg + 1)]
            add_3d_curve_tube(name_r, pts, radius=0.028, color=ring_col)
    return vol, sh


def add_nucleon_cluster(center, count=16, cluster_r=1.1, nuc_r=0.35, scale_xyz=(1.0, 1.0, 1.0),
                        palette="red_gray", seed=42, z_split=None, custom_color=None):
    """Sculpted 3D nucleon cluster with matte editorial ceramic shading (P25) & optional custom_color / z_split."""
    rng = random.Random(seed)
    if custom_color is not None:
        mats = [make_matte_editorial_mat(f"NucCustom_{seed}", custom_color, roughness=0.50, coat=0.14)]
    else:
        mats = {
            "red_gray": [
                make_matte_editorial_mat(f"NucCoral_{seed}", PALETTE["coral"], roughness=0.50, coat=0.14),
                make_matte_editorial_mat(f"NucGraph_{seed}", PALETTE["graphite"], roughness=0.52, coat=0.12),
            ],
            "pearl_white": [
                make_matte_editorial_mat(f"NucPearl_{seed}", PALETTE["pearl"], roughness=0.50, coat=0.14),
            ],
            "rgb_qcd": [
                make_matte_editorial_mat(f"QcdR_{seed}", PALETTE["coral"], roughness=0.48, coat=0.14),
                make_matte_editorial_mat(f"QcdG_{seed}", PALETTE["teal"], roughness=0.48, coat=0.14),
                make_matte_editorial_mat(f"QcdB_{seed}", PALETTE["royal"], roughness=0.48, coat=0.14),
            ],
        }[palette]

    cx, cy, cz = center
    objs = []
    for i in range(count):
        while True:
            ux, uy, uz = rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1)
            if ux * ux + uy * uy + uz * uz <= 0.95:
                break
        loc = (cx + ux * cluster_r * scale_xyz[0], cy + uy * cluster_r * scale_xyz[1], cz + uz * cluster_r * scale_xyz[2])
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=nuc_r, location=loc)
        sp = bpy.context.active_object
        sp.name = f"Nucleon_{seed}_{i}"
        sp.scale = scale_xyz
        bpy.ops.object.shade_smooth()
        if z_split is not None:
            z_cut, mat_hi, mat_lo = z_split
            sp.data.materials.append(mat_hi if loc[2] >= z_cut else mat_lo)
        else:
            sp.data.materials.append(mats[i % len(mats)])
        objs.append(sp)
    return objs


def add_3d_block_arrow(p0, p1, shaft_w=0.38, thickness=0.22, head_w=0.82, head_l=0.95, color=(0.82, 0.28, 0.08)):
    """Sleek beveled 3D extruded editorial block arrow with AO & satin clearcoat."""
    v0, v1 = Vector(p0), Vector(p1)
    d = v1 - v0
    L = d.length
    if L < 1e-4:
        return None
    u = d.normalized()
    up = Vector((0.0, 0.0, 1.0))
    if abs(u.dot(up)) > 0.95:
        up = Vector((0.0, 1.0, 0.0))
    side = u.cross(up).normalized()
    normal = side.cross(u).normalized()

    hl = min(head_l, L * 0.46)
    sl = L - hl
    hw, sw = head_w * 0.5, shaft_w * 0.5
    ht = thickness * 0.5
    prof = [(0.0, -sw), (sl, -sw), (sl, -hw), (L, 0.0), (sl, hw), (sl, sw), (0.0, sw)]
    verts = []
    for sign in (-1.0, 1.0):
        for pu, ps in prof:
            verts.append(v0 + u * pu + side * ps + normal * (sign * ht))
    faces = [[0, 6, 5, 4, 3, 2, 1], [7, 8, 9, 10, 11, 12, 13]]
    for i in range(7):
        j = (i + 1) % 7
        faces.append([i, j, j + 7, i + 7])

    mesh = bpy.data.meshes.new("BlockArrow3D")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("BlockArrow3D", mesh)
    bpy.context.scene.collection.objects.link(obj)
    bev = obj.modifiers.new("Bevel", "BEVEL")
    bev.width = thickness * 0.16
    bev.segments = 3
    obj.data.materials.append(make_glossy_cartoon_mat(f"ArrowMat_{int(color[0]*255)}_{int(color[2]*255)}", color, roughness=0.24, coat=0.45, sss=0.14))
    return obj


def add_3d_thin_arrow(p0, p1, radius=0.040, head_r=0.13, head_l=0.32, color=(0.78, 0.16, 0.14)):
    """Crisp 3D slender editorial vector arrow."""
    v0, v1 = Vector(p0), Vector(p1)
    d = v1 - v0
    L = d.length
    if L < 1e-4:
        return
    u = d.normalized()
    mat = make_glossy_cartoon_mat(f"ThinArr_{int(color[0]*255)}_{int(color[2]*255)}", color, roughness=0.24, coat=0.40, sss=0.08)
    hl = min(head_l, L * 0.45)
    sl = max(0.01, L - hl)
    rot_q = Vector((0, 0, 1)).rotation_difference(u)

    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=radius, depth=sl, location=v0 + u * (sl * 0.5))
    sh = bpy.context.active_object
    sh.rotation_mode = "QUATERNION"; sh.rotation_quaternion = rot_q
    bpy.ops.object.shade_smooth(); sh.data.materials.append(mat)

    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=head_r, radius2=0.0, depth=hl, location=v0 + u * (sl + hl * 0.5))
    hd = bpy.context.active_object
    hd.rotation_mode = "QUATERNION"; hd.rotation_quaternion = rot_q
    bpy.ops.object.shade_smooth(); hd.data.materials.append(mat)


def add_3d_curve_tube(name, points, radius=0.025, color=(0.24, 0.22, 0.76), arrow_at_frac=None):
    """Delicate 3D hairline field loop or gluon spiral tube (v19.0: trims tip when arrow_at_frac >= 0.90)."""
    pts_use = list(points)
    tip_cone = None
    if arrow_at_frac is not None and len(pts_use) >= 3:
        if arrow_at_frac >= 0.90:
            p_end = Vector(pts_use[-1])
            u = (p_end - Vector(pts_use[-2])).normalized()
            head_len = radius * 9.0
            # Trim final point back to cone base so tube never pokes past arrowhead tip
            pts_use[-1] = tuple(p_end - u * (head_len * 0.55))
            tip_cone = (p_end - u * (head_len * 0.45), u, head_len)
        else:
            idx = max(1, min(len(pts_use) - 2, int(len(pts_use) * arrow_at_frac)))
            u = (Vector(pts_use[idx + 1]) - Vector(pts_use[idx - 1])).normalized()
            tip_cone = (Vector(pts_use[idx]), u, radius * 9.0)

    curve = bpy.data.curves.new(name + "_c", type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 6
    sp = curve.splines.new("POLY")
    sp.points.add(len(pts_use) - 1)
    for i, pt in enumerate(pts_use):
        sp.points[i].co = (pt[0], pt[1], pt[2], 1.0)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.scene.collection.objects.link(obj)
    obj.visible_shadow = False
    mat = make_glossy_cartoon_mat(f"TubeMat_{name}", color, roughness=0.32, coat=0.22, sss=0.05)
    obj.data.materials.append(mat)
    if tip_cone is not None:
        c_loc, u, head_len = tip_cone
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=radius * 3.6, radius2=0.0, depth=head_len, location=c_loc)
        hd = bpy.context.active_object
        hd.visible_shadow = False
        hd.rotation_mode = "QUATERNION"; hd.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(u)
        bpy.ops.object.shade_smooth(); hd.data.materials.append(mat)
    return obj


def add_quarks_and_gluons(center=(0, 0, 0.2), spread=1.45, n_quarks=28, n_gluons=10,
                          r_min=0.065, r_max=0.105, seed=7):
    """v17.0 Rich fine-scale partonic QGP soup: 24-36 small jewel-like quarks (R/G/B/antiR/antiG/antiB)
    + delicate curly gluon springs distributed spherically inside the luminous plasma core."""
    rng = random.Random(seed)
    # Canonical QCD color-anticolor palette (Rule P21)
    cols = [
        (0.92, 0.18, 0.16), (0.04, 0.72, 0.84),
        (0.14, 0.76, 0.34), (0.82, 0.20, 0.88),
        (0.16, 0.42, 0.94), (0.98, 0.82, 0.12),
    ]
    cx, cy, cz = center
    q_pts = []
    for i in range(n_quarks):
        while True:
            ux, uy, uz = rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1)
            r2 = ux * ux + uy * uy + uz * uz
            if 0.04 <= r2 <= 0.92:
                break
        pt = (cx + ux * spread, cy + uy * spread * 0.85, cz + uz * spread * 0.78)
        q_pts.append(Vector(pt))
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=rng.uniform(r_min, r_max), location=pt)
        q = bpy.context.active_object
        q.name = f"Quark_{seed}_{i}"
        q.visible_shadow = False
        bpy.ops.object.shade_smooth()
        q.data.materials.append(make_glossy_cartoon_mat(f"Quark_{seed}_{i}", cols[i % len(cols)], roughness=0.28, coat=0.35, emission=0.38, sss=0.15))

    # Connect nearby quark pairs with fine curly 3D gluon springs
    used_pairs = set()
    g_count = 0
    for i in range(len(q_pts)):
        if g_count >= n_gluons:
            break
        # Find nearest neighbor not yet connected
        best_j, best_d = -1, 1e9
        for j in range(i + 1, len(q_pts)):
            d = (q_pts[j] - q_pts[i]).length
            if 0.38 <= d <= spread * 0.95 and d < best_d and (i, j) not in used_pairs:
                best_j, best_d = j, d
        if best_j < 0:
            continue
        used_pairs.add((i, best_j))
        p0, p1 = q_pts[i], q_pts[best_j]
        dv = p1 - p0
        u = dv.normalized()
        ref = Vector((0, 0, 1)) if abs(u.z) < 0.9 else Vector((1, 0, 0))
        n1 = u.cross(ref).normalized()
        n2 = u.cross(n1).normalized()
        pts = [
            p0 + dv * (k / 42.0)
            + (n1 * math.cos(2 * math.pi * 4.5 * k / 42.0) + n2 * math.sin(2 * math.pi * 4.5 * k / 42.0))
            * (0.055 * math.sin(math.pi * k / 42.0))
            for k in range(43)
        ]
        add_3d_curve_tube(f"Gluon_{seed}_{g_count}", pts, radius=0.013, color=(0.35, 0.14, 0.06))
        g_count += 1


# ── 4. Camera 3D->2D Anchor Projection ──────────────────────────────────────
def project_anchors(scene, cam_obj, anchors_3d: dict, out_json_path: str):
    W, H = scene.render.resolution_x, scene.render.resolution_y
    out = {}
    for k, pt in anchors_3d.items():
        co = world_to_camera_view(scene, cam_obj, Vector(pt))
        out[k] = [round(co.x * W, 2), round((1.0 - co.y) * H, 2)]
    with open(out_json_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    return out


# ── 5. Full HEP 3D Archetype Primitives (v3.0 Editorial Quality) ────────────
def add_lorentz_pancake(center, radius=1.9, thickness=0.44, normal_axis="x", color=PALETTE["coral"], metallic=0.10):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=thickness, location=center)
    obj = bpy.context.active_object
    obj.name = "LorentzPancake"
    if normal_axis == "x":
        obj.rotation_euler = (0.0, math.pi * 0.5, 0.0)
    elif normal_axis == "y":
        obj.rotation_euler = (math.pi * 0.5, 0.0, 0.0)
    bpy.ops.object.shade_smooth()
    bev = obj.modifiers.new("Bevel", "BEVEL")
    bev.width = thickness * 0.24; bev.segments = 4
    mat = make_glossy_cartoon_mat(f"PancakeMat_{int(color[0]*255)}", color, roughness=0.22, coat=0.55, sss=0.18)
    obj.data.materials.append(mat)
    return obj


def add_curved_ribbon_arrow(center=(0, 0, 0), radius=2.2, start_deg=20.0, end_deg=290.0, normal_axis="z",
                            tube_r=0.13, color=PALETTE["royal"], n_pts=48):
    cx, cy, cz = center
    pts = []
    for i in range(n_pts):
        ang = math.radians(start_deg + (end_deg - start_deg) * i / (n_pts - 1))
        c, s = math.cos(ang), math.sin(ang)
        if normal_axis == "z":
            pts.append((cx + radius * c, cy + radius * s, cz))
        elif normal_axis == "y":
            pts.append((cx + radius * c, cy, cz + radius * s))
        else:
            pts.append((cx, cy + radius * c, cz + radius * s))
    obj = add_3d_curve_tube(f"VortexArc_{int(start_deg)}", pts, radius=tube_r, color=color, arrow_at_frac=None)
    p_prev, p_end = Vector(pts[-2]), Vector(pts[-1])
    u = (p_end - p_prev).normalized()
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=tube_r * 2.4, radius2=0.0, depth=tube_r * 5.0, location=p_end + u * (tube_r * 1.4))
    hd = bpy.context.active_object
    hd.rotation_mode = "QUATERNION"; hd.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(u)
    bpy.ops.object.shade_smooth(); hd.data.materials.append(obj.data.materials[0])
    return obj


def add_jet_cone(apex=(0, 0, 0), direction=(1, 0, 0.3), length=3.8, half_angle_deg=17.0,
                 color=PALETTE["royal"], opacity=0.30, n_tracks=6, seed=11):
    """Seamless open-mouth Fresnel 3D jet cone with axial alpha fade-out (zero hard circular end-ring!)
    plus energetic tapered streamline tracks inside."""
    u = Vector(direction).normalized()
    r_far = length * math.tan(math.radians(half_angle_deg))
    mid = Vector(apex) + u * (length * 0.5)
    # Open-ended cone (end_fill_type='NOTHING') eliminates flat end-cap artifact!
    bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=0.04, radius2=r_far, depth=length, end_fill_type="NOTHING", location=mid)
    cone = bpy.context.active_object
    cone.name = "JetCone3D"
    cone.rotation_mode = "QUATERNION"; cone.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(u)
    cone.visible_shadow = False; bpy.ops.object.shade_smooth()

    # Axially faded Fresnel glass shader: luminous near apex, feathering smoothly to 0.0 at open mouth!
    mat = bpy.data.materials.new(f"JetConeFade_{seed}")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    tc = nodes.new("ShaderNodeTexCoord")
    sep = nodes.new("ShaderNodeSeparateXYZ")
    links.new(tc.outputs["Generated"], sep.inputs["Vector"])

    # CRITICAL FIX: Set [0] and [1] BEFORE calling .new() so opacity genuinely reaches 0.0 at open mouth!
    ax_ramp = nodes.new("ShaderNodeValToRGB")
    ax_ramp.color_ramp.interpolation = "EASE"
    ax_ramp.color_ramp.elements[0].position = 0.0
    ax_ramp.color_ramp.elements[0].color = (1.0, 1.0, 1.0, 1.0)
    ax_ramp.color_ramp.elements[1].position = 0.92
    ax_ramp.color_ramp.elements[1].color = (0.0, 0.0, 0.0, 1.0)
    e_mid = ax_ramp.color_ramp.elements.new(0.45)
    e_mid.color = (0.68, 0.68, 0.68, 1.0)
    links.new(sep.outputs["Z"], ax_ramp.inputs["Fac"])

    lw = nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.38
    fr_ramp = nodes.new("ShaderNodeValToRGB")
    fr_ramp.color_ramp.elements[0].position = 0.0
    fr_ramp.color_ramp.elements[0].color = (opacity * 0.45, opacity * 0.45, opacity * 0.45, 1.0)
    fr_ramp.color_ramp.elements[1].position = 0.95
    fr_ramp.color_ramp.elements[1].color = (min(0.65, opacity * 1.45), min(0.65, opacity * 1.45), min(0.65, opacity * 1.45), 1.0)
    links.new(lw.outputs["Facing"], fr_ramp.inputs["Fac"])

    mult = nodes.new("ShaderNodeMath")
    mult.operation = "MULTIPLY"
    links.new(ax_ramp.outputs["Color"], mult.inputs[0])
    links.new(fr_ramp.outputs["Color"], mult.inputs[1])

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.16
    bsdf.inputs["Coat Weight"].default_value = 0.55
    bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
    bsdf.inputs["Emission Strength"].default_value = 0.35
    transp = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    links.new(mult.outputs["Value"], mix.inputs["Fac"])
    links.new(transp.outputs["BSDF"], mix.inputs[1])
    links.new(bsdf.outputs["BSDF"], mix.inputs[2])
    links.new(mix.outputs["Shader"], out.inputs["Surface"])
    cone.data.materials.append(mat)

    rng = random.Random(seed)
    up = Vector((0, 0, 1)) if abs(u.z) < 0.9 else Vector((0, 1, 0))
    n1 = u.cross(up).normalized()
    n2 = u.cross(n1).normalized()
    for i in range(n_tracks):
        frac_r = rng.uniform(0.16, 0.72) * r_far
        ang = 2.0 * math.pi * i / max(1, n_tracks) + rng.uniform(-0.20, 0.20)
        p_end = Vector(apex) + u * (length * rng.uniform(0.82, 1.08)) + (n1 * math.cos(ang) + n2 * math.sin(ang)) * frac_r
        add_3d_thin_arrow(apex, p_end, radius=0.028, head_r=0.092, head_l=0.24, color=color)
    return cone


def add_hadron_particle(center=(0, 0, 0), kind="meson", scale=0.34, seed=1):
    cx, cy, cz = center
    q_cols = [PALETTE["coral"], PALETTE["teal"], PALETTE["royal"], PALETTE["gold"]]
    if kind == "meson":
        offsets = [(-0.42, 0, 0), (0.42, 0, 0)]
    elif kind == "tetraquark":
        offsets = [(0.38, 0.38, 0.38), (-0.38, -0.38, 0.38), (-0.38, 0.38, -0.38), (0.38, -0.38, -0.38)]
    else:  # baryon
        offsets = [(0.0, 0.0, 0.46), (-0.42, 0.0, -0.26), (0.42, 0.0, -0.26)]
    for i, (dx, dy, dz) in enumerate(offsets):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=18, ring_count=12, radius=scale * (0.36 if kind == "tetraquark" else 0.42),
                                             location=(cx + dx * scale, cy + dy * scale, cz + dz * scale))
        sp = bpy.context.active_object; bpy.ops.object.shade_smooth()
        sp.data.materials.append(make_glossy_cartoon_mat(f"HadQ_{seed}_{i}", q_cols[i % len(q_cols)], roughness=0.18, coat=0.6))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=scale * (1.20 if kind == "tetraquark" else 1.08), location=center)
    sh = bpy.context.active_object; sh.visible_shadow = False; bpy.ops.object.shade_smooth()
    sh.data.materials.append(make_fresnel_glass_mat(f"HadShell_{seed}", color=PALETTE["pearl"], edge_opacity=0.36, core_opacity=0.06))
    return sh


def add_spinning_top_particle(center=(0, 0, 0), axis_dir=(0.2, 0.0, 1.0), scale=0.65,
                              body_col=PALETTE["plum"], cap_col=PALETTE["teal"]):
    u = Vector(axis_dir).normalized()
    q = Vector((0, 0, 1)).rotation_difference(u)
    c = Vector(center)
    bpy.ops.mesh.primitive_cone_add(vertices=28, radius1=0.0, radius2=scale * 0.58, depth=scale * 0.85, location=c - u * (scale * 0.22))
    lo = bpy.context.active_object; lo.rotation_mode = "QUATERNION"; lo.rotation_quaternion = q
    bpy.ops.object.shade_smooth(); lo.data.materials.append(make_glossy_cartoon_mat("SpinTopBody", body_col, roughness=0.20, coat=0.55))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, radius=scale * 0.52, location=c + u * (scale * 0.24))
    hi = bpy.context.active_object; hi.scale = (1.0, 1.0, 0.55); hi.rotation_mode = "QUATERNION"; hi.rotation_quaternion = q
    bpy.ops.object.shade_smooth(); hi.data.materials.append(make_glossy_cartoon_mat("SpinTopCap", cap_col, roughness=0.20, coat=0.55))
    return lo, hi


def add_swirl_qgp_disc(center=(0, 0, 0), radii=(2.4, 1.5, 0.28), color_core=PALETTE["royal"], color_rim=(0.06, 0.14, 0.48)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1.0, location=center)
    obj = bpy.context.active_object; obj.name = "QGP_VortexDisc"; obj.scale = radii; bpy.ops.object.shade_smooth()
    mat = bpy.data.materials.new("VortexSwirlMat"); mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links; nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial"); tc = nodes.new("ShaderNodeTexCoord")
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 4.2; noise.inputs["Detail"].default_value = 6.0; noise.inputs["Distortion"].default_value = 3.2
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25; ramp.color_ramp.elements[0].color = (*color_rim, 1.0)
    e1 = ramp.color_ramp.elements.new(0.55); e1.color = (*color_core, 1.0)
    ramp.color_ramp.elements[1].position = 0.85; ramp.color_ramp.elements[1].color = (0.88, 0.95, 1.0, 1.0)
    bsdf = nodes.new("ShaderNodeBsdfPrincipled"); bsdf.inputs["Roughness"].default_value = 0.22; bsdf.inputs["Emission Strength"].default_value = 0.45
    links.new(tc.outputs["Object"], noise.inputs["Vector"]); links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"]); links.new(ramp.outputs["Color"], bsdf.inputs["Emission Color"])
    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"]); obj.data.materials.append(mat)
    return obj


def add_hex_detector_array(center=(0, 0, 0), hex_r=0.45, thick=0.26, normal_axis="x", color=(0.56, 0.60, 0.66)):
    cx, cy, cz = center
    mat = make_glossy_cartoon_mat("HexDetMat", color, roughness=0.30, coat=0.25, sss=0.0)
    dx, dy = hex_r * 1.78, hex_r * 1.54
    objs = []
    for row in (-2, -1, 0, 1, 2):
        for col in (-2, -1, 0, 1, 2):
            if (row == 0 and col == 0) or abs(row) + abs(col) > 3:
                continue
            u_off, v_off = (col + (0.5 if row % 2 else 0.0)) * dx, row * dy
            loc = (cx, cy + u_off, cz + v_off) if normal_axis == "x" else (cx + u_off, cy, cz + v_off)
            bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=hex_r * 0.94, depth=thick, location=loc)
            h = bpy.context.active_object
            h.rotation_euler = (0.0, math.pi * 0.5, 0.0) if normal_axis == "x" else (math.pi * 0.5, 0.0, 0.0)
            bev = h.modifiers.new("Bevel", "BEVEL"); bev.width = 0.035; bev.segments = 2
            h.data.materials.append(mat); objs.append(h)
    return objs


def add_spectator_crescent(center=(0, 0, 0), radius=1.9, offset_cut=1.05, cut_dir=(1, 0, 0),
                           color=PALETTE["slate"], scale_xyz=(1.0, 0.45, 1.0), opacity=0.68):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=radius, location=center)
    main = bpy.context.active_object; main.name = "SpectatorCrescent"; main.scale = scale_xyz; bpy.ops.object.shade_smooth()
    cd = Vector(cut_dir).normalized()
    cut_loc = Vector(center) + Vector((cd.x * offset_cut * scale_xyz[0], cd.y * offset_cut * scale_xyz[1], cd.z * offset_cut * scale_xyz[2]))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=24, radius=radius * 0.98, location=cut_loc)
    cutter = bpy.context.active_object; cutter.scale = scale_xyz
    bool_mod = main.modifiers.new("CrescentCut", "BOOLEAN"); bool_mod.operation = "DIFFERENCE"; bool_mod.object = cutter
    bpy.context.view_layer.objects.active = main; bpy.ops.object.modifier_apply(modifier="CrescentCut")
    bpy.data.objects.remove(cutter, do_unlink=True)
    main.visible_shadow = False
    main.data.materials.append(make_fresnel_glass_mat("SpectatorCrescentGlass", color=color, edge_opacity=min(0.88, opacity + 0.18), core_opacity=max(0.22, opacity - 0.30)))
    return main


def add_lorentz_nucleon_pancake(center=(0, 0, 0), radii=(0.68, 1.20, 3.55), count=180, nuc_r=0.34,
                                nuc_scale=(0.56, 1.0, 1.0), color_a=PALETTE["coral"],
                                color_b=PALETTE["slate"], z_split=None, add_glass_shell=True, seed=42):
    """Museum-grade 3D Lorentz-contracted nucleus: dense 180-nucleon Woods-Saxon packing + AO/SSS + frosted glass envelope."""
    rng = random.Random(seed)
    mat_a = make_glossy_cartoon_mat(f"PancakeNucA_{seed}", color_a, roughness=0.22, coat=0.55, sss=0.25, ao_dist=0.85)
    mat_b = make_glossy_cartoon_mat(f"PancakeNucB_{seed}", color_b, roughness=0.24, coat=0.48, sss=0.18, ao_dist=0.85)
    cx, cy, cz = center
    rx, ry, rz = radii

    # Stratified Z-ring sampling ensures smooth, gap-free silhouette right up to top & bottom poles!
    pts = []
    min_d = nuc_r * 0.80
    for _ in range(count * 40):
        if len(pts) >= count:
            break
        uz = rng.uniform(-0.96, 0.96)
        r_ring = math.sqrt(max(0.0, 1.0 - uz * uz))
        ang = rng.uniform(0.0, 2.0 * math.pi)
        rad = math.sqrt(rng.uniform(0.0, 1.0)) * r_ring
        ux, uy = rad * math.cos(ang), rad * math.sin(ang)
        p = Vector((cx + ux * rx, cy + uy * ry, cz + uz * rz))
        if all((p - q).length >= min_d for q in pts):
            pts.append(p)

    objs = []
    for i, p in enumerate(pts):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14, radius=nuc_r, location=p)
        sp = bpy.context.active_object; sp.scale = nuc_scale; bpy.ops.object.shade_smooth()
        if z_split is not None:
            sp.data.materials.append(mat_a if (z_split[0] <= p.z <= z_split[1]) else mat_b)
        else:
            sp.data.materials.append(mat_a if (i % 2 == 0) else mat_b)
        objs.append(sp)

    if add_glass_shell:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0, location=center)
        sh = bpy.context.active_object
        sh.name = f"NucleusEnvelope_{seed}"
        sh.scale = (rx + nuc_r * nuc_scale[0] * 0.95, ry + nuc_r * 0.95, rz + nuc_r * 0.95)
        sh.visible_shadow = False
        bpy.ops.object.shade_smooth()
        sh.data.materials.append(make_fresnel_glass_mat(f"NucEnvGlass_{seed}", color=(0.45, 0.56, 0.72), edge_opacity=0.38, core_opacity=0.04))
        objs.append(sh)
    return objs


def add_3d_double_arrow(p0, p1, radius=0.056, head_r=0.20, head_l=0.46, color=PALETTE["plum"]):
    v0, v1 = Vector(p0), Vector(p1)
    mid = (v0 + v1) * 0.5
    add_3d_thin_arrow(mid, v1, radius=radius, head_r=head_r, head_l=head_l, color=color)
    add_3d_thin_arrow(mid, v0, radius=radius, head_r=head_r, head_l=head_l, color=color)


def add_dashed_3d_line(p0, p1, radius=0.028, n_dashes=10, color=PALETTE["graphite"]):
    v0, v1 = Vector(p0), Vector(p1)
    for k in range(n_dashes):
        t0 = k / n_dashes
        t1 = min(1.0, t0 + 0.54 / n_dashes)
        add_3d_curve_tube(f"Dash_{k}_{int(v0.z*10)}", [v0.lerp(v1, t0), v0.lerp(v1, t1)], radius=radius, color=color)


def add_deformed_nucleus(center=(0, 0, 0), R0=2.0, beta2=0.28, beta3=0.0, count=95, nuc_r=0.30,
                         color_a=PALETTE["coral"], color_b=PALETTE["slate"], add_glass_shell=True, seed=401):
    """Spherical-harmonic 3D deformed nucleus R(theta) = R0*(1 + beta2*Y20 + beta3*Y30) for prolate/oblate/pear nuclei."""
    rng = random.Random(seed)
    mat_a = make_glossy_cartoon_mat(f"DefNucA_{seed}", color_a, roughness=0.22, coat=0.55, sss=0.24, ao_dist=0.80)
    mat_b = make_glossy_cartoon_mat(f"DefNucB_{seed}", color_b, roughness=0.24, coat=0.48, sss=0.18, ao_dist=0.80)
    cx, cy, cz = center

    def _r_surf(cos_th):
        y20 = 0.25 * math.sqrt(5.0 / math.pi) * (3.0 * cos_th * cos_th - 1.0)
        y30 = 0.25 * math.sqrt(7.0 / math.pi) * (5.0 * cos_th ** 3 - 3.0 * cos_th)
        return R0 * (1.0 + beta2 * y20 + beta3 * y30)

    pts = []
    min_d = nuc_r * 0.85
    for _ in range(count * 35):
        if len(pts) >= count:
            break
        cos_th = rng.uniform(-1.0, 1.0)
        sin_th = math.sqrt(max(0.0, 1.0 - cos_th * cos_th))
        phi = rng.uniform(0.0, 2.0 * math.pi)
        r = _r_surf(cos_th) * (rng.uniform(0.0, 1.0) ** (1.0 / 3.0))
        p = Vector((cx + r * sin_th * math.cos(phi), cy + r * sin_th * math.sin(phi), cz + r * cos_th))
        if all((p - q).length >= min_d for q in pts):
            pts.append(p)

    objs = []
    for i, p in enumerate(pts):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=18, ring_count=12, radius=nuc_r, location=p)
        sp = bpy.context.active_object; bpy.ops.object.shade_smooth()
        sp.data.materials.append(mat_a if (i % 2 == 0) else mat_b)
        objs.append(sp)
    return objs


def add_color_flux_tube(p0, p1, radius=0.22, color=PALETTE["indigo"], opacity=0.38):
    """Translucent luminous 3D Glasma / QCD color flux tube connecting two receding nuclei."""
    v0, v1 = Vector(p0), Vector(p1)
    d = v1 - v0
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=d.length, end_fill_type="NOTHING", location=(v0 + v1) * 0.5)
    obj = bpy.context.active_object
    obj.name = "ColorFluxTube"
    obj.rotation_mode = "QUATERNION"; obj.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    obj.visible_shadow = False; bpy.ops.object.shade_smooth()
    obj.data.materials.append(make_fresnel_glass_mat("FluxTubeGlass", color=color, edge_opacity=min(0.75, opacity + 0.25), core_opacity=opacity * 0.5))
    return obj


def add_starburst_vertex(center=(0, 0, 0), radius=0.17, n_spikes=0, spike_len=0.0, color=(0.71, 0.29, 0.21)):
    """v8.0 Hot-Kernel Interaction Vertex (#B44A36 base + #E98652 warm emission 0.72 — energetic, not LED lightbulb!)."""
    c = Vector(center)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=20, radius=radius, location=c)
    core = bpy.context.active_object; core.name = "HardVertexCore"
    bpy.ops.object.shade_smooth()
    mat = make_glossy_cartoon_mat("VertexHotKernel", (0.71, 0.29, 0.21), roughness=0.28, coat=0.55, emission=0.0, sss=0.15)
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Emission Color"].default_value = (0.92, 0.53, 0.32, 1.0)
        bsdf.inputs["Emission Strength"].default_value = 0.72
    core.data.materials.append(mat)
    return core


def add_jet_shower_hadron_tips(apex, direction, length, half_angle_deg, color=PALETTE["royal"], n_hadrons=7, seed=81):
    """Sleek, smoothly radius-tapered curved 3D particle tracks of varying lengths (NO lollipop balls!)."""
    rng = random.Random(seed)
    u = Vector(direction).normalized()
    up = Vector((0, 0, 1)) if abs(u.z) < 0.9 else Vector((0, 1, 0))
    n1 = u.cross(up).normalized()
    n2 = u.cross(n1).normalized()
    r_far = length * math.tan(math.radians(half_angle_deg))
    mat_tr = make_glossy_cartoon_mat(f"JetTrackMat_{seed}", color, roughness=0.22, coat=0.45, emission=0.08, sss=0.05)

    for i in range(n_hadrons):
        ang = 2.0 * math.pi * i / max(1, n_hadrons) + rng.uniform(-0.22, 0.22)
        frac_r = rng.uniform(0.18, 0.80) * r_far
        # Vary track lengths organically to encode particle momentum distribution
        L_i = length * rng.uniform(0.58, 1.06)
        radial = n1 * math.cos(ang) + n2 * math.sin(ang)
        p0 = Vector(apex)
        p_mid = p0 + u * (L_i * 0.48) + radial * (frac_r * 0.26)
        p_end = p0 + u * L_i + radial * frac_r

        curve = bpy.data.curves.new(f"JetTrack_{seed}_{i}_c", type="CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = 0.036
        curve.bevel_resolution = 6
        sp = curve.splines.new("POLY")
        n_seg = 18
        sp.points.add(n_seg)
        for k in range(n_seg + 1):
            t = k / float(n_seg)
            pt = p0 * (1 - t) ** 2 + p_mid * (2 * (1 - t) * t) + p_end * (t ** 2)
            sp.points[k].co = (pt.x, pt.y, pt.z, 1.0)
            # Smoothly taper radius from thick energetic stem (1.0) -> sleek fine tip (0.38)!
            sp.points[k].radius = 1.0 - 0.62 * t
        obj = bpy.data.objects.new(f"JetTrack_{seed}_{i}", curve)
        bpy.context.scene.collection.objects.link(obj)
        obj.visible_shadow = False
        obj.data.materials.append(mat_tr)

        # Crisp miniature sleek arrowhead at track tip (replaces lollipop spheres!)
        tan_end = (p_end - p_mid).normalized()
        bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.068, radius2=0.0, depth=0.19, location=p_end + tan_end * 0.08)
        hd = bpy.context.active_object; hd.visible_shadow = False
        hd.rotation_mode = "QUATERNION"; hd.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(tan_end)
        bpy.ops.object.shade_smooth(); hd.data.materials.append(mat_tr)


# =============================================================================
# v10.0 Multi-Family 3D Primitives (All 6 HEP Component Families)
# Calibrated against 18+ real published APS/Nature HEP cartoon schematics
# =============================================================================

COMPONENT_CATALOG = {
    "F1_Nuclei": [
        "add_nucleon_cluster (spherical/ellipsoidal A+A)",
        "add_lorentz_pancake (solid disc)",
        "add_lorentz_nucleon_pancake (Lorentz-contracted nucleon slab)",
        "add_deformed_nucleus (quadrupole beta2 / octupole beta3)",
        "add_spectator_crescent (off-central spectator)",
    ],
    "F2_QGP_Spacetime": [
        "add_qgp_fireball(mode='thermal_volume' | 'anisotropic_dome' | 'hydro_contour_core' | 'vortical_swirl' | 'hadronizing_cool_cloud')",
        "add_qgp_cylinder_v8 (longitudinal cylindrical medium)",
        "add_glasma_flux_bundle (CGC/Glasma longitudinal color flux tubes)",
        "add_spacetime_evolution_cone (3D Bjorken proper-time funnel)",
    ],
    "F3_Jets_Wakes": [
        "add_jet_cone (zero-ring axially faded cone)",
        "add_jet_shower_hadron_tips (tapered curved tracks, zero lollipop balls)",
        "add_mach_cone_wake (3D supersonic Mach-cone + blue diffusion wake ripples)",
        "add_starburst_vertex (warm hot-kernel hard scattering vertex)",
    ],
    "F4_Fields_Spin": [
        "add_3d_block_arrow / add_3d_thin_arrow / add_3d_double_arrow",
        "add_curved_ribbon_arrow (orbital L / spin / vorticity arc)",
        "add_vorticity_rings (layered glowing toroidal vorticity rings)",
        "add_photon_wave_3d (3D sinusoidal photon / EW boson wave arrow)",
        "add_spinning_top_particle (polarized hyperon / spin vector)",
    ],
    "F5_Detectors_Beams": [
        "add_hex_detector_array (forward calorimeter / ZDC)",
        "add_barrel_detector_cutaway (3D cylindrical ALICE/STAR TPC + calorimeter cutaway)",
        "add_beampipe_with_ip (metallic beam pipe + interaction point ring)",
    ],
    "F6_Hadrons_Partons": [
        "add_quarks_and_gluons (deconfined parton soup)",
        "add_hadron_particle (meson / baryon)",
        "add_color_flux_tube (single QCD flux tube)",
    ],
}


def add_glasma_flux_bundle(p_left=(-2.2, 0.0, 0.0), p_right=(2.2, 0.0, 0.0),
                           n_tubes=11, bundle_r=1.55, tube_r=0.13, seed=11):
    """F2/F6: Multi-strand longitudinal Glasma color flux tubes stretching between receding Lorentz pancakes."""
    rng = random.Random(seed)
    a, b = Vector(p_left), Vector(p_right)
    axis = (b - a)
    L = axis.length
    u = axis.normalized()
    up = Vector((0, 0, 1)) if abs(u.z) < 0.9 else Vector((0, 1, 0))
    n1 = u.cross(up).normalized()
    n2 = u.cross(n1).normalized()
    cols = [
        (0.24, 0.36, 0.88),
        (0.46, 0.24, 0.82),
        (0.14, 0.56, 0.78),
        (0.84, 0.30, 0.24),
    ]
    mats = [make_fresnel_glass_mat(f"GlasmaTubeMat_{i}", c, edge_opacity=0.68, core_opacity=0.22) for i, c in enumerate(cols)]
    objs = []
    for k in range(n_tubes):
        # Golden-angle disk packing for clean non-overlapping visual rhythm
        r_frac = math.sqrt((k + 0.5) / max(1, n_tubes)) * bundle_r * 0.92
        th = k * 2.39996 + rng.uniform(-0.18, 0.18)
        off = n1 * (r_frac * math.cos(th)) + n2 * (r_frac * math.sin(th))
        pts = []
        for s in range(9):
            t = s / 8.0
            pinch = 0.72 + 0.28 * (2.0 * t - 1.0) ** 2  # subtle waist pinch at midrapidity
            wob = 0.08 * math.sin(math.pi * t * 2.0 + k)
            pts.append(a + u * (L * t) + off * pinch + n1 * wob)
        curve = bpy.data.curves.new(f"GlasmaTube_{seed}_{k}_c", type="CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = tube_r * rng.uniform(0.82, 1.18)
        curve.bevel_resolution = 8
        sp = curve.splines.new("POLY")
        sp.points.add(len(pts) - 1)
        for idx, pt in enumerate(pts):
            sp.points[idx].co = (pt.x, pt.y, pt.z, 1.0)
        obj = bpy.data.objects.new(f"GlasmaTube_{seed}_{k}", curve)
        bpy.context.scene.collection.objects.link(obj)
        obj.visible_shadow = False
        obj.data.materials.append(mats[k % len(mats)])
        objs.append(obj)
    return objs


def add_spacetime_evolution_cone(center=(0.0, 0.0, 0.0), height=5.4, base_r=0.45, top_r=2.65):
    """F2: 3D Bjorken proper-time evolution funnel (Initial -> Glasma -> QGP -> Hadron Gas)."""
    cx, cy, cz = center
    stage_specs = [
        (0.00, 0.22, (0.36, 0.26, 0.78), 0.55),  # Pre-equilibrium / Glasma (indigo)
        (0.22, 0.58, (0.94, 0.34, 0.10), 0.62),  # QGP Thermal Fluid (amber-vermilion)
        (0.58, 0.84, (0.86, 0.54, 0.16), 0.44),  # Hadronization / Mixed Phase (warm gold)
        (0.84, 1.00, (0.38, 0.58, 0.80), 0.34),  # Hadron Gas / Freeze-out (cool slate-blue)
    ]
    objs = []
    for idx, (t0, t1, col, opac) in enumerate(stage_specs):
        z0 = cz + height * t0
        z1 = cz + height * t1
        r0 = base_r + (top_r - base_r) * (t0 ** 0.88)
        r1 = base_r + (top_r - base_r) * (t1 ** 0.88)
        bpy.ops.mesh.primitive_cone_add(
            vertices=64, radius1=r0, radius2=r1, depth=(z1 - z0),
            end_fill_type="NOTHING", location=(cx, cy, 0.5 * (z0 + z1))
        )
        sec = bpy.context.active_object
        sec.name = f"SpacetimeStage_{idx}"
        sec.visible_shadow = False
        bpy.ops.object.shade_smooth()
        mat = make_fresnel_glass_mat(f"SpacetimeStageMat_{idx}", col, edge_opacity=min(0.82, opac + 0.24), core_opacity=opac * 0.42)
        sec.data.materials.append(mat)
        objs.append(sec)
        # Crisp proper-time tau=const boundary ring
        if idx > 0:
            bpy.ops.mesh.primitive_torus_add(
                major_radius=r0, minor_radius=0.042, major_segments=64, minor_segments=14,
                location=(cx, cy, z0)
            )
            ring = bpy.context.active_object
            ring.name = f"SpacetimeTauRing_{idx}"
            ring.visible_shadow = False
            bpy.ops.object.shade_smooth()
            ring.data.materials.append(make_glossy_cartoon_mat(f"TauRingMat_{idx}", col, roughness=0.22, coat=0.50, emission=0.14))
            objs.append(ring)
    return objs


def _make_wake_volume_mat(name="WakeDepletionVolMat", color=(0.06, 0.34, 0.92), density_scale=2.2, emission_scale=0.55):
    """v11.1 Continuous volumetric blue diffusion-wake depletion lobe (zero stacked rings, high contrast)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    out = nodes.new("ShaderNodeOutputMaterial")
    tex = nodes.new("ShaderNodeTexCoord")
    vlen = nodes.new("ShaderNodeVectorMath")
    vlen.operation = "LENGTH"
    links.new(tex.outputs["Object"], vlen.inputs[0])

    # Smooth continuous radial falloff with articulated dense core -> crisp outer aura (v12.0 9/10 polish)
    d_ramp = nodes.new("ShaderNodeValToRGB")
    d_ramp.color_ramp.interpolation = "EASE"
    d_ramp.color_ramp.elements[0].position = 0.0
    d_ramp.color_ramp.elements[0].color = (1.0, 1.0, 1.0, 1.0)
    d_ramp.color_ramp.elements[1].position = 0.88
    d_ramp.color_ramp.elements[1].color = (0.0, 0.0, 0.0, 1.0)
    c1 = d_ramp.color_ramp.elements.new(0.40)
    c1.color = (0.88, 0.88, 0.88, 1.0)
    c2 = d_ramp.color_ramp.elements.new(0.66)
    c2.color = (0.34, 0.34, 0.34, 1.0)
    links.new(vlen.outputs["Value"], d_ramp.inputs["Fac"])

    mult = nodes.new("ShaderNodeMath")
    mult.operation = "MULTIPLY"
    mult.inputs[1].default_value = density_scale
    links.new(d_ramp.outputs["Color"], mult.inputs[0])

    vol = nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*color, 1.0)
    vol.inputs["Emission Color"].default_value = (min(1.0, color[0] * 1.15), min(1.0, color[1] * 1.20), min(1.0, color[2] * 1.08), 1.0)
    vol.inputs["Emission Strength"].default_value = emission_scale
    vol.inputs["Anisotropy"].default_value = 0.15
    links.new(mult.outputs["Value"], vol.inputs["Density"])
    links.new(vol.outputs["Volume"], out.inputs["Volume"])
    return mat


def add_mach_cone_wake(apex=(0.0, 0.0, 0.0), direction=(1.0, 0.0, 0.0), length=3.2,
                       half_angle_deg=26.0, n_ripples=4, color=(0.06, 0.36, 0.92),
                       shock_color=(0.94, 0.72, 0.14)):
    """v11.1 F3: Continuous volumetric blue diffusion-wake depletion lobe + warm Mach shock bow (zero stacked rings)."""
    u = Vector(direction).normalized()
    p0 = Vector(apex)
    q_rot = Vector((0, 0, 1)).rotation_difference(u)
    objs = []

    # 1. Continuous elongated blue depletion cloud (Principled Volume teardrop behind the leading jet)
    r_lat = max(0.55, length * math.tan(math.radians(half_angle_deg)) * 0.64)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=1.0, location=p0 + u * (length * 0.44))
    depl = bpy.context.active_object
    depl.name = "DiffusionWakeDepletion"
    depl.scale = (r_lat, r_lat, length * 0.46)
    depl.rotation_mode = "QUATERNION"
    depl.rotation_quaternion = q_rot
    depl.visible_shadow = False
    bpy.ops.object.shade_smooth()
    depl.data.materials.append(_make_wake_volume_mat("WakeDeplMat", color=color, density_scale=2.35, emission_scale=0.52))
    objs.append(depl)

    # 2. Smooth warm Mach-cone enhancement bow wrapping the supersonic front (axially faded, zero hard rim)
    bow = add_jet_cone(
        apex=tuple(p0 + u * (length * 0.22)), direction=tuple(u), length=length * 0.88,
        half_angle_deg=half_angle_deg * 0.96, color=shock_color, opacity=0.38, n_tracks=0
    )
    objs.append(bow)
    return objs


def add_photon_wave_3d(p0=(0.0, 0.0, 0.0), p1=(3.0, 0.0, 0.0), turns=4.5, amp=0.18,
                       radius=0.044, head_r=0.14, head_l=0.34, color=PALETTE["gold"], name="PhotonWave3D"):
    """F4/F6: Clean reusable 3D sinusoidal photon / EW boson wave arrow."""
    a, b = Vector(p0), Vector(p1)
    d = b - a
    L = d.length
    u = d.normalized()
    up = Vector((0, 0, 1)) if abs(u.z) < 0.9 else Vector((0, 1, 0))
    n1 = u.cross(up).normalized()
    pts = []
    n_seg = max(48, int(turns * 16))
    for k in range(n_seg + 1):
        t = k / float(n_seg)
        env = math.sin(min(1.0, t * 7.0) * math.pi * 0.5) * (1.0 if t < 0.86 else max(0.0, (0.94 - t) / 0.08))
        w = amp * env * math.sin(2.0 * math.pi * turns * t)
        pts.append(a + u * (L * (t * 0.92)) + n1 * w)
    curve = bpy.data.curves.new(f"{name}_c", type="CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 8
    sp = curve.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for idx, pt in enumerate(pts):
        sp.points[idx].co = (pt.x, pt.y, pt.z, 1.0)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.scene.collection.objects.link(obj)
    mat = make_glossy_cartoon_mat(f"{name}_Mat", color, roughness=0.20, coat=0.55, emission=0.12)
    obj.data.materials.append(mat)
    # Arrowhead
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=head_r, radius2=0.0, depth=head_l, location=b - u * (head_l * 0.5))
    hd = bpy.context.active_object
    hd.name = f"{name}_Head"
    hd.rotation_mode = "QUATERNION"
    hd.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(u)
    bpy.ops.object.shade_smooth()
    hd.data.materials.append(mat)
    return obj, hd


def add_vorticity_rings(center=(0.0, 0.0, 0.0), axis="y", radii=(1.05, 1.55, 2.05),
                        z_offsets=(-0.7, 0.0, 0.7), color=(0.84, 0.22, 0.16)):
    """F4: Layered toroidal vorticity circulation rings (PRR 2026 global-polarization style)."""
    cx, cy, cz = center
    objs = []
    ax_vec = Vector((1, 0, 0)) if axis == "x" else (Vector((0, 1, 0)) if axis == "y" else Vector((0, 0, 1)))
    for i, (r, off) in enumerate(zip(radii, z_offsets)):
        c_pos = Vector((cx, cy, cz)) + ax_vec * off
        arc = add_curved_ribbon_arrow(
            center=tuple(c_pos), radius=r, start_deg=25.0 + i * 35.0, end_deg=325.0 + i * 35.0,
            normal_axis=axis, tube_r=0.062, color=color
        )
        objs.append(arc)
    return objs


def add_barrel_detector_cutaway(center=(0.0, 0.0, 0.0), inner_r=2.3, outer_r=3.05, length=5.4,
                                cutaway_deg=115.0, axis="z",
                                col_inner=(0.76, 0.56, 0.24), col_outer=(0.38, 0.48, 0.62)):
    """F5: 3D cylindrical ALICE/STAR TPC + calorimeter barrel cutaway around the interaction point."""
    cx, cy, cz = center
    objs = []
    ax_rot = Vector((0, 0, 1)).rotation_difference(
        Vector((1, 0, 0)) if axis == "x" else (Vector((0, 1, 0)) if axis == "y" else Vector((0, 0, 1)))
    )
    layers = [
        ("TPC_InnerBarrel", inner_r, inner_r + 0.26, length * 0.92, col_inner, 0.36),
        ("Calorimeter_OuterBarrel", outer_r - 0.34, outer_r, length, col_outer, 0.42),
    ]
    n_arc = 44
    start_a = math.radians(cutaway_deg * 0.5)
    end_a = math.radians(360.0 - cutaway_deg * 0.5)
    for lname, r_in, r_out, L_sec, col, opac in layers:
        mesh = bpy.data.meshes.new(f"{lname}_m")
        verts, faces = [], []
        # Build partial hollow cylinder mesh cleanly
        for i in range(n_arc + 1):
            a = start_a + (end_a - start_a) * (i / float(n_arc))
            ca, sa = math.cos(a), math.sin(a)
            # 4 vertices per angular slice: (r_in,-L/2), (r_out,-L/2), (r_out,+L/2), (r_in,+L/2)
            verts.extend([
                (r_in * ca, r_in * sa, -0.5 * L_sec),
                (r_out * ca, r_out * sa, -0.5 * L_sec),
                (r_out * ca, r_out * sa, 0.5 * L_sec),
                (r_in * ca, r_in * sa, 0.5 * L_sec),
            ])
        for i in range(n_arc):
            b0 = i * 4
            b1 = (i + 1) * 4
            faces.append((b0 + 0, b1 + 0, b1 + 1, b0 + 1))  # -z endcap
            faces.append((b0 + 1, b1 + 1, b1 + 2, b0 + 2))  # outer wall
            faces.append((b0 + 2, b1 + 2, b1 + 3, b0 + 3))  # +z endcap
            faces.append((b0 + 3, b1 + 3, b1 + 0, b0 + 0))  # inner wall
        # Cutaway end faces
        faces.append((0, 1, 2, 3))
        last = n_arc * 4
        faces.append((last + 3, last + 2, last + 1, last + 0))
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        obj = bpy.data.objects.new(lname, mesh)
        bpy.context.scene.collection.objects.link(obj)
        obj.location = (cx, cy, cz)
        obj.rotation_mode = "QUATERNION"
        obj.rotation_quaternion = ax_rot
        obj.visible_shadow = False
        mat = make_fresnel_glass_mat(f"{lname}_Mat", col, edge_opacity=min(0.84, opac + 0.34), core_opacity=opac * 0.55)
        obj.data.materials.append(mat)
        objs.append(obj)
    return objs


def add_beampipe_with_ip(center=(0.0, 0.0, 0.0), length=8.2, radius=0.15, axis="z"):
    """F5: Sleek metallic collider beam pipe with glowing interaction-point ring."""
    ax_rot = Vector((0, 0, 1)).rotation_difference(
        Vector((1, 0, 0)) if axis == "x" else (Vector((0, 1, 0)) if axis == "y" else Vector((0, 0, 1)))
    )
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=length, location=center)
    pipe = bpy.context.active_object
    pipe.name = "ColliderBeamPipe"
    pipe.rotation_mode = "QUATERNION"
    pipe.rotation_quaternion = ax_rot
    bpy.ops.object.shade_smooth()
    pipe.data.materials.append(make_glossy_cartoon_mat("BeamPipeMat", (0.62, 0.66, 0.72), roughness=0.22, coat=0.65, sss=0.0))
    bpy.ops.mesh.primitive_torus_add(major_radius=radius * 1.45, minor_radius=radius * 0.28, location=center)
    ip = bpy.context.active_object
    ip.name = "IPRing"
    ip.rotation_mode = "QUATERNION"
    ip.rotation_quaternion = ax_rot
    bpy.ops.object.shade_smooth()
    ip.data.materials.append(make_glossy_cartoon_mat("IPRingMat", (0.94, 0.42, 0.14), roughness=0.18, coat=0.55, emission=0.25))
    return pipe, ip


def add_deformed_prolate_shell(center=(0.0, 0.0, 0.0), R0=1.6, beta2=0.28, axis_dir=(0.0, 0.0, 1.0),
                               color=(0.48, 0.54, 0.62)):
    """v11.0 F1: Smooth glossy prolate-deformed nucleus shell with latitude/longitude ribs (STAR Nature 2024 style)."""
    u = Vector(axis_dir).normalized()
    q_rot = Vector((0, 0, 1)).rotation_difference(u)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0, location=center)
    obj = bpy.context.active_object
    obj.name = "ProlateNucleusShell"
    # Deform along local Z: R(theta) = R0 * (1 + beta2 * Y_20)
    for v in obj.data.vertices:
        r_len = max(1e-6, v.co.length)
        cos_t = v.co.z / r_len
        p2 = 0.5 * (3.0 * cos_t * cos_t - 1.0)
        scale_r = R0 * (1.0 + 0.63 * beta2 * p2)
        v.co = v.co * (scale_r / r_len)
    obj.data.update()
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = q_rot
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(make_glossy_cartoon_mat("ProlateShellMat", color, roughness=0.24, coat=0.58, sss=0.18))
    return obj


def add_em_field_quad_arrows(center=(0.0, 0.0, 0.0), spread=2.2, length=1.65,
                             col_e=(0.94, 0.54, 0.14), col_b=(0.18, 0.28, 0.88)):
    """v11.0 F4: Off-central heavy-ion 3D E-field radial quadrupole arrows + B-field dipole arrow (PRC 2025 E.B style)."""
    cx, cy, cz = center
    objs = []
    # Four diagonal E-field arrows in (x, y) transverse plane (outward from positive overlap)
    for sx, sy in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
        p0 = (cx + sx * 0.65, cy + sy * 0.65, cz)
        p1 = (cx + sx * (0.65 + length * 0.85), cy + sy * (0.65 + length * 0.85), cz)
        objs.append(add_3d_block_arrow(p0, p1, shaft_w=0.34, thickness=0.20, head_w=0.74, head_l=0.68, color=col_e))
    # Strong B-field arrow along -y (perpendicular to reaction plane xz)
    objs.append(add_3d_block_arrow(
        (cx, cy + spread * 0.95, cz), (cx, cy - spread * 1.15, cz),
        shaft_w=0.42, thickness=0.24, head_w=0.92, head_l=0.88, color=col_b
    ))
    return objs


def make_matte_editorial_mat(name, color, roughness=0.62, coat=0.06, spec=0.20):
    """v20.2 Nature editorial matte-ceramic material (roughness 0.62, spec 0.20 — zero plastic pebble glare)."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = spec
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
    return mat


def add_upc_photon_cloud_shell(center=(0.0, 0.0, 0.0), radius=2.1, thickness=0.48,
                               axis="x", color=(0.94, 0.72, 0.14)):
    """v12.0 Niche F4/F1: Lorentz-contracted Weizsacker-Williams equivalent photon pancake disc around a relativistic ion."""
    ax_rot = Vector((0, 0, 1)).rotation_difference(
        Vector((1, 0, 0)) if axis == "x" else (Vector((0, 1, 0)) if axis == "y" else Vector((0, 0, 1)))
    )
    bpy.ops.mesh.primitive_cylinder_add(vertices=56, radius=radius, depth=thickness, location=center)
    disc = bpy.context.active_object
    disc.name = "UPC_PhotonCloud"
    disc.rotation_mode = "QUATERNION"
    disc.rotation_quaternion = ax_rot
    disc.visible_shadow = False
    bpy.ops.object.shade_smooth()
    disc.data.materials.append(make_fresnel_glass_mat("UPCPhotonCloudMat", color, edge_opacity=0.52, core_opacity=0.14))
    return disc


def add_dipole_magnet_block(center=(0.0, 0.0, 0.0), size=(1.5, 0.75, 0.75), yaw_deg=0.0,
                            color=(0.16, 0.56, 0.34), name="DipoleMagnet"):
    """v12.0 Niche F5: Clean beveled 3D collider dipole magnet / ZDC / Roman-Pot detector housing (EIC beamline)."""
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=center)
    box = bpy.context.active_object
    box.name = name
    box.scale = size
    box.rotation_euler = (0.0, 0.0, math.radians(yaw_deg))
    bev = box.modifiers.new("Bevel", "BEVEL")
    bev.width = 0.06
    bev.segments = 3
    box.data.materials.append(make_matte_editorial_mat(f"{name}_Mat", color, roughness=0.42, coat=0.18))
    return box


# ── 15. v15.0 Big-Data Blind-Mined 3D Primitives (Lattice Box & Radial E_perp Fan) ──
def add_simulation_box_3d(center=(0.0, 0.0, 0.0), size=(3.2, 2.0, 2.0), edge_r=0.032,
                          edge_color=(0.14, 0.56, 0.30), shell_color=(0.76, 0.90, 0.84),
                          n_slices=3, name="SimBox3D"):
    """v15.0: Frosted 3D lattice simulation prism + 12 beveled edges + internal fluid slices (IP-Glasma / Lattice QCD)."""
    cx, cy, cz = center
    sx, sy, sz = size
    hx, hy, hz = sx * 0.5, sy * 0.5, sz * 0.5
    # Frosted outer prism
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=center)
    shell = bpy.context.active_object
    shell.name = f"{name}_Shell"
    shell.scale = size
    shell.visible_shadow = False
    shell.data.materials.append(make_fresnel_glass_mat(f"{name}_Glass", shell_color, edge_opacity=0.34, core_opacity=0.08))
    # 12 crisp wireframe edges
    corners = [(cx + dx, cy + dy, cz + dz) for dx in (-hx, hx) for dy in (-hy, hy) for dz in (-hz, hz)]
    edge_pairs = [(0,1),(2,3),(4,5),(6,7), (0,2),(1,3),(4,6),(5,7), (0,4),(1,5),(2,6),(3,7)]
    emat = make_matte_editorial_mat(f"{name}_EdgeMat", edge_color, roughness=0.35, coat=0.15)
    for idx, (a, b) in enumerate(edge_pairs):
        va, vb = Vector(corners[a]), Vector(corners[b])
        dv = vb - va
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=edge_r, depth=dv.length, location=(va + vb) * 0.5)
        cyl = bpy.context.active_object
        cyl.name = f"{name}_Edge_{idx}"
        cyl.rotation_mode = "QUATERNION"
        cyl.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(dv.normalized())
        cyl.data.materials.append(emat)
    # Optional internal translucent slices
    slice_cols = [(0.92, 0.52, 0.24), (0.36, 0.62, 0.88), (0.58, 0.36, 0.78)]
    for k in range(n_slices):
        zf = cz - hz * 0.55 + (hz * 1.10) * (k / max(1, n_slices - 1)) if n_slices > 1 else cz
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(cx, cy, zf))
        pl = bpy.context.active_object
        pl.name = f"{name}_Slice_{k}"
        pl.scale = (sx * 0.94, sy * 0.94, 1.0)
        pl.visible_shadow = False
        pl.data.materials.append(make_fresnel_glass_mat(f"{name}_SliceMat_{k}", slice_cols[k % len(slice_cols)], edge_opacity=0.24, core_opacity=0.16))
    return shell


def add_radial_field_fan_3d(center=(0.0, 0.0, 0.0), normal_axis="z", r_start=1.15, r_end=2.75,
                            n_rays=12, color=PALETTE["royal"], shaft_r=0.042):
    """v15.0: 3D radial transverse electric-field (E_perp) arrow fan in the plane perpendicular to beam axis (UPC)."""
    cx, cy, cz = center
    objs = []
    for k in range(n_rays):
        ang = 2.0 * math.pi * k / float(n_rays)
        ca, sa = math.cos(ang), math.sin(ang)
        if normal_axis == "z":
            d = Vector((ca, sa, 0.0))
        elif normal_axis == "x":
            d = Vector((0.0, ca, sa))
        else:
            d = Vector((ca, 0.0, sa))
        p0 = Vector((cx, cy, cz)) + d * r_start
        p1 = Vector((cx, cy, cz)) + d * r_end
        objs.append(add_3d_thin_arrow(tuple(p0), tuple(p1), radius=shaft_r, head_r=shaft_r * 3.1, head_l=shaft_r * 7.2, color=color))
    return objs


def compute_gaussian_pressure_grad(pos, R_xyz=(1.4, 2.2, 1.8), P0=1.0):
    """v16.1 (Rule P24): Exact analytical outward pressure-gradient vector -grad P for
    P(x,y,z) = P0 * exp(-x^2/(2Rx^2) - y^2/(2Ry^2) - z^2/(2Rz^2)), guaranteeing stronger
    in-plane hydro expansion along the shorter semi-axis (R_x < R_y => |-dP/dx| > |-dP/dy|)."""
    x, y, z = pos
    Rx, Ry, Rz = R_xyz
    P = P0 * math.exp(-0.5 * ((x / Rx) ** 2 + (y / Ry) ** 2 + (z / Rz) ** 2))
    return (P * x / (Rx * Rx), P * y / (Ry * Ry), P * z / (Rz * Rz))


# ── 16. v17.0 Divergence-Free Biot-Savart Field Lines & Lorentz-Contracted Fragment Disc ──
def add_biot_savart_field_lines_3d(r1, v1, r2, v2, seed_points, step=0.14, n_steps=46,
                                   radius=0.015, color=(0.30, 0.24, 0.78), arrow_frac=0.52):
    """v17.0 (Rule P23, div B = 0): RK4-integrated continuous, divergence-free 3D Biot-Savart magnetic
    field streamlines from two moving relativistic nuclei (r1, v1) and (r2, v2). Delicate editorial
    hairline radius (0.014-0.018) so field lines frame the QGP without ever dominating it."""
    rv1, vv1, rv2, vv2 = Vector(r1), Vector(v1), Vector(r2), Vector(v2)

    def _B(p):
        b = Vector((0.0, 0.0, 0.0))
        for rn, vn in ((rv1, vv1), (rv2, vv2)):
            dr = p - rn
            d2 = dr.length_squared + 0.55
            b += vn.cross(dr) / (d2 ** 1.5)
        return b

    def _rk4(p0, sgn):
        pts = [p0.copy()]
        p = p0.copy()
        for _ in range(n_steps):
            b1 = _B(p)
            if b1.length < 1e-6:
                break
            k1 = b1.normalized() * (step * sgn)
            k2 = _B(p + k1 * 0.5).normalized() * (step * sgn)
            k3 = _B(p + k2 * 0.5).normalized() * (step * sgn)
            k4 = _B(p + k3).normalized() * (step * sgn)
            p = p + (k1 + 2.0 * k2 + 2.0 * k3 + k4) / 6.0
            if p.length > 9.0:
                break
            pts.append(p.copy())
        return pts

    objs = []
    for idx, sp in enumerate(seed_points):
        p0 = Vector(sp)
        back = _rk4(p0, -1.0)[::-1]
        fwd = _rk4(p0, +1.0)[1:]
        full = back + fwd
        if len(full) >= 6:
            objs.append(add_3d_curve_tube(f"BFieldLine_{idx}", full, radius=radius, color=color, arrow_at_frac=arrow_frac))
    return objs


def add_lorentz_fragment_disc(center, normal_axis="y", radius=0.82, flatten=0.34, nuc_r=0.22,
                              n_rings=2, palette="red_gray", seed=42):
    """v20.2: Compact, tightly packed, cohesive Lorentz-contracted relativistic nuclear pancake
    (overlapping matte nucleons compressed along beam axis — zero sparse/scattered marbles!)."""
    rng = random.Random(seed)
    mats = {
        "red_gray": [
            make_matte_editorial_mat(f"LorCoral_{seed}", EDITORIAL_PALETTE["participants"], roughness=0.62, coat=0.06, spec=0.20),
            make_matte_editorial_mat(f"LorSlate_{seed}", EDITORIAL_PALETTE["spectators"], roughness=0.64, coat=0.05, spec=0.18),
        ],
        "red_blue": [
            make_matte_editorial_mat(f"LorRed_{seed}", EDITORIAL_PALETTE["participants"], roughness=0.62, coat=0.06, spec=0.20),
            make_matte_editorial_mat(f"LorBlue_{seed}", PALETTE["royal"], roughness=0.62, coat=0.06, spec=0.20),
        ],
    }[palette]
    cx, cy, cz = center
    if normal_axis == "x":
        u_ax, v_ax, n_ax = Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((1, 0, 0))
        sc = (flatten, 1.0, 1.0)
    elif normal_axis == "z":
        u_ax, v_ax, n_ax = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))
        sc = (1.0, 1.0, flatten)
    else:  # normal_axis == "y"
        u_ax, v_ax, n_ax = Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, 1, 0))
        sc = (1.0, flatten, 1.0)

    # Dense hexagonal-like packing with ~28% overlap so the pancake reads as one cohesive nucleus
    step = nuc_r * 1.42
    pts_2d = [(0.0, 0.0)]
    for ring in range(1, n_rings + 1):
        rr = min(radius, ring * step)
        n_ang = max(6, ring * 6)
        for k in range(n_ang):
            ang = 2.0 * math.pi * (k + 0.35 * (ring % 2)) / n_ang + rng.uniform(-0.05, 0.05)
            pts_2d.append((rr * math.cos(ang), rr * math.sin(ang)))

    objs = []
    c_vec = Vector((cx, cy, cz))
    for i, (u, v) in enumerate(pts_2d):
        w = rng.uniform(-0.14, 0.14) * nuc_r
        loc = c_vec + u_ax * u + v_ax * v + n_ax * w
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14, radius=nuc_r, location=tuple(loc))
        sp = bpy.context.active_object
        sp.name = f"LorNuc_{seed}_{i}"
        sp.scale = sc
        bpy.ops.object.shade_smooth()
        sp.data.materials.append(mats[i % len(mats)])
        objs.append(sp)
    return objs


# ── 17. v20.0 Composite 3-Valence-Quark Nucleons & Identified Hadrons ───────
def add_composite_nucleon_3d(center=(0.0, 0.0, 0.0), radius=0.54, beam_axis="z",
                             lorentz_flatten=0.72, bag_color=PALETTE["coral"],
                             quark_colors=None, seed=42):
    """v20.0 (Rule 45): Museum-grade composite 3-valence-quark nucleon (NO bare billiard sphere!):
    Translucent Fresnel-rimmed nucleon bag (Lorentz-contracted along beam_axis) enclosing
    3 distinct valence quarks connected by delicate 3D curly gluon flux springs."""
    if quark_colors is None:
        quark_colors = [(0.92, 0.22, 0.18), (0.14, 0.72, 0.36), (0.18, 0.42, 0.90)]
    cx, cy, cz = center
    rng = random.Random(seed)
    if beam_axis == "x":
        u_ax, v_ax, n_ax = Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((1, 0, 0))
        sc = (lorentz_flatten, 1.0, 1.0)
    elif beam_axis == "y":
        u_ax, v_ax, n_ax = Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, 1, 0))
        sc = (1.0, lorentz_flatten, 1.0)
    else:
        u_ax, v_ax, n_ax = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))
        sc = (1.0, 1.0, lorentz_flatten)

    c_vec = Vector((cx, cy, cz))
    q_pts = []
    q_r = radius * 0.22
    ring_r = radius * 0.43
    ang0 = rng.uniform(0.0, 2.0 * math.pi)
    for i in range(3):
        ang = ang0 + 2.0 * math.pi * i / 3.0
        pos = c_vec + u_ax * (ring_r * math.cos(ang)) + v_ax * (ring_r * math.sin(ang)) + n_ax * (rng.uniform(-0.08, 0.08) * radius * lorentz_flatten)
        q_pts.append(pos)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14, radius=q_r, location=tuple(pos))
        q = bpy.context.active_object
        q.name = f"ValenceQuark_{seed}_{i}"
        q.visible_shadow = False
        bpy.ops.object.shade_smooth()
        q.data.materials.append(make_glossy_cartoon_mat(f"ValQMat_{seed}_{i}", quark_colors[i % len(quark_colors)], roughness=0.32, coat=0.25, emission=0.18, sss=0.18))

    # 3 delicate curly gluon flux springs connecting the 3 valence quarks
    for k in range(3):
        p0, p1 = q_pts[k], q_pts[(k + 1) % 3]
        dv = p1 - p0
        u = dv.normalized()
        n1 = u.cross(n_ax)
        if n1.length < 1e-4:
            n1 = u.cross(u_ax)
        n1.normalize()
        n2 = u.cross(n1).normalized()
        pts = [
            p0 + dv * (m / 30.0)
            + (n1 * math.cos(2 * math.pi * 3.5 * m / 30.0) + n2 * math.sin(2 * math.pi * 3.5 * m / 30.0))
            * (radius * 0.075 * math.sin(math.pi * m / 30.0))
            for m in range(31)
        ]
        add_3d_curve_tube(f"NucGluon_{seed}_{k}", pts, radius=radius * 0.024, color=(0.35, 0.22, 0.14))

    # Translucent Fresnel outer nucleon bag
    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=24, radius=radius, location=center)
    bag = bpy.context.active_object
    bag.name = f"NucleonBag_{seed}"
    bag.scale = sc
    bag.visible_shadow = False
    bpy.ops.object.shade_smooth()
    bag.data.materials.append(make_fresnel_glass_mat(f"NucBagMat_{seed}", color=bag_color, edge_opacity=0.58, core_opacity=0.14))
    return bag


def add_identified_hadron_3d(center=(0.0, 0.0, 0.0), species="pi", scale=0.14, seed=1):
    """v20.0: Composite identified hadron (pi: 2-quark coral bag; K: 2-quark teal-gold bag; p: 3-quark royal bag)."""
    cx, cy, cz = center
    if species == "p":
        bag_col = (0.18, 0.40, 0.88)
        q_cols = [(0.92, 0.22, 0.18), (0.14, 0.72, 0.36), (0.18, 0.42, 0.90)]
        offsets = [(0.0, 0.0, 0.40), (-0.36, 0.0, -0.22), (0.36, 0.0, -0.22)]
        bag_r = scale * 1.18
    elif species == "K":
        bag_col = (0.06, 0.64, 0.50)
        q_cols = [(0.06, 0.70, 0.56), (0.96, 0.74, 0.14)]  # light + strange quark
        offsets = [(-0.34, 0.0, 0.0), (0.34, 0.0, 0.0)]
        bag_r = scale * 1.04
    else:  # pi
        bag_col = (0.90, 0.24, 0.16)
        q_cols = [(0.92, 0.22, 0.18), (0.08, 0.74, 0.84)]
        offsets = [(-0.32, 0.0, 0.0), (0.32, 0.0, 0.0)]
        bag_r = scale * 0.92

    for i, (dx, dy, dz) in enumerate(offsets):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=10, radius=bag_r * 0.32,
                                             location=(cx + dx * bag_r, cy + dy * bag_r, cz + dz * bag_r))
        q = bpy.context.active_object
        q.name = f"IdHadQ_{species}_{seed}_{i}"
        q.visible_shadow = False
        bpy.ops.object.shade_smooth()
        q.data.materials.append(make_glossy_cartoon_mat(f"IdHadQMat_{species}_{seed}_{i}", q_cols[i % len(q_cols)], roughness=0.35, coat=0.20, emission=0.22))

    bpy.ops.mesh.primitive_uv_sphere_add(segments=22, ring_count=16, radius=bag_r, location=center)
    sh = bpy.context.active_object
    sh.name = f"IdHadBag_{species}_{seed}"
    sh.visible_shadow = False
    bpy.ops.object.shade_smooth()
    sh.data.materials.append(make_fresnel_glass_mat(f"IdHadBagMat_{species}_{seed}", color=bag_col, edge_opacity=0.62, core_opacity=0.18))
    return sh
