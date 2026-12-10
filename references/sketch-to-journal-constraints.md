# Sketch-to-Journal-Figure Constraint Protocol (`technical_vector_25d`)

> Calibrated from real `(hand sketch → published journal figure)` pairs (e.g., Jia / Bozek–Broniowski longitudinal decorrelation twist figure).
> Use this protocol whenever the user provides a hand-drawn / pencil schematic and wants a **crisp, publication-grade clean technical vector figure** (PRL / PRC / Nature clean vector style) rather than an over-rendered 3D plastic sphere.

## 1. Style Profile & Mode Selection

- Profile file: `assets/spec-profiles/journal-clean-vector-25d.json`
- Set `style.mode: technical_vector_25d` in the IR / spec (exempt from `check_3d_generic.py` specular-sphere checks; validated by `check_direct_svg.py`, `check_render.py`, `check_delivery.py`, `nature_gate.py`, and visual side-by-side comparison).
- Core visual grammar:
  - **Pure `#ffffff` canvas**, zero boxy rectangular glass frames.
  - **Translucent pale-grey elliptical cross-sections** (`#e9edf0`, opacity `0.30–0.42`, crisp `0.24 mm` solid/dashed arcs).
  - **Semantic opposing species colors** (`species_A` warm orange `#f49725`/`#f6ae4b` vs `species_B` forest green `#126b3c`/`#3d8e68`), with translucent tapered trapezoidal ribbons (`opacity 0.56`) and dark-outlined polygonal markers (`stroke 0.22 mm`).
  - **Physics vectors & axes**: deep indigo `#1f2a7a` dashed major axes (`0.30 mm`) + solid arrows (`0.38 mm`).
  - **Local fluctuation / highlight accents**: crisp bright red `#d62828` thin lines (`0.28 mm`) inside lower-opacity (`0.36`) rounded bars.
  - **Typography**: clean sans-serif titles (`Arial`) + proper italic serif math (`Cambria Math` / `DejaVu Serif`, tilted along cap tangents when the sketch tilts them; never use fonts missing `≲` or `ℰ`).

## 2. Mandatory Sketch-to-Physics Decoding Gate (Before Drawing)

Before generating any vector code from a monochrome author sketch, decode **every visual cue** in the sketch into an explicit IR table and confirm with the author:

| Monochrome Sketch Cue | Required IR Decoding Question | Constrained Vector Mapping |
|---|---|---|
| Light vs dark shaded polygons / bars | Are these two opposing physical species (e.g. backward- vs forward-going participants)? | Assign `species_A` (warm orange) vs `species_B` (forest green). |
| Wide polygon at one end + thin line & dot at opposite end | Does the object physically taper along the longitudinal axis? | Draw translucent tapered trapezoid (`r_wide → r_dot`) + large/medium/dot markers on slices. |
| Solid vs dashed ellipse arcs | Which slice is front-facing vs interior vs back-facing? | Translucent pale-grey disc + exact solid/dashed half-arcs (re-stroked above ribbons). |
| Tick marks + diverging arrows to inset | Is this a zoom/cut-out interval (e.g. `|Δη| ≲ 2`)? | Add cut icons (✂) + diverging arrows + exact math interval label. |
| Overlapping short bars in inset | Do they represent short-range fluctuations / correlations? | Lower-opacity rounded bars + crisp red highlight lines + small species markers. |
| Tilted formulas / panel letters `(a)(b)(c)` | Preserve exact relative placement and tangent tilt. | Native editable SVG `<text>` with `rotate(...)` and verified glyph coverage. |

## 3. Universal Refined Journal Aesthetic Rules (Calibrated from Both Twist & QGP+EM Published Targets)

Never drift into chunky cartoon clip-art or muddy grey boxes. Apply these 5 rules across BOTH `technical_vector_25d` and `render3d` pure-code SVGs:

