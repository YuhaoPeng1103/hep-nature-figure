---
name: hep-nature-figure
version: "6.0.2"
description: >-
  Zero-AI programmatic scientific figure engine for high-energy nuclear physics (HEP):
  3D Blender Cycles schematics (collision geometry, QGP fireballs, EM fields, detectors)
  and pure editable 2.5D vector SVG diagrams (Feynman/dipole graphs, QCD phase diagrams,
  evolution strips, kinematics), gated by Two-Layer Physics Certification: 25 static
  universal invariants (P1-P25) + per-figure LLM-synthesized executable dynamic contracts
  (D1-Dk) with author Pre-Render Spec sign-off and fail-closed COMPLETE/PARTIAL/ABSTAIN
  certification. Use for 科研配图、论文示意图、高能核物理配图、Nature 级配图、碰撞示意图、
  QGP 示意图、手绘草图转配图、3D 示意图.
---

# HEP Nature Figure — V6.0.2 Execution Protocol

## 1. Dual-Route Zero-AI Architecture

Choose the rendering backend strictly by physical archetype — **never** use AI image generation and **never** force one backend onto every figure:

| Route | Library | Use For |
|---|---|---|
| **Style B (3D Editorial Render + Native SVG Overlay)** | `assets/blender-cartoon-lib/cartoon3d.py` + `svg_overlay.py` (Blender 4.5 Cycles) | 3D heavy-ion collisions, QGP fireballs, Biot–Savart magnetic fields, vorticity/polarization, jet quenching, barrel/beamline detectors, 3D holographic strings |
| **Style A (Pure Editable 2.5D Vector SVG)** | `assets/blender-cartoon-lib/vector25d.py` + CairoSVG | Feynman & dipole diagrams, QCD phase diagrams, Bjorken lightcones, multi-stage evolution strips, 2-circle nuclear overlap, displaced decay vertices, neural-network/pipeline diagrams |

### Key Style B (`cartoon3d.py`) Primitives
- **Multi-morphology QGP**: `add_qgp_fireball(..., mode=...)` — select `"rich_partonic_plasma"` (luminous gold→orange→crimson volume + `add_quarks_and_gluons(n_quarks=28..36, n_gluons=10..14)`), `"anisotropic_dome"`, `"hydro_contour_core"`, `"vortical_swirl"`, or `"hadronizing_cool_cloud"`. Never make all QGP look identical.
- **Divergence-free $\vec{B}$ streamlines**: `add_biot_savart_field_lines_3d(..., radius=0.014..0.018)` (RK4 continuous curves; never disconnected segments violating $\nabla\cdot\mathbf{B}=0$).
- **Lorentz-contracted nuclei**: `add_lorentz_fragment_disc(..., flatten=0.28..0.32)` or `add_lorentz_nucleon_pancake(..., count=180)` with matte ceramic default (`roughness=0.46..0.58`, `coat=0.14..0.20`).
- **Analytical $-\nabla P$**: `compute_gaussian_pressure_grad(pos, R_xyz)` so expansion arrows are mathematically coupled to the fireball ellipsoid.
- **Native SVG typography (`svg_overlay.py`)**: Camera-project 3D anchors (`project_anchors`), composite RGBA render on `#FFFFFF`, use `DejaVu Sans, Cambria Math` (zero Arial tofu), `clamp_canvas=True`, and native `\vec`/`\hat` accents.

### Key Style A (`vector25d.py`) Primitives
- **Propagators & arrows**: `feynman_gluon_spring_path` (closed coils `retrograde=0.96`), `wavy_gluon_path` (photons), `mid_arrow_line_svg` (fermions), `bezier_arrow_svg` (analytical tangent arrowheads), `dotted_arrow_svg`, `block_arrow_25d_svg`.
- **HEP structures**: `two_circle_lens_svg` (analytical 2-disk nuclear overlap), `quark_cluster_svg` (locked to `QCD_COLOR_SEMANTICS`: `R/#ef4444 ↔ antiR/#06b6d4`, `G/#22c55e ↔ antiG/#d946ef`, `B/#2563eb ↔ antiB/#eab308`), `qcd_phase_diagram_svg`, `timeline_bar_svg`, `curly_brace_svg`, `ring_nodes_svg`, `corner_triad_25d_svg`.
- **CairoSVG-safe typography**: `halo_text_svg` (two-pass white halo; never CSS `paint-order="stroke"`), `math_label_svg`, `overbar_svg`, `vec_arrow_over_svg`. Never nest `<tspan dy=...>` inside `text-anchor="middle"` or `"end"`.

