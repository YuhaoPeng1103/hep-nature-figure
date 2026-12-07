"""
vector25d.py —— hep-nature-figure Reusable Style A (Pure 2.5D Nature Vector SVG) Library (v2.0)
===============================================================================================
For clean 2D/2.5D cross-section, spacetime, cascade, and quark-cluster HEP schematics
(no 3D reaction-plane grid or 3D Cartesian triad).
Produces 100% pure native editable SVG (zero AI pixels, zero raster embeds, infinite zoom, <1s render).

Multi-family coverage (all 6 HEP component families):
  - F1 Nuclei & Collisions : nucleus_cluster_svg (translucent_shell / packed_spheres / lorentz_ellipse)
  - F2 QGP & Spacetime     : qgp_defs_svg (organic_almond / hydro_contour_2d / cool_hadronizing_blob),
                             organic_blob_path, bjorken_lightcone_svg
  - F3 Jets & Gluons       : wavy_gluon_path, fading_jet_cone_svg, hadron_shower_tips_svg
  - F4 Fields & Timelines  : arrow_svg, timeline_bar_svg, circle_dot_cross_svg (in/out of page vectors)
  - F5 Detectors           : detector_ring_cutaway_svg
  - F6 Hadrons & Quarks    : quark_cluster_svg (meson / baryon / tetraquark), color_string_svg
"""
import math
import random

VECTOR_COMPONENT_CATALOG = {
    "F1_Nuclei": ["translucent_shell", "packed_spheres", "lorentz_ellipse"],
    "F2_QGP_Spacetime": ["organic_almond", "hydro_contour_2d", "cool_hadronizing_blob", "bjorken_lightcone"],
    "F3_Jets_Gluons": ["fading_jet_cone", "wavy_gluon", "hadron_shower_tips"],
    "F4_Fields_Timelines": ["arrow_svg", "timeline_bar", "vector_in_out_page"],
    "F5_Detectors": ["detector_ring_cutaway"],
    "F6_Hadrons_Quarks": ["meson_oval", "baryon_oval", "tetraquark_oval", "color_string"],
}


# ---------------------------------------------------------------------------
# F2: QGP & Spacetime
# ---------------------------------------------------------------------------
def organic_blob_path(cx: float, cy: float, rx: float, ry: float, amp: float = 6.0, freq: int = 12, phase: float = 0.2, n: int = 120) -> str:
    """Smooth wavy organic closed SVG path (avoids sterile geometric ellipse look)."""
    pts = []
    for i in range(n):
        th = 2.0 * math.pi * i / n
        wob = 1.0 + (amp / max(rx, 1.0)) * (0.65 * math.sin(freq * th + phase) + 0.35 * math.cos((freq - 5) * th + 1.1))
        pts.append((cx + rx * wob * math.cos(th), cy + ry * wob * math.sin(th)))
    return f"M {pts[0][0]:.1f} {pts[0][1]:.1f} " + " ".join(f"L {x:.1f} {y:.1f}" for x, y in pts[1:]) + " Z"


def qgp_defs_svg(grad_id: str = "qgp_grad", style: str = "organic_almond") -> str:
    """Reusable radial gradient defs for 3 distinct Style A 2.5D QGP morphologies."""
    if style == "hydro_contour_2d":
        return f'''    <radialGradient id="{grad_id}" cx="48%" cy="48%" r="54%">
      <stop offset="0%" stop-color="#fef08a" stop-opacity="0.98"/>
      <stop offset="28%" stop-color="#f97316" stop-opacity="0.92"/>
      <stop offset="56%" stop-color="#dc2626" stop-opacity="0.82"/>
      <stop offset="78%" stop-color="#14b8a6" stop-opacity="0.68"/>
      <stop offset="96%" stop-color="#3b82f6" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#93c5fd" stop-opacity="0.0"/>
    </radialGradient>'''
    if style == "cool_hadronizing_blob":
        return f'''    <radialGradient id="{grad_id}" cx="44%" cy="44%" r="55%">
      <stop offset="0%" stop-color="#f8fafc" stop-opacity="0.96"/>
      <stop offset="55%" stop-color="#cbd5e1" stop-opacity="0.88"/>
      <stop offset="88%" stop-color="#64748b" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#94a3b8" stop-opacity="0.0"/>
    </radialGradient>'''
    # Default: organic_almond (molten amber-vermilion)
    return f'''    <radialGradient id="{grad_id}" cx="48%" cy="48%" r="54%">
      <stop offset="0%" stop-color="#fef08a" stop-opacity="0.96"/>
      <stop offset="30%" stop-color="#fb923c" stop-opacity="0.90"/>
      <stop offset="68%" stop-color="#ea580c" stop-opacity="0.76"/>
      <stop offset="93%" stop-color="#c2410c" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#fed7aa" stop-opacity="0.0"/>
    </radialGradient>'''