1. **Hairline precision over chunky hoses**: Field lines (`0.22–0.28 mm`), grids (`0.18–0.22 mm`), and auxiliary lines must be razor-delicate hairlines with small sharp arrowheads — never thick cartoon tubes.
2. **Midplane translucency beats muddy drop-shadows**: When a reaction-plane grid slices a 3D QGP fireball or nucleon clusters, render `lower hemisphere → translucent white grid plane (#ffffff, opacity ~0.52) → upper hemisphere` so depth is immediate and airy without heavy grey blobs.
3. **Feathered plasma clouds (zero hard circle border)**: QGP fireballs fade smoothly to `opacity=0` via multi-stop radial gradients + Gaussian blur, with a bright golden starburst core and fine internal quark/gluon detail.
4. **Perspective-aligned & path-curved serif typography**: Use classic serif (`Times New Roman` / `Cambria Math`) aligned to grid edges or curved along field arcs (`<textPath>`), eliminating redundant leader arrows (keep at most 1 clean straight leader where needed).
5. **Minimalist pure B&W line art for 2D geometric insets**: Auxiliary coordinate/impact-parameter insets (`-b/2, b/2`) stay crisp black-and-white line art without distracting color fills.
6. **Typography scale floor (`9–12 pt` on `183 mm` canvas)**: Never shrink key physical labels (`Spectators`, `Participants`, `Quark-Gluon Plasma`, `Reaction Plane`, math vectors) below `9 pt`; render vector arrows and subscripts with proper `<tspan>` sub/superscripts + vector bars, never raw ASCII like `p⃗(K+)`.
7. **Semantic color-harmonized 3D arrows**: Thermal/pressure expansion arrows inherit the fireball's warm palette (3D extruded burnt-orange block arrows + crimson radial arrows); orbital angular momentum `L̂` uses a clean borderless vertical gradient-faded blue arrow; minimalist velocity arrows stay solid black.
8. **QCD color-charge semantics & dense particle packing**: Neutral spectators = pearl-white/silver spheres; active QCD participants / QGP quarks = vivid **RGB color-charge spheres** (red, green, blue, yellow) packed densely without sparse white gaps.
9. **Crisp dome vs feathered plasma cloud**: Use a **feathered Gaussian plasma cloud** (zero hard border) when QGP has no surface arrows (e.g., Shen 2025 EM-field / STAR 2023 `T3-07`), and a **crisp translucent 3D dome** (sharp rim above midplane, veiled lower half below) when radial expansion arrows anchor directly onto the QGP surface (e.g., Connors 2017 `T3-39`).
10. **Borderless soft regions & pure-white negative space**: Medium boxes, phase zones, and open diagram backgrounds must stay borderless (`stroke="none"`) on pure `#ffffff` white so semantic curves, trajectories, and bands achieve maximum contrast.
11. **Bold thermal-to-cool phase contrast**: Spacetime/evolution diagrams use rich crimson→amber-gold for hot QGP, deep royal-blue (with white text) for Hadron Gas, and purple for Freeze-Out; never use pale washed-out pastels.
12. **Zero raw underscores (`_`) in labels & semantic label coloring**: Always render `T_c`, `T_fo`, `M_ee`, `dN/dM_ee` with proper `<tspan>` subscripts; color curve/band labels to match their semantic curve/arrow color.
13. **Borderless modern block/transition arrows & curl-sign check**: Stage-transition arrows and flow-direction block arrows look cleaner borderless (`stroke="none"`) with crisp semantic fills/gradients; always double-check circulation/curl arrow directions (CW vs CCW) against the sketch and physical sign ($\nabla \times \vec{v}$).
14. **Zero-AI Blender 3D Cartoon Backend (`assets/blender-cartoon-lib/cartoon3d.py`)**: For 3D organic HEP cartoon schematics (QGP fireballs, nucleon clusters, reaction-plane midplanes, 3D EM field loops, Lorentz pancakes), use `cartoon3d.py` under Blender 4.5+ Cycles (`film_transparent=True`, `Standard` view transform, `exposure=-0.10`), with shadeless emissive white translucent midplanes (`visible_shadow=False`) and self-luminous QGP ramps (`crisp_dome` or `feathered` + golden core) so renders never turn muddy grey or dark ochre on pure white backgrounds. Overlay crisp native SVG `<text>` annotations via `svg_overlay.py` using camera-projected 3D→2D anchors (`project_anchors`), supporting `\vec`/`\hat` native SVG accents and automatic overlap avoidance.
15. **Rough / Sloppy Hand-Sketch Canonicalization Protocol**: When an author supplies a very rough, wobbly, or incomplete hand-sketch (crooked axes, uneven ovals, scribbled labels, missing nucleons or field loops):
    - **Canonicalize geometry — NEVER imitate hand-drawn wobble**: Straighten reaction planes into exact 3D orthographic parallelograms, snap coordinate triads to a strict right-handed 3D basis (`z` = beam axis by default), equalize symmetric nuclei/arrows, and enforce clean 3D clearances so objects never clip unintentionally.
    - **Semantic completion from minimal cues**: Map a scribbled circle + `QGP` to a full `add_qgp_fireball` (`crisp_dome` when surface arrows attach, `feathered` + quarks/gluons otherwise); map rough ovals + `Au`/`Pb`/`b` to dense 3D `add_lorentz_nucleon_pancake` (with participant/spectator color-coding inside/outside overlap dashed lines) or `add_lorentz_pancake` / translucent `add_spectator_crescent`; map 1–2 rough arcs + `B` to symmetric 3D `add_3d_curve_tube` field loops; map rough `b` arrows to crisp `add_3d_double_arrow` + optional B&W `-b/2, b/2` overlap inset.
    - **Automatic vector typography hygiene**: Always render `\vec{B}`, `\hat{J}_{sys}`, `\vec{P}_\Lambda` with native SVG vector accents (`accent="vec"|"hat"` in `svg_overlay.py`) and enable `auto_avoid=True` so crowded rough-sketch labels never collide.