---

## 2. Two-Layer Mandatory Physics Certification (`physics_gate.py` + `dynamic_gate.py`)

Every figure script MUST pass **both** layers BEFORE finalizing output, and save a JSON gate report:

### Layer 1 — Static Universal Kernel (`physics_gate.py`, `P1`–`P25`, immutable)
- **Geometry & EM**: `P1` right-handed triad + beam=$z$, `P2` Biot–Savart $\vec{B}$, `P3` orbital $\vec{L}$, `P4` jet quenching $L_1<L_2$, `P5` $b\perp\text{beam}$, `P6` UPC $b>2R_A$ & $\boldsymbol{\epsilon}_\perp\parallel\mathbf{b}$, `P18` Lorentz force + Lenz $\vec{B}_{\text{in}}$.
- **Hydro, Structure & Spin**: `P7` vorticity & $\Lambda$ pol., `P8`/`P17` deformed hydro & analytical $-\nabla P$, `P9` $^{16}\text{O}$ $\alpha$-cluster, `P10` spin-1 $\rho_{00}$ parity, `P19` spin mechanism–equation family lock (spin-$1/2$ linear $\cos\theta^*$ vs spin-$1$ $\cos^2\theta^*$), `P25` orthonormal helicity basis.
- **Kinematics, QCD & Topology**: `P11` HBT $\Delta q\sim\hbar/R$, `P12` displaced vertex $\text{DCA}=L\sin\theta$ & opposite-charge curvature, `P13` 2D $p_T$ balance, `P14` DIS/TMD 3D planes, `P15` non-negative Bjorken proper time ($\tau\ge 0$; use $t<0$ pre-collision), `P16` QCD color singlets, `P20` mass-weighted Jacobi CM, `P21` opposite $q\bar{q}$ dipole fermion flow, `P22` semantic completeness, `P23` directed closed contours, `P24` multi-view coordinate consistency.

### Layer 2 — Per-Figure Dynamic Contracts (`dynamic_gate.py`, `D1`–`Dk`)
For any figure-specific or long-tail physics/geometry not covered by `P1`–`P25`:
1. **Synthesize `D1`–`Dk` BEFORE rendering** using `DynamicContract` primitives (`check_coplanar`, `check_perpendicular`, `check_parallel`, `check_point_side_separation`, `check_sector_partition`, `check_arc_matches_label`, `check_clearance`, `check_arrow_target_alignment`, `check_bbox_canvas_and_overlap`, or `check_custom` with explicit measured value + threshold).
2. **Present `D1`–`Dk` in the Pre-Render Spec (`出图规格单`)** alongside visual elements so the author signs off on any domain conventions before Blender renders.
3. **Execute & fail-closed certify** via `contract.certify(static_report=rep, out_json=...)` — never waive a Layer-1 static invariant; export editable `.blend` alongside `.svg` and `.png` for all Style B 3D scenes.

Verify both gate suites anytime with:
```bash
python assets/blender-cartoon-lib/physics_gate.py --selftest
python assets/blender-cartoon-lib/dynamic_gate.py --selftest
```

---

## 3. Integrity, Completeness & Fail-Closed Certification

Read `references/sketch-to-journal-constraints.md` (Rules `P20`–`P42`) before generating any figure:

1. **Derive certification state via `physics_gate.certify_scene(...)` (fail-closed)**:
   - `COMPLETE`: all required physics gates passed and all essential semantics verified.
   - `PARTIAL`: geometry recovered, but unverified numbers or illegible labels remain — MUST mark illegible glyphs `[?]` and add `Illustrative reconstruction — numerical data unverified` on quantitative panels.
   - `ABSTAIN`: competing physical mechanisms cannot be distinguished from the input.
   - `PHYSICS_ERROR`: known physics violation — block delivery until fixed.
2. **Never invent** quantitative data points/multipliers (`P20`), wrong spin mechanisms (`P31`/`P32`), or substitute Latin letters for Greek symbols (`P38`).
3. **Never silently omit** visible reference planes, spin vectors, interior angles, directional arrows, or boundary endpoint markers (`P37`/`P41`).
4. **Always visually inspect** the rendered PNG (`≤1800px` preview) for zero text overlap, zero edge clipping, zero glyph tofu, tight content-aware margins, and crisp primary vs auxiliary stroke hierarchy (`P29`) before delivery.