def bjorken_lightcone_svg(cx: float, cy: float, half_w: float = 210.0, height: float = 210.0,
                          tau_fracs=(0.24, 0.50, 0.78), colors=("#ef4444", "#f97316", "#3b82f6")) -> str:
    """Pure SVG (t, z) Bjorken spacetime evolution light-cone with hyperbolae tau = const."""
    parts = ['<g class="bjorken-lightcone">']
    # Forward light cone boundary t = |z|
    parts.append(f'  <line x1="{cx-half_w:.1f}" y1="{cy-height:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#64748b" stroke-width="2.0" stroke-dasharray="6,4"/>')
    parts.append(f'  <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx+half_w:.1f}" y2="{cy-height:.1f}" stroke="#64748b" stroke-width="2.0" stroke-dasharray="6,4"/>')
    # Incoming Au+Au worldlines (slightly sub-luminal)
    parts.append(f'  <line x1="{cx-half_w*0.55:.1f}" y1="{cy+height*0.35:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#334155" stroke-width="2.6"/>')
    parts.append(f'  <line x1="{cx+half_w*0.55:.1f}" y1="{cy+height*0.35:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#334155" stroke-width="2.6"/>')
    # Hyperbolae t = sqrt(tau^2 + z^2)
    for frac, col in zip(tau_fracs, colors):
        tau = height * frac
        z_max = math.sqrt(max(1.0, (height * 0.96) ** 2 - tau ** 2))
        z_max = min(z_max, half_w * 0.94)
        pts = []
        for k in range(41):
            z = -z_max + 2.0 * z_max * (k / 40.0)
            t = math.sqrt(tau * tau + z * z)
            pts.append((cx + z, cy - t))
        d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        parts.append(f'  <path d="{d}" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round"/>')
    # Axes z and t
    parts.append(arrow_svg(cx - half_w * 1.05, cy, cx + half_w * 1.05, cy, color="#1e293b", width=2.2))
    parts.append(arrow_svg(cx, cy + height * 0.42, cx, cy - height * 1.08, color="#1e293b", width=2.2))
    parts.append('</g>')
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# F1: Nuclei & Collisions
# ---------------------------------------------------------------------------
def nucleus_cluster_svg(cx: float, cy: float, r: float = 72.0, n_nucleons: int = 28,
                        style: str = "translucent_shell", seed: int = 7,
                        colors=("#2563eb", "#dc2626", "#7c3aed")) -> str:
    """2.5D shaded nucleus in 3 journal styles: translucent_shell (cascade), packed_spheres, lorentz_ellipse."""
    rng = random.Random(seed)
    rx = r * (0.42 if style == "lorentz_ellipse" else 1.0)
    ry = r
    parts = [f'<g class="nucleus-{style}">']
    if style in ("translucent_shell", "lorentz_ellipse"):
        parts.append(f'  <ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#e2e8f0" fill-opacity="0.52" stroke="#64748b" stroke-width="1.8"/>')
    nuc_r = max(4.2, r * (0.095 if style == "translucent_shell" else 0.145))
    pts = []
    for _ in range(n_nucleons):
        u = math.sqrt(rng.uniform(0.0, 0.86))
        th = rng.uniform(0.0, 2.0 * math.pi)
        px = cx + u * (rx - nuc_r * 0.9) * math.cos(th)
        py = cy + u * (ry - nuc_r * 0.9) * math.sin(th)
        pts.append((px, py, rng.choice(colors)))
    pts.sort(key=lambda t: t[1])
    for px, py, col in pts:
        parts.append(f'  <circle cx="{px:.1f}" cy="{py:.1f}" r="{nuc_r:.1f}" fill="{col}" fill-opacity="0.90" stroke="#ffffff" stroke-width="0.8"/>')
        parts.append(f'  <circle cx="{px-nuc_r*0.26:.1f}" cy="{py-nuc_r*0.26:.1f}" r="{nuc_r*0.26:.1f}" fill="#ffffff" fill-opacity="0.22"/>')
    parts.append('</g>')
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# F3: Jets & Gluons
# ---------------------------------------------------------------------------
def wavy_gluon_path(x0: float, y0: float, dx: float, dy: float, turns: float = 3.2, amp: float = 7.5) -> str:
    """Clean sinusoidal wavy gluon / photon path with tapered ends."""
    L = max(1e-3, math.hypot(dx, dy))
    tx, ty = dx / L, dy / L
    px, py = -ty, tx
    pts = []
    for k in range(45):
        t = k / 44.0
        env = math.sin(min(1.0, t * 6.0) * math.pi * 0.5) * (1.0 if t < 0.85 else (1.0 - t) / 0.15)
        w = amp * env * math.sin(2.0 * math.pi * turns * t)
        pts.append((x0 + dx * t + px * w, y0 + dy * t + py * w))
    return "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def fading_jet_cone_svg(x0: float, y0: float, angle_deg: float, length: float = 220.0,
                        half_angle_deg: float = 14.0, grad_id: str = "jet_cone_g",
                        color_hex: str = "#2563eb", opacity_base: float = 0.52) -> tuple[str, str]:
    """Returns (defs_snippet, shape_snippet) for an axially faded 2.5D jet cone (zero hard rim)."""
    rad = math.radians(angle_deg)
    a1 = math.radians(angle_deg - half_angle_deg)
    a2 = math.radians(angle_deg + half_angle_deg)
    x_end = x0 + length * math.cos(rad)
    y_end = y0 + length * math.sin(rad)
    p1x, p1y = x0 + length * math.cos(a1), y0 + length * math.sin(a1)
    p2x, p2y = x0 + length * math.cos(a2), y0 + length * math.sin(a2)
    defs = f'''    <linearGradient id="{grad_id}" gradientUnits="userSpaceOnUse" x1="{x0:.1f}" y1="{y0:.1f}" x2="{x_end:.1f}" y2="{y_end:.1f}">
      <stop offset="0%" stop-color="{color_hex}" stop-opacity="{opacity_base:.2f}"/>
      <stop offset="68%" stop-color="{color_hex}" stop-opacity="{opacity_base*0.42:.2f}"/>
      <stop offset="100%" stop-color="{color_hex}" stop-opacity="0.0"/>
    </linearGradient>'''
    shape = f'<path d="M {x0:.1f} {y0:.1f} L {p1x:.1f} {p1y:.1f} L {p2x:.1f} {p2y:.1f} Z" fill="url(#{grad_id})"/>'
    return defs, shape