16. **Mandatory Pre-Render 3D Physics Hard-Gate (`assets/blender-cartoon-lib/physics_gate.py`)**: Every Blender 3D cartoon scene MUST call `physics_gate` **before** `bpy.ops.render.render()` and emit a `physics_gate_report.json`:
    - **P1**: Right-handed triad `(ex × ey) · ez > 0.98` and `z` aligned with beam axis.
    - **P2**: Biot-Savart magnetic field sign check $\vec{B}(0) \propto \sum q_i \vec{v}_i \times (-\vec{r}_i)$ (blocks reversed $\vec{B}$).
    - **P3**: Orbital angular momentum sign check $\vec{L} = \sum \vec{r}_i \times \vec{p}_i$.
    - **P4**: Jet quenching surface-bias & kinematics check (vertex inside QGP, back-to-back $\hat{u}_1 \cdot \hat{u}_2 < -0.90$, exact ray-ellipsoid exit lengths $L_1 < L_2$ matching narrower/leading vs broader/quenched cone).
    - **P5**: Impact parameter $b \perp \text{beam}$ consistency.
17. **Style A / Style B Auto-Router & Multi-Morphology QGP Selection**:
    - **Style A (`vector25d.py`)** for 2D/2.5D cross-sections without 3D reaction-plane grids or 3D triads (`organic_almond`, `hydro_contour_2d`, `cool_hadronizing_blob`).
    - **Style B (`cartoon3d.py` v9.0)** for true 3D perspective scenes, selecting the physics-matched QGP morphology rather than reusing a single generic orange sphere:
      - `thermal_volume` (molten crimson-amber `Principled Volume`, EM / jet quenching)
      - `anisotropic_dome` (crisp golden-orange 3D dome, elliptic flow $v_2$ / surface pressure arrows)
      - `hydro_contour_core` (lumpy displaced multi-contour thermal energy-density core, IP-Glasma / event-by-event hydro)
      - `vortical_swirl` (rotating indigo-cyan fluid disc, vorticity / global polarization)
      - `hadronizing_cool_cloud` (lumpy cool silver-slate freeze-out medium, ALICE hadronization)
      - `cylindrical_shell_vol` (dual-layer frosted shell + warm axial volume, $\gamma$-jet / Bjorken cylinder)