def hadron_shower_tips_svg(x0: float, y0: float, angle_deg: float, length: float = 220.0,
                           half_angle_deg: float = 14.0, n_tracks: int = 6, color: str = "#1d4ed8", seed: int = 3) -> str:
    """Clean curved tapered particle tracks inside a 2.5D jet cone (zero lollipop balls)."""
    rng = random.Random(seed)
    parts = ['<g class="jet-tracks">']
    for i in range(n_tracks):
        frac = -0.82 + 1.64 * (i / max(1, n_tracks - 1))
        a = math.radians(angle_deg + frac * half_angle_deg * 0.92)
        a_mid = math.radians(angle_deg + frac * half_angle_deg * 0.48 + rng.uniform(-1.5, 1.5))
        L = length * rng.uniform(0.72, 1.04)
        mx, my = x0 + L * 0.55 * math.cos(a_mid), y0 + L * 0.55 * math.sin(a_mid)
        ex, ey = x0 + L * math.cos(a), y0 + L * math.sin(a)
        sw = 2.4 if abs(frac) < 0.35 else 1.5
        parts.append(f'  <path d="M {x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{color}" stroke-width="{sw:.1f}" stroke-linecap="round" stroke-opacity="0.88"/>')
    parts.append('</g>')
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# F4: Fields, Vectors & Timelines
# ---------------------------------------------------------------------------
def arrow_svg(x0: float, y0: float, x1: float, y1: float, color: str = "#1e293b", width: float = 2.4,
              head: float = 10.0, double: bool = False) -> str:
    """Clean self-contained vector arrow without relying on SVG markers (CairoSVG-safe)."""
    dx, dy = x1 - x0, y1 - y0
    L = max(1e-3, math.hypot(dx, dy))
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    sx0 = x0 + (head * 0.7 if double else 0.0) * ux
    sy0 = y0 + (head * 0.7 if double else 0.0) * uy
    sx1 = x1 - head * 0.7 * ux
    sy1 = y1 - head * 0.7 * uy
    parts = [f'<line x1="{sx0:.1f}" y1="{sy0:.1f}" x2="{sx1:.1f}" y2="{sy1:.1f}" stroke="{color}" stroke-width="{width:.1f}" stroke-linecap="round"/>']
    # Head at end
    h1x, h1y = x1 - head * ux + head * 0.45 * px, y1 - head * uy + head * 0.45 * py
    h2x, h2y = x1 - head * ux - head * 0.45 * px, y1 - head * uy - head * 0.45 * py
    parts.append(f'<polygon points="{x1:.1f},{y1:.1f} {h1x:.1f},{h1y:.1f} {h2x:.1f},{h2y:.1f}" fill="{color}"/>')
    if double:
        g1x, g1y = x0 + head * ux + head * 0.45 * px, y0 + head * uy + head * 0.45 * py
        g2x, g2y = x0 + head * ux - head * 0.45 * px, y0 + head * uy - head * 0.45 * py
        parts.append(f'<polygon points="{x0:.1f},{y0:.1f} {g1x:.1f},{g1y:.1f} {g2x:.1f},{g2y:.1f}" fill="{color}"/>')
    return "\n".join(parts)


def circle_dot_cross_svg(cx: float, cy: float, r: float = 12.0, direction: str = "out",
                         color: str = "#1d4ed8", width: float = 2.2) -> str:
    """Physics symbol for vector pointing out of page (dot) or into page (cross)."""
    parts = [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="{color}" stroke-width="{width:.1f}"/>']
    if direction == "out":
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.32:.1f}" fill="{color}"/>')
    else:
        d = r * 0.56
        parts.append(f'<line x1="{cx-d:.1f}" y1="{cy-d:.1f}" x2="{cx+d:.1f}" y2="{cy+d:.1f}" stroke="{color}" stroke-width="{width:.1f}" stroke-linecap="round"/>')
        parts.append(f'<line x1="{cx+d:.1f}" y1="{cy-d:.1f}" x2="{cx-d:.1f}" y2="{cy+d:.1f}" stroke="{color}" stroke-width="{width:.1f}" stroke-linecap="round"/>')
    return "\n".join(parts)


def timeline_bar_svg(x0: float, x1: float, y: float, color: str = "#b91c1c", ticks=(),
                     font_size: float = 16.0, label_color: str = "#334155") -> str:
    """Horizontal evolution timeline arrow with rendered tick marks & labels (x, label)."""
    parts = [arrow_svg(x0, y, x1, y, color=color, width=2.8, head=12.0)]
    for tx, lbl in ticks:
        parts.append(f'<line x1="{tx:.1f}" y1="{y-5:.1f}" x2="{tx:.1f}" y2="{y+5:.1f}" stroke="{color}" stroke-width="2.0"/>')
        if lbl:
            safe_lbl = str(lbl).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            parts.append(
                f'<text x="{tx:.1f}" y="{y+font_size+10:.1f}" text-anchor="middle" '
                f'font-family="DejaVu Sans, Cambria Math, sans-serif" font-size="{font_size:.1f}" fill="{label_color}">{safe_lbl}</text>'
            )
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# F5: Detectors
# ---------------------------------------------------------------------------
def detector_ring_cutaway_svg(cx: float, cy: float, r_in: float = 78.0, r_out: float = 112.0,
                              n_sectors: int = 12, color_ring: str = "#94a3b8", color_accent: str = "#b45309") -> str:
    """2.5D cylindrical TPC/TOF detector cross-section ring with segmented calorimeter sectors."""
    parts = ['<g class="detector-ring">']
    parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_out:.1f}" fill="#f1f5f9" stroke="{color_ring}" stroke-width="2.4"/>')
    parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_in:.1f}" fill="#ffffff" stroke="{color_accent}" stroke-width="2.2"/>')
    for k in range(n_sectors):
        a = 2.0 * math.pi * k / n_sectors
        x1, y1 = cx + r_in * math.cos(a), cy + r_in * math.sin(a)
        x2, y2 = cx + r_out * math.cos(a), cy + r_out * math.sin(a)
        parts.append(f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#cbd5e1" stroke-width="1.4"/>')
    parts.append('</g>')
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# F6: Hadrons, Quarks & Color Strings (v6.1: Canonical QCD Color Semantics P21)
# ---------------------------------------------------------------------------
QCD_COLOR_SEMANTICS = {
    "R": "#ef4444", "antiR": "#06b6d4",
    "G": "#22c55e", "antiG": "#d946ef",
    "B": "#2563eb", "antiB": "#eab308",
}


def quark_cluster_svg(cx: float, cy: float, kind: str = "baryon", r: float = 28.0, angle_deg: float = 0.0,
                      color_pair: str = "R", diquark_dash: bool = False) -> str:
    """Color-singlet hadron bag (meson qqbar, baryon qqq, or tetraquark) with canonical QCD color semantics (P21)."""
    parts = [f'<g class="hadron-{kind}" transform="translate({cx:.1f},{cy:.1f}) rotate({angle_deg:.1f})">']
    if kind == "meson":
        c1 = QCD_COLOR_SEMANTICS.get(color_pair, "#ef4444")
        c2 = QCD_COLOR_SEMANTICS.get(f"anti{color_pair}", "#06b6d4")
        parts.append(f'  <ellipse cx="0" cy="0" rx="{r*1.15:.1f}" ry="{r*0.64:.1f}" fill="#f8fafc" fill-opacity="0.82" stroke="#334155" stroke-width="1.6"/>')
        pts = [(-r * 0.48, 0.0, c1), (r * 0.48, 0.0, c2)]
    elif kind == "tetraquark":
        parts.append(f'  <ellipse cx="0" cy="0" rx="{r*1.25:.1f}" ry="{r*0.95:.1f}" fill="#ede9fe" fill-opacity="0.72" stroke="#7c3aed" stroke-width="1.6"/>')
        pts = [(-r * 0.45, -r * 0.34, QCD_COLOR_SEMANTICS["R"]), (r * 0.45, -r * 0.34, QCD_COLOR_SEMANTICS["antiR"]),
               (-r * 0.45, r * 0.34, QCD_COLOR_SEMANTICS["B"]), (r * 0.45, r * 0.34, QCD_COLOR_SEMANTICS["antiB"])]
    else:  # baryon
        parts.append(f'  <circle cx="0" cy="0" r="{r:.1f}" fill="#f8fafc" fill-opacity="0.82" stroke="#334155" stroke-width="1.6"/>')
        if diquark_dash:
            parts.append(f'  <ellipse cx="{r*0.20:.1f}" cy="{r*0.02:.1f}" rx="{r*0.56:.1f}" ry="{r*0.72:.1f}" fill="none" stroke="#475569" stroke-width="1.4" stroke-dasharray="4,3"/>')
        pts = [(0.0, -r * 0.44, QCD_COLOR_SEMANTICS["R"]), (-r * 0.42, r * 0.32, QCD_COLOR_SEMANTICS["G"]), (r * 0.42, r * 0.32, QCD_COLOR_SEMANTICS["B"])]
    qr = r * 0.28
    for qx, qy, col in pts:
        parts.append(f'  <circle cx="{qx:.1f}" cy="{qy:.1f}" r="{qr:.1f}" fill="{col}" stroke="#ffffff" stroke-width="1.0"/>')
        parts.append(f'  <circle cx="{qx-qr*0.28:.1f}" cy="{qy-qr*0.28:.1f}" r="{qr*0.28:.1f}" fill="#ffffff" fill-opacity="0.55"/>')
    parts.append('</g>')
    return "\n".join(parts)


def color_string_svg(x0: float, y0: float, x1: float, y1: float, color: str = "#6366f1", width: float = 5.0) -> str:
    """Soft translucent longitudinal QCD color flux tube / string."""
    return (
        f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{width*2.1:.1f}" stroke-opacity="0.22" stroke-linecap="round"/>\n'
        f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{width:.1f}" stroke-opacity="0.75" stroke-linecap="round"/>'
    )


def feynman_gluon_spring_path(x0: float, y0: float, x1: float, y1: float, loops: int = 6, amp: float = 9.0,
                              retrograde: float = 0.96) -> str:
    """True coiled/looped QCD gluon propagator path (distinct from sinusoidal photon; v5.0 closed loops)."""
    dx, dy = x1 - x0, y1 - y0
    L = max(1e-3, math.hypot(dx, dy))
    tx, ty = dx / L, dy / L
    px, py = -ty, tx
    n_pts = max(96, loops * 24)
    pts = []
    for k in range(n_pts + 1):
        t = k / float(n_pts)
        # Cycloid-like coil: advance along tangent + strong retrograde loop for true closed curly Feynman coils
        th = 2.0 * math.pi * loops * t
        env = math.sin(min(1.0, t * 8.0) * math.pi * 0.5) * math.sin(min(1.0, (1.0 - t) * 8.0) * math.pi * 0.5)
        s = L * t - amp * retrograde * math.sin(th) * env
        w = amp * (1.0 - math.cos(th)) * 0.58 * env
        pts.append((x0 + tx * s + px * w, y0 + ty * s + py * w))
    return "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def qcd_phase_diagram_svg(ox: float = 120.0, oy: float = 460.0, w: float = 520.0, h: float = 360.0,
                          cp_frac=(0.48, 0.48), show_ising_axes: bool = True) -> str:
    """v3.0 Style A: Publication-grade QCD Phase Diagram (T vs mu_B) with crossover, 1st-order line & critical point."""
    cpx = ox + w * cp_frac[0]
    cpy = oy - h * cp_frac[1]
    t0_y = oy - h * 0.72
    mu_end_x = ox + w * 0.84
    parts = ['<g class="qcd-phase-diagram">']
    # Soft phase region tints
    parts.append(f'  <path d="M {ox:.1f} {t0_y:.1f} Q {ox+w*0.28:.1f} {t0_y+12:.1f} {cpx:.1f} {cpy:.1f} Q {ox+w*0.74:.1f} {cpy+65:.1f} {mu_end_x:.1f} {oy:.1f} L {ox:.1f} {oy:.1f} Z" fill="#eff6ff" fill-opacity="0.72"/>')
    parts.append(f'  <path d="M {ox:.1f} {t0_y:.1f} Q {ox+w*0.28:.1f} {t0_y+12:.1f} {cpx:.1f} {cpy:.1f} Q {ox+w*0.74:.1f} {cpy+65:.1f} {mu_end_x:.1f} {oy:.1f} L {ox+w:.1f} {oy:.1f} L {ox+w:.1f} {oy-h:.1f} L {ox:.1f} {oy-h:.1f} Z" fill="#fff7ed" fill-opacity="0.65"/>')
    # Shaded critical region ellipse around CEP (enlarged +28% per v11.1 art-director audit)
    parts.append(f'  <ellipse cx="{cpx:.1f}" cy="{cpy:.1f}" rx="{w*0.185:.1f}" ry="{h*0.132:.1f}" transform="rotate(24 {cpx:.1f} {cpy:.1f})" fill="#bbf7d0" fill-opacity="0.72" stroke="#16a34a" stroke-width="1.4" stroke-dasharray="5,3"/>')
    # Smooth crossover (dashed) from T-axis to critical point
    parts.append(f'  <path d="M {ox:.1f} {t0_y:.1f} Q {ox+w*0.26:.1f} {t0_y+10:.1f} {cpx:.1f} {cpy:.1f}" fill="none" stroke="#dc2626" stroke-width="3.8" stroke-dasharray="9,6" stroke-linecap="round"/>')
    # First-order phase transition line (solid) from CEP to mu_B axis
    parts.append(f'  <path d="M {cpx:.1f} {cpy:.1f} Q {ox+w*0.72:.1f} {cpy+62:.1f} {mu_end_x:.1f} {oy:.1f}" fill="none" stroke="#dc2626" stroke-width="4.6" stroke-linecap="round"/>')
    # Optional Ising (r, h) local axes + horizontal reference & alpha_1, alpha_2 arcs at CEP
    if show_ising_axes:
        parts.append(f'  <line x1="{cpx-155:.1f}" y1="{cpy:.1f}" x2="{cpx+120:.1f}" y2="{cpy:.1f}" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4,4"/>')
        parts.append(arrow_svg(cpx + 105, cpy + 46, cpx - 148, cpy - 66, color="#1d4ed8", width=2.8, head=11))
        parts.append(arrow_svg(cpx + 32, cpy + 72, cpx - 56, cpy - 126, color="#0284c7", width=2.8, head=11))
        # Angle arcs alpha_1 (horizontal to r) and alpha_2 (horizontal to h)
        parts.append(f'  <path d="M {cpx-86:.1f} {cpy:.1f} A 86 86 0 0 1 {cpx-78:.1f} {cpy-35:.1f}" fill="none" stroke="#334155" stroke-width="1.6"/>')
        parts.append(f'  <path d="M {cpx-60:.1f} {cpy:.1f} A 60 60 0 0 1 {cpx-25:.1f} {cpy-54:.1f}" fill="none" stroke="#334155" stroke-width="1.6"/>')
    # Critical End Point marker
    parts.append(f'  <circle cx="{cpx:.1f}" cy="{cpy:.1f}" r="10.5" fill="#0f172a" stroke="#ffffff" stroke-width="2.6"/>')
    # Axes (T vertical, mu_B horizontal)
    parts.append(arrow_svg(ox, oy + 6, ox, oy - h - 18, color="#b91c1c", width=3.2, head=13))
    parts.append(arrow_svg(ox - 6, oy, ox + w + 22, oy, color="#b91c1c", width=3.2, head=13))
    parts.append('</g>')
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# v4.0 Niche Archetypes: Heavy-Flavor Quarkonium Debye Screening & CME Domain
# ---------------------------------------------------------------------------
def quarkonium_pair_svg(cx: float, cy: float, sep: float = 56.0, bound: bool = True,
                        label_q: str = "c", label_qbar: str = "c̄",
                        color_q: str = "#1d4ed8", color_qbar: str = "#dc2626") -> str:
    """v4.0 Niche F6: Heavy-quark Q-Qbar pair — bound (gluon spring + oval) vs color-screened dissociated in QGP."""
    x1, x2 = cx - sep * 0.5, cx + sep * 0.5
    parts = [f'<g class="quarkonium-{"bound" if bound else "screened"}">']
    if bound:
        parts.append(f'  <ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{sep*0.92:.1f}" ry="{sep*0.54:.1f}" fill="#eff6ff" fill-opacity="0.72" stroke="#3b82f6" stroke-width="1.8"/>')
        parts.append(f'  <path d="{feynman_gluon_spring_path(x1+14, cy, x2-14, cy, loops=5, amp=7.5)}" fill="none" stroke="#475569" stroke-width="2.2" stroke-linecap="round"/>')
    else:
        # Debye screening cloud of thermal light quarks/gluons separating Q and Qbar
        parts.append(f'  <circle cx="{x1:.1f}" cy="{cy:.1f}" r="30" fill="#fed7aa" fill-opacity="0.52" stroke="#ea580c" stroke-width="1.4" stroke-dasharray="4,3"/>')
        parts.append(f'  <circle cx="{x2:.1f}" cy="{cy:.1f}" r="30" fill="#fed7aa" fill-opacity="0.52" stroke="#ea580c" stroke-width="1.4" stroke-dasharray="4,3"/>')
        parts.append(f'  <line x1="{x1+20:.1f}" y1="{cy:.1f}" x2="{x2-20:.1f}" y2="{cy:.1f}" stroke="#94a3b8" stroke-width="2.0" stroke-dasharray="5,5"/>')
        # Small light thermal partons screening the color force in between
        for dx, dy, c_th in [(-14, -16, "#16a34a"), (12, 16, "#7c3aed"), (0, -2, "#f59e0b"), (-6, 18, "#0284c7")]:
            parts.append(f'  <circle cx="{cx+dx:.1f}" cy="{cy+dy:.1f}" r="5.5" fill="{c_th}" stroke="#ffffff" stroke-width="0.9"/>')
    # Heavy quark spheres
    for xq, lbl, col in [(x1, label_q, color_q), (x2, label_qbar, color_qbar)]:
        parts.append(f'  <circle cx="{xq:.1f}" cy="{cy:.1f}" r="16.5" fill="{col}" stroke="#ffffff" stroke-width="1.8"/>')
        parts.append(f'  <text x="{xq:.1f}" y="{cy+6:.1f}" text-anchor="middle" font-family="Cambria Math, Georgia, serif" font-size="18" font-style="italic" font-weight="700" fill="#ffffff">{lbl}</text>')
    parts.append('</g>')
    return "\n".join(parts)