18. **All-6-Family Multi-Variant Scene Selection (v10.0, Corpus-Calibrated)**: Never reuse one default visual motif across distinct physics archetypes—select scene-specific variants across all 6 HEP component families in `cartoon3d.COMPONENT_CATALOG` (Style B) and `vector25d.VECTOR_COMPONENT_CATALOG` (Style A):
    - **F1 Nuclei**: `nucleon_cluster` (spherical A+A), `lorentz_nucleon_pancake` (ultrarelativistic slab), `deformed_nucleus` ($\beta_2/\beta_3$ isobar/U+U), `spectator_crescent` (off-central), Style A `translucent_shell` / `packed_spheres` / `lorentz_ellipse`.
    - **F2 QGP & Spacetime**: 6 QGP morphologies + `add_glasma_flux_bundle` (CGC initial state) + `add_spacetime_evolution_cone` (3D Bjorken proper-time $\tau$ funnel) + Style A `bjorken_lightcone_svg`.
    - **F3 Jets & Wakes**: `add_jet_cone` + `add_jet_shower_hadron_tips` (tapered tracks, zero lollipop balls) + `add_mach_cone_wake` (3D supersonic Mach cone + concentric blue diffusion wake ripples, PRL 2025 style) + Style A `fading_jet_cone_svg`.
    - **F4 Fields, Vorticity & Spin**: 3D block/thin/double arrows + `add_vorticity_rings` (layered glowing toroidal circulation rings, PRR 2026 style) + `add_photon_wave_3d` + `add_spinning_top_particle` ($\Lambda$ polarization) + Style A `circle_dot_cross_svg` / `timeline_bar_svg`.
    - **F5 Detectors & Beams**: `add_barrel_detector_cutaway` (ALICE/STAR TPC + calorimeter barrel cutaway) + `add_beampipe_with_ip` + `add_hex_detector_array` (ZDC/forward calorimeter) + `add_dipole_magnet_block` + Style A `detector_ring_cutaway_svg`.
    - **F6 Hadrons, Quarks & Strings**: `add_quarks_and_gluons`, `add_hadron_particle`, `add_color_flux_tube`, Style A `quark_cluster_svg` (`meson` / `baryon` / `tetraquark`), `quarkonium_pair_svg`, `chiral_charge_dipole_svg`, `feynman_gluon_spring_path`, & `color_string_svg`.
19. **Scientific Precision, Probabilistic Semantics & Trajectory Topology Gate (v12.1, Mandatory for ALL Figures)**:
    - **Force vs. Gradient sign**: Outward hydrodynamic expansion is driven by $-\nabla P$ (never label outward expansion arrows as $+\nabla P$).
    - **Probabilistic vs. Deterministic**: Weak hyperon decays ($\Lambda \to p\pi^-$) must show the normalized full-$4\pi$ rest-frame probability $\frac{dP}{d\Omega^*} = \frac{1}{4\pi}(1 + \alpha_\Lambda P_\Lambda \cos\theta^*)$ (nonzero in all directions, never a restricted cone); UPC photon linear polarization is an orientation axis $\boldsymbol{\epsilon}_\perp \parallel \mathbf{b}$ (preferential alignment, never $\langle\boldsymbol{\epsilon}\rangle$).
    - **Detector Trajectory Topology**: Far-forward collider/EIC diagrams must visually distinguish **charged beam/particles (magnetically deflected by dipoles → Off-Momentum / Roman Pots)** from **0° neutral particles (undeflected straight line → ZDC)**; Roman Pot active sensors must sit **adjacent to** (never intercepting) the nominal circulating hadron beam. Prefer clean technical 2.5D cutaway SVGs over generic 3D CAD cubes.
    - **Model-Dependent vs. Universal Claims**: Never write $r_D \to \infty$ in the confining QCD vacuum (Debye length is defined only in a thermal medium → write *"No thermal Debye screening"*); qualify quarkonium dissociation scales, CME separation (flow backgrounds), and exotic tetraquark/coalescence scaling, and include an explicit color/anticolor key whenever QCD color charges are drawn.
    - **Zero Glyph Tofu on Windows CairoSVG**: Always use `DejaVu Sans, Cambria Math` (never bare `Arial`) whenever math symbols (`∥`, `∇`, `₂`, `⁻`, `₅`, `∝`, `≥`, `θ*`) appear; avoid multiple `<tspan dy=...>` subscripts inside `text-anchor="middle"`.