def chiral_charge_dipole_svg(cx: float, cy: float, r: float = 96.0) -> str:
    """v4.0 Niche F4/F6: Chiral Magnetic Effect (CME) charge-separation schematic along B with spin-momentum lock."""
    parts = ['<g class="cme-dipole">']
    # Soft QGP chiral domain circle
    parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#fff7ed" stroke="#ea580c" stroke-width="2.0" stroke-dasharray="6,4"/>')
    # Strong vertical B-field arrow (upward)
    parts.append(arrow_svg(cx, cy + r * 1.28, cx, cy - r * 1.32, color="#2865B0", width=4.6, head=15))
    # Electric dipole accumulation: + at top, - at bottom
    for dx in (-34, 0, 34):
        parts.append(f'  <circle cx="{cx+dx:.1f}" cy="{cy-r*0.62:.1f}" r="11.5" fill="#dc2626" stroke="#ffffff" stroke-width="1.5"/>')
        parts.append(f'  <text x="{cx+dx:.1f}" y="{cy-r*0.62+5:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="700" fill="#ffffff">+</text>')
        parts.append(f'  <circle cx="{cx+dx:.1f}" cy="{cy+r*0.62:.1f}" r="11.5" fill="#2563eb" stroke="#ffffff" stroke-width="1.5"/>')
        parts.append(f'  <text x="{cx+dx:.1f}" y="{cy+r*0.62+5:.1f}" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="700" fill="#ffffff">−</text>')
    # Induced CME current J_V arrows parallel to B
    parts.append(arrow_svg(cx - r * 0.52, cy + 28, cx - r * 0.52, cy - 28, color="#dc2626", width=2.8, head=10))
    parts.append(arrow_svg(cx + r * 0.52, cy + 28, cx + r * 0.52, cy - 28, color="#dc2626", width=2.8, head=10))
    parts.append('</g>')
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# v5.0 Big-Data Blind-Mined Primitives (Braces, Ring Nodes, Triad, Block Arrow, Vec Accent)
# ---------------------------------------------------------------------------
def curly_brace_svg(x: float, y0: float, y1: float, width: float = 16.0, side: str = "right",
                    color: str = "#334155", stroke_width: float = 2.0) -> str:
    """Clean vertical curly brace for rapidity gaps (Delta Y, Y_P) or interval annotations."""
    s = 1.0 if side == "right" else -1.0
    ym = 0.5 * (y0 + y1)
    r = min(abs(y1 - y0) * 0.22, width * 0.9)
    sgn = 1.0 if y1 >= y0 else -1.0
    d = (
        f"M {x:.1f} {y0:.1f} "
        f"Q {x + s*width*0.65:.1f} {y0:.1f} {x + s*width*0.65:.1f} {y0 + sgn*r:.1f} "
        f"L {x + s*width*0.65:.1f} {ym - sgn*r:.1f} "
        f"Q {x + s*width*0.65:.1f} {ym:.1f} {x + s*width:.1f} {ym:.1f} "
        f"Q {x + s*width*0.65:.1f} {ym:.1f} {x + s*width*0.65:.1f} {ym + sgn*r:.1f} "
        f"L {x + s*width*0.65:.1f} {y1 - sgn*r:.1f} "
        f"Q {x + s*width*0.65:.1f} {y1:.1f} {x:.1f} {y1:.1f}"
    )
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{stroke_width:.1f}" stroke-linecap="round"/>'


def ring_nodes_svg(cx: float, cy: float, radius: float = 120.0, n_nodes: int = 6,
                   node_colors=None, dashed_axes=None, ring_color: str = "#64748b") -> str:
    """Cyclic N-node azimuthal / spin-ring diagram with spindle nodes & optional dashed orientation axes."""
    if node_colors is None:
        node_colors = ["#dc2626", "#16a34a", "#2563eb"]
    parts = ['<g class="ring-nodes">']
    parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="none" stroke="{ring_color}" stroke-width="5.0" stroke-opacity="0.28"/>')
    parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="none" stroke="#1e293b" stroke-width="2.0"/>')
    for k in range(n_nodes):
        ang = -math.pi * 0.5 + 2.0 * math.pi * k / float(n_nodes)
        nx, ny = cx + radius * math.cos(ang), cy + radius * math.sin(ang)
        deg = math.degrees(ang) + 90.0
        col = node_colors[k % len(node_colors)]
        parts.append(
            f'  <polygon points="0,-16 6,0 0,16 -6,0" transform="translate({nx:.1f},{ny:.1f}) rotate({deg:.1f})" '
            f'fill="{col}" stroke="#1e293b" stroke-width="1.2"/>'
        )
        if dashed_axes and k in dashed_axes:
            a_d = math.radians(dashed_axes[k])
            L = 34.0
            parts.append(
                f'  <line x1="{nx - L*math.cos(a_d):.1f}" y1="{ny - L*math.sin(a_d):.1f}" '
                f'x2="{nx + L*math.cos(a_d):.1f}" y2="{ny + L*math.sin(a_d):.1f}" '
                f'stroke="{col}" stroke-width="2.0" stroke-dasharray="5,4"/>'
            )
    parts.append('</g>')
    return "\n".join(parts)


def corner_triad_25d_svg(ox: float, oy: float, length: float = 42.0, labels=("x", "y", "z"),
                         color: str = "#1e293b") -> str:
    """Reusable right-handed 2.5D corner coordinate triad (x right, y up, z out-of-page dot or oblique)."""
    parts = ['<g class="corner-triad">']
    parts.append(arrow_svg(ox, oy, ox + length, oy, color=color, width=2.0, head=7.5))
    parts.append(arrow_svg(ox, oy, ox, oy - length, color=color, width=2.0, head=7.5))
    parts.append(circle_dot_cross_svg(ox, oy, r=6.5, direction="out", color=color))
    parts.append(f'  <text x="{ox+length+8:.1f}" y="{oy+5:.1f}" font-family="Cambria Math, Georgia, serif" font-size="18" font-style="italic" fill="{color}">{labels[0]}</text>')
    parts.append(f'  <text x="{ox-4:.1f}" y="{oy-length-7:.1f}" font-family="Cambria Math, Georgia, serif" font-size="18" font-style="italic" fill="{color}">{labels[1]}</text>')
    parts.append(f'  <text x="{ox-20:.1f}" y="{oy+18:.1f}" font-family="Cambria Math, Georgia, serif" font-size="18" font-style="italic" fill="{color}">{labels[2]}</text>')
    parts.append('</g>')
    return "\n".join(parts)