20. **Equation-Driven Geometry & Approximation-Domain Discipline (v13.1, P12–P16)**:
    - **Equation-to-Geometry Exactness (`P14`)**: Every quantitative curve or polar probability contour (e.g., HBT $C_2(q) = 1 + \lambda e^{-q^2 R^2/\hbar^2}$ with explicit $\hbar c = 197.3\text{ MeV}\cdot\text{fm}$ ticks/HWHM; spin-alignment $\frac{dP}{d\Omega^*} = \frac{3}{8\pi}[(1-\rho_{00})+(3\rho_{00}-1)\cos^2\theta^*]$ on a common radial scale) MUST be mathematically generated from its exact equation rather than approximated by hand.
    - **Projection & Density-Matrix Assumptions (`P12`–`P13`)**: Qualify 3D-to-2D projections (*"Representative 3-fold projection"* for tetrahedral $^{16}\text{O}$), azimuthal averaging ($\phi^*$-averaged off-diagonal spin-density matrix), and HBT *"region of homogeneity"* (not full fireball radius).
    - **Non-Abelian Fields & Approximation Domains (`P15`–`P16`)**: Write $E_z^a, B_z^a \ne 0$ (never restrictive $E \parallel B \parallel z$ or gauge-dependent signs) for Glasma domains with gauge-invariant energy density $\mathcal{E}_{\text{long}} = \frac{1}{2}\sum_a[(E_z^a)^2+(B_z^a)^2]$ and transverse scale $\ell_\perp \sim Q_s^{-1}$; show dimensioned LPM hierarchy $\lambda_{\text{mfp}} \ll \tau_f \lesssim L$; separate continuum (e.g., Drell–Yan) from localized resonances ($J/\psi$ at 3.097 GeV/$c^2$) in EM probe spectra.
    - **Causal Spacetime, Variable-Dependent Boundaries & Signed Projections (`P17`–`P19`)**: Keep all post-collision production markers inside the forward light cone ($t > |z|$) with explicit leader lines; derive every phase-space boundary equation from a common physical parameter set before drawing polygons (e.g., Lund jet plane $t_f = t_{\text{med}}(\omega) \implies k_\perp^3\theta = 2\hat{q}$ has slope **+1/3**, NOT +1, meeting $t_f = L$ slope +1 and $k_\perp = Q_s$ at $(\ln 1/\theta_c, \ln Q_s)$); always pair plane-normal unit vectors with signed observables and their projections (e.g., $\mathbf{P}_\Lambda^{\text{trans}} = P_T\hat{\mathbf{n}}_{\text{PP}}$, $P_{\text{global}}^{\text{trans}} = \langle P_T\hat{\mathbf{n}}_{\text{PP}}\cdot\hat{\mathbf{L}}\rangle$).

## 4. Verification Checklist (Every Sketch → Finished Figure Run)

1. **Structural topology 1-to-1 match**: panel count, slice count, solid/dashed arcs, arrow twist directions, inset zoom arrows, and all label strings match the author sketch.
2. **Zero glyph tofu / overlap**: inspect rendered preview at ≤1800px (`preview.py`) to confirm every math symbol (`ℰ`, `ε`, `Φ`, `η`, `≲`, `✂`) renders cleanly.
3. **Pure editable vector delivery**: SVG (named semantic `<g>` layers, native `<text>`, 0 raster embeds) + PDF (`check_delivery.py` PASS) + 300–600 dpi PNG (`check_render.py` PASS).