def block_arrow_25d_svg(x0: float, y0: float, x1: float, y1: float, shaft_w: float = 16.0,
                        head_w: float = 34.0, head_l: float = 24.0, fill: str = "#ef4444",
                        stroke: str = "#991b1b") -> str:
    """Clean 2.5D hydrodynamic pressure-gradient (-grad P) block arrow."""
    dx, dy = x1 - x0, y1 - y0
    L = max(1e-3, math.hypot(dx, dy))
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    sl = max(2.0, L - head_l)
    pts = [
        (x0 + px * shaft_w * 0.5, y0 + py * shaft_w * 0.5),
        (x0 + ux * sl + px * shaft_w * 0.5, y0 + uy * sl + py * shaft_w * 0.5),
        (x0 + ux * sl + px * head_w * 0.5, y0 + uy * sl + py * head_w * 0.5),
        (x1, y1),
        (x0 + ux * sl - px * head_w * 0.5, y0 + uy * sl - py * head_w * 0.5),
        (x0 + ux * sl - px * shaft_w * 0.5, y0 + uy * sl - py * shaft_w * 0.5),
        (x0 - px * shaft_w * 0.5, y0 - py * shaft_w * 0.5),
    ]
    pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{pstr}" fill="{fill}" stroke="{stroke}" stroke-width="1.6" stroke-linejoin="round"/>'


def vec_arrow_over_svg(x: float, y: float, font_size: float = 22.0, color: str = "#111111") -> str:
    """Crisp native SVG vector over-arrow (\\vec) above a symbol center (x, y) — zero Unicode combining tofu."""
    ay = y - font_size * 0.86
    aw = font_size * 0.34
    sw = max(1.6, font_size * 0.065)
    return (
        f'<g stroke="{color}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
        f'<line x1="{x-aw:.1f}" y1="{ay:.1f}" x2="{x+aw:.1f}" y2="{ay:.1f}"/>'
        f'<path d="M {x+aw-font_size*0.16:.1f} {ay-font_size*0.12:.1f} L {x+aw+1.5:.1f} {ay:.1f} L {x+aw-font_size*0.16:.1f} {ay+font_size*0.12:.1f}"/></g>'
    )