---

## v16.1 True-Blind Hard Physics & Integrity Rules (`P20`–`P25`, ChatGPT Epoch v18 Audit)

- **Rule 21 (`P20` Quantitative Data Provenance Gate)**: NEVER reconstruct quantitative data panels (axis multipliers like `×10⁵` vs `×10⁻⁴`, data points, error bars, or shaded bands) by visual guesswork from a blurry sketch. Require a verified data table (`axis_units`, `axis_multiplier`, `values`, `uncertainties`); if unavailable, explicitly watermark the panel `Illustrative reconstruction — numerical data unverified`.
- **Rule 22 (`P21` Immutable Scientific Color Semantics)**: Lock particle quantum-number identities BEFORE aesthetic styling. Canonical QCD color–anticolor pairs MUST use `R ↔ anti-R` (`#ef4444` / `#06b6d4`), `G ↔ anti-G` (`#22c55e` / `#d946ef`), `B ↔ anti-B` (`#2563eb` / `#eab308`). Never substitute arbitrary aesthetic hues (e.g. swapping `G/anti-G` green–magenta into teal–yellow).
- **Rule 23 (`P22` World-Coordinate Geometry Kernel)**: Construct ALL 3D/DIS/TMD planes, vectors ($\mathbf{q}=\mathbf{l}-\mathbf{l}'$, $\mathbf{v}_T\cdot\hat{\mathbf{q}}=0$), and signed azimuths ($\phi = \mathrm{atan2}[\hat{\mathbf{q}}\cdot(\hat{\mathbf{r}}\times\mathbf{v}_T), \hat{\mathbf{r}}\cdot\mathbf{v}_T]$) in shared 3D world coordinates BEFORE projection. Never eyeball 3D relationships in 2D SVG coordinates.
- **Rule 24 (`P23` Scientific Topology & Divergence-Free Field Preservation)**:
  - Cartesian axes MUST remain strictly straight regardless of hand-sketch wobble.
  - Magnetic field lines MUST satisfy $\nabla\cdot\mathbf{B}=0$: draw continuous divergence-free streamlines (never disconnected vertical segments terminating inside the QGP).
  - Preserve clipped domain boundaries, ray continuations, and directional arrowheads as semantic objects.
- **Rule 25 (`P24` Proper-Time Domain & Analytical $-\nabla P$ Coupling)**:
  - Standard Bjorken proper time $\tau = \sqrt{t^2 - z^2} \ge 0$ is **NEVER negative** (`τ < 0` is a hard physics error!). Use coordinate time $t < 0$ for pre-collision incoming nuclei and $\tau \ge 0$ post-collision; mark numerical stage timescales (`~0.2`, `1–10 fm/c`) explicitly as illustrative.
  - Couple anisotropic hydro fireball geometry $P(x,y,z)=P_0\exp[-x^2/(2R_x^2)-y^2/(2R_y^2)-z^2/(2R_z^2)]$ analytically to expansion arrows $-\nabla P = P(x/R_x^2, y/R_y^2, z/R_z^2)$.
- **Rule 26 (`P25` Ambiguity-Aware Provenance & Matte Editorial Shading)**:
  - Tag uncertain sketch inferences as `ambiguous`/`unsupported` rather than silently presenting them as verified facts.
  - Default 3D nucleon/particle shading to matte editorial ceramic (`roughness ≈ 0.46–0.58`, `coat ≈ 0.15–0.20`), avoiding glossy plastic highlights.

## v17.1 Certification & Provenance Locks (`P26`–`P30`, ChatGPT v18.1 Audit)

- **Rule 27 (`P26` Source-Definition Lock)**: Never invent or substitute an unreadable/source-specific equation (e.g. substituting spin-1 $\rho_{00}$ when a sketch's formula is illegible, or asserting $\mathbf{k}_T = \mathbf{p}_{T1}+\mathbf{p}_{T2}$ without verifying the source paper's definition). Leave unreadable equations as explicit placeholders or request author confirmation.
- **Rule 28 (`P27` Export Certification Tiers)**: Classify every delivered figure into Tier 1 (`Illustrative reconstruction`), Tier 2 (`Physics-verified schematic`), or Tier 3 (`Quantitative data-verified reproduction`).
- **Rule 29 (`P28` Rendered Geometry Regression)**: Verify projected axes, endpoints, clipping boundaries, and connected components match the validated scene graph.
- **Rule 30 (`P29` Final-Size Legibility Gate)**: Verify primary labels (`8–9 pt`), secondary labels (`7–8 pt`), primary strokes (`1.1–1.5 pt`), and auxiliary strokes (`0.5–0.8 pt`) at final journal print width.
- **Rule 31 (`P30` Benchmark Provenance Lock)**: Record input hashes, worker isolation, skill version, and gate reports; strictly distinguish true-blind held-out tests from post-audit regression rebuilds.

## v18.0 Semantic Archetype & Abstention Locks (`P31`–`P36`, ChatGPT Epoch v19 Held-Out Audit)

- **Rule 32 (`P31` Archetype Identity Lock)**: Validate particle species, spin representation ($1/2$ vs $1$), observable ($P$ vs $\rho_{00}$), and decay mechanism BEFORE selecting any trained template. Never let a visually similar prior template hijack a blurry sketch (e.g. substituting spin-1 $\rho_{00}$ for spin-$1/2$ hypertriton $^3_\Lambda\text{H}$ weak-decay polarimetry).
- **Rule 33 (`P32` Equation Semantic Validator)**: Verify via `physics_gate.check_spin_mechanism_equation` (`P19`) that every equation belongs to the identified physical mechanism, not merely that it is mathematically well-formed.
- **Rule 34 (`P33` Mass-Weighted Coordinate Kernel)**: Generate 3-body Jacobi $\boldsymbol{\lambda}$ origins from the exact mass-weighted CM $\mathbf{R}_{12} = (m_1\mathbf{r}_1+m_2\mathbf{r}_2)/(m_1+m_2)$ (`P20`), never blindly geometric midpoints when $m_1\neq m_2$.
- **Rule 35 (`P34` Unified Coordinate-Frame Transformation)**: Apply one single 3D world-coordinate frame to coordinate triads, shear/vorticity tensors, current vectors, and inset diagrams.
- **Rule 36 (`P35` Scientific Notation Completeness)**: Preserve internal dipole/momentum/separation annotations ($\mathbf{b}, z, (x, l_T)$) in Feynman/factorization diagrams as protected semantic objects.
- **Rule 37 (`P36` Ambiguity & Abstention Gate)**: When a sloppy sketch lacks readable evidence to distinguish competing physical mechanisms or equations, explicitly abstain or insert a labeled placeholder rather than silently substituting a confident wrong mechanism.

## v19.0 Completeness, Fermion-Flow & Partial-State Locks (`P37`–`P42`, ChatGPT Epoch v20 Audit)

- **Rule 38 (`P37` Essential Semantic Completeness)**: NEVER silently delete essential spin vectors ($\mathbf{S}_T$), reference planes, interior angles ($\varphi_{123}$), or momentum labels (`P22` `check_semantic_completeness`).
- **Rule 39 (`P38` Mathematical Glyph Integrity)**: Never substitute Latin letters for Greek symbols ($\Psi=0 \not\to V=0$, $\varepsilon \not\to E$); if a glyph is illegible, mark it `[?]` rather than substituting a wrong letter.
- **Rule 40 (`P39` Fermion-Flow Topology)**: In $q\bar{q}$ dipole & Feynman diagrams, distinguish momentum direction from fermion-number flow (`P21` `check_dipole_fermion_flow`: quark and antiquark legs MUST carry opposite fermion arrows).
- **Rule 41 (`P40` Exact Geometric Primitives)**: Use two translated circular disks + analytical lens overlap (`two_circle_lens_svg`), never an unfaithful single ellipse.
- **Rule 42 (`P41` Boundary-Condition Preservation)**: Preserve curved boundary attachments, horizon dots, and endpoint markers as semantic objects.
- **Rule 43 (`P42` Explicit Partial-Completion State)**: Tag outputs with `COMPLETE` | `PARTIAL` (with explicit `Scientific annotation unresolved` note) | `ABSTAIN`. Never export a stripped `PARTIAL` figure masquerading as `COMPLETE`.

## v20.0 Pre-Render Spec & Composite Hadron Aesthetics

- **Rule 44 (Pre-Render Element Spec Confirmation)**: Whenever the user provides a hand-sketch or new figure request with any unstated physics details (e.g. particle species $\pi/K/p$, 3D jet cones vs arrows, composite nucleon internal structure, exact equations), ALWAYS present a concise 10–15 line **Pre-Render Spec (`出图规格单`)** listing style, physical objects, coordinate conventions, and labels/equations for user confirmation or additions BEFORE launching Blender/SVG rendering.
- **Rule 45 (Context-Aware Nucleon Substructure)**: For **few-nucleon** ($p+p$, $p+A$) schematics, prefer `add_composite_nucleon_3d()` (translucent bag + 3 valence quarks + gluon springs) when nucleon substructure clarifies the collision. For **heavy-ion $A+A$** nuclei (`Au+Au`, `Pb+Pb`), keep `add_lorentz_fragment_disc()` or `add_nucleon_cluster()` with matte ceramic shading so many-nucleon clusters stay clean and uncluttered.
- **Rule 46 (v20.2 Editorial Matte & Hierarchy Defaults)**: Use `make_matte_editorial_mat` (`roughness=0.62`, `spec=0.20`, `coat=0.06`) and `EDITORIAL_PALETTE` (`participants #BD6258`, `spectators #71869E`, `current #25866C`, `bfield #514CA0`, `qgp_core #D97543`) as the default for 3D nucleons/particles; keep rear-facing/outer auxiliary lines at reduced opacity (`0.30–0.40`) and route planar conceptual transport diagrams (e.g. shear quadrupole) to restrained Style A 2.5D.

## v20.3 Channel, Hypothesis & Lattice Locks (ChatGPT 12-Figure Audit)

- **Rule 47 (Interaction-Channel Identity Lock)**: Never confuse two-photon fusion ($\gamma\gamma \to X$) with photonuclear vector-meson photoproduction ($\gamma A \to V A$). Verify the channel against the source figure before labeling.
- **Rule 48 (Scientific Hypothesis Qualifier)**: Explicitly qualify unconfirmed or model-dependent structures (e.g. `f₀(980): candidate tetraquark`, `Hypothetical CEP` / `Conjectured QCD Phase Diagram`). Never present hypotheses as established facts.
- **Rule 49 (Lattice Notation Distinction)**: Explicitly distinguish lattice site counts ($N_\eta, N_\perp$), lattice spacings ($a_\eta, a_\perp$), and physical/rapidity extents ($\Delta\eta = N_\eta a_\eta, L = N_\perp a_\perp$). Never silently swap site counts for coordinate intervals.
- **Rule 50 (Two-Layer Dynamic Physics Contracts `D1–Dk` & `.blend` Export, V6.0.2)**: For every figure whose domain physics extends beyond static invariants `P1–P25`, synthesize 3–6 figure-specific executable numerical assertions (`D1–Dk`) via `assets/blender-cartoon-lib/dynamic_gate.py` (`DynamicContract`), present them in the Pre-Render Spec (`出图规格单`) for author sign-off before rendering, execute `contract.certify(static_report=..., out_json=...)` fail-closed (never waiving Layer-1 static gates), and export an editable `.blend` project file alongside `.svg` and `.png` for all Style B 3D renders.