# ---------------------------------------------------------------------------
# v6.0 CairoSVG-Safe Math Labels & Decay/Kinematic Geometry Helpers
# ---------------------------------------------------------------------------
_UNI_SUB = str.maketrans("0123456789+-=()aeoxhklmnpst", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜ")
_UNI_SUP = str.maketrans("0123456789+-=()in", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁱⁿ")


def math_label_svg(x: float, y: float, text: str, font_size: float = 22.0, color: str = "#111111",
                   align: str = "middle", weight: str = "normal", style: str = "normal",
                   rotate: float = 0.0) -> str:
    """CairoSVG-safe math label: converts _sub/^sup to Unicode when possible (avoids CairoSVG <tspan dy>
    detachment in text-anchor='middle'/'end' or rotated text), escaping XML <>& cleanly."""
    import re as _re
    def _rep(m):
        tok = m.group(0)
        body = tok[2:-1] if tok[1] == "{" else tok[1:]
        if tok.startswith("_"):
            tr = body.translate(_UNI_SUB)
            return tr
        tr = body.translate(_UNI_SUP)
        return tr
    rendered = _re.sub(r"(_\{[^}]+\}|\^\{[^}]+\}|_[0-9a-zA-Z\+\-⊥∥ℙΛ]|\^[0-9a-zA-Z\+\-\*])", _rep, text)
    safe = rendered.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    tf = f' transform="rotate({rotate:.1f} {x:.1f} {y:.1f})"' if abs(rotate) > 0.1 else ""
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{align}" '
        f'font-family="DejaVu Sans, Cambria Math, Georgia, serif" font-size="{font_size:.1f}" '
        f'font-weight="{weight}" font-style="{style}" fill="{color}"{tf}>{safe}</text>'
    )


def angle_arc_svg(cx: float, cy: float, r: float, deg0: float, deg1: float,
                  color: str = "#334155", width: float = 2.0) -> str:
    """Clean circular angle arc from deg0 to deg1 (standard screen-deg, clockwise from +x)."""
    a0, a1 = math.radians(deg0), math.radians(deg1)
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    sweep = 1 if deg1 >= deg0 else 0
    large = 1 if abs(deg1 - deg0) > 180.0 else 0
    return f'<path d="M {x0:.1f} {y0:.1f} A {r:.1f} {r:.1f} 0 {large} {sweep} {x1:.1f} {y1:.1f}" fill="none" stroke="{color}" stroke-width="{width:.1f}"/>'


def right_angle_marker_svg(vx: float, vy: float, ux: float, uy: float, wx: float, wy: float,
                           size: float = 14.0, color: str = "#334155", width: float = 1.6) -> str:
    """Orthogonality square marker at vertex (vx, vy) spanned by unit vectors u and w."""
    p1 = (vx + ux * size, vy + uy * size)
    p2 = (vx + (ux + wx) * size, vy + (uy + wy) * size)
    p3 = (vx + wx * size, vy + wy * size)
    return f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="none" stroke="{color}" stroke-width="{width:.1f}"/>'


# ---------------------------------------------------------------------------
# v6.2 Feynman / Kinematic & CairoSVG-Safe Halo Helpers (Epoch v19 Mined)
# ---------------------------------------------------------------------------
def mid_arrow_line_svg(x0: float, y0: float, x1: float, y1: float, color: str = "#1e293b",
                       width: float = 2.4, head: float = 11.0, frac: float = 0.52, dash: str = "") -> str:
    """Feynman fermion/momentum propagator line with centered inline directional arrowhead."""
    dx, dy = x1 - x0, y1 - y0
    L = max(1e-3, math.hypot(dx, dy))
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    mx, my = x0 + dx * frac, y0 + dy * frac
    da = f' stroke-dasharray="{dash}"' if dash else ""
    h1x, h1y = mx - head * ux + head * 0.45 * px, my - head * uy + head * 0.45 * py
    h2x, h2y = mx - head * ux - head * 0.45 * px, my - head * uy - head * 0.45 * py
    return (
        f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{width:.1f}" stroke-linecap="round"{da}/>\n'
        f'<polygon points="{mx+head*0.25*ux:.1f},{my+head*0.25*uy:.1f} {h1x:.1f},{h1y:.1f} {h2x:.1f},{h2y:.1f}" fill="{color}"/>'
    )


def dotted_arrow_svg(x0: float, y0: float, x1: float, y1: float, color: str = "#475569",
                     width: float = 2.0, head: float = 9.0, dash: str = "4,4") -> str:
    """Dotted/dashed position-vector or auxiliary trajectory arrow with crisp solid arrowhead."""
    dx, dy = x1 - x0, y1 - y0
    L = max(1e-3, math.hypot(dx, dy))
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    sx1, sy1 = x1 - head * 0.7 * ux, y1 - head * 0.7 * uy
    h1x, h1y = x1 - head * ux + head * 0.44 * px, y1 - head * uy + head * 0.44 * py
    h2x, h2y = x1 - head * ux - head * 0.44 * px, y1 - head * uy - head * 0.44 * py
    return (
        f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{sx1:.1f}" y2="{sy1:.1f}" stroke="{color}" stroke-width="{width:.1f}" stroke-dasharray="{dash}" stroke-linecap="round"/>\n'
        f'<polygon points="{x1:.1f},{y1:.1f} {h1x:.1f},{h1y:.1f} {h2x:.1f},{h2y:.1f}" fill="{color}"/>'
    )


def overbar_svg(x: float, y: float, font_size: float = 22.0, color: str = "#111111") -> str:
    """Crisp native SVG overbar (\\bar{B}, \\bar{q}) above symbol center (x, y) — zero combining-macron drift."""
    ay = y - font_size * 0.84
    hw = font_size * 0.34
    sw = max(1.6, font_size * 0.07)
    return f'<line x1="{x-hw:.1f}" y1="{ay:.1f}" x2="{x+hw:.1f}" y2="{ay:.1f}" stroke="{color}" stroke-width="{sw:.1f}" stroke-linecap="round"/>'


def halo_text_svg(x: float, y: float, text: str, font_size: float = 20.0, color: str = "#111111",
                  align: str = "middle", weight: str = "normal", style: str = "normal",
                  halo_width: float = 4.5) -> str:
    """Two-pass CairoSVG-safe halo text (background white stroke + foreground crisp fill; avoids CSS paint-order bug)."""
    safe = str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    base = f'x="{x:.1f}" y="{y:.1f}" text-anchor="{align}" font-family="DejaVu Sans, Cambria Math, Georgia, serif" font-size="{font_size:.1f}" font-weight="{weight}" font-style="{style}"'
    return (
        f'<text {base} stroke="#ffffff" stroke-width="{halo_width:.1f}" stroke-linejoin="round" fill="none">{safe}</text>\n'
        f'<text {base} stroke="none" fill="{color}">{safe}</text>'
    )


def two_circle_lens_svg(cx: float, cy: float, r: float = 110.0, sep: float = 90.0,
                        fill_disk: str = "#e2e8f0", fill_lens: str = "#93c5fd",
                        stroke: str = "#1e293b", stroke_width: float = 2.2) -> str:
    """v6.3 (Rule P40): Analytical two-translated-disk nuclear overlap with exact lens intersection."""
    x1, x2 = cx - sep * 0.5, cx + sep * 0.5
    if sep >= 2.0 * r:
        return (
            f'<circle cx="{x1:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill_disk}" fill-opacity="0.45" stroke="{stroke}" stroke-width="{stroke_width:.1f}"/>\n'
            f'<circle cx="{x2:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill_disk}" fill-opacity="0.45" stroke="{stroke}" stroke-width="{stroke_width:.1f}"/>'
        )
    dy = math.sqrt(max(0.0, r * r - (sep * 0.5) ** 2))
    yt, yb = cy - dy, cy + dy
    lens_d = f"M {cx:.1f} {yt:.1f} A {r:.1f} {r:.1f} 0 0 1 {cx:.1f} {yb:.1f} A {r:.1f} {r:.1f} 0 0 1 {cx:.1f} {yt:.1f} Z"
    return (
        f'<g class="nuclear-overlap-lens">\n'
        f'  <circle cx="{x1:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill_disk}" fill-opacity="0.35" stroke="{stroke}" stroke-width="{stroke_width:.1f}"/>\n'
        f'  <circle cx="{x2:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill_disk}" fill-opacity="0.35" stroke="{stroke}" stroke-width="{stroke_width:.1f}"/>\n'
        f'  <path d="{lens_d}" fill="{fill_lens}" fill-opacity="0.55" stroke="{stroke}" stroke-width="{stroke_width*0.9:.1f}"/>\n'
        f'</g>'
    )


def bezier_arrow_svg(x0: float, y0: float, cx: float, cy: float, x1: float, y1: float,
                     color: str = "#1e293b", width: float = 2.2, head: float = 10.0, dash: str = "") -> str:
    """v6.4: Quadratic Bezier curve with analytical tangent <polygon> arrowhead (CairoSVG-safe, zero <marker> bugs)."""
    dx, dy = x1 - cx, y1 - cy
    L = max(1e-3, math.hypot(dx, dy))
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    da = f' stroke-dasharray="{dash}"' if dash else ""
    h1x, h1y = x1 - head * ux + head * 0.44 * px, y1 - head * uy + head * 0.44 * py
    h2x, h2y = x1 - head * ux - head * 0.44 * px, y1 - head * uy - head * 0.44 * py
    return (
        f'<path d="M {x0:.1f} {y0:.1f} Q {cx:.1f} {cy:.1f} {x1 - ux*head*0.5:.1f} {y1 - uy*head*0.5:.1f}" '
        f'fill="none" stroke="{color}" stroke-width="{width:.1f}" stroke-linecap="round"{da}/>\n'
        f'<polygon points="{x1:.1f},{y1:.1f} {h1x:.1f},{h1y:.1f} {h2x:.1f},{h2y:.1f}" fill="{color}"/>'
    )
