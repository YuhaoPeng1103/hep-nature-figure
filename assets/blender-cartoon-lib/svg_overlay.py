"""
svg_overlay.py —— Hybrid Blender-3D + Native-SVG Typography & Inset Compositor (v1.0)
=====================================================================================
Takes a transparent Blender Cycles RGBA render + camera-projected 3D->2D anchor JSON,
composites over pure #FFFFFF white, and overlays crisp, publication-grade native SVG
<text> (with automatic math _sub/^sup formatting, serif italics, halos, leaders,
curved textPaths, and minimalist B&W 2D geometric insets). Exports BOTH:
  - <stem>.svg  (editable hybrid SVG with named semantic <g> layers)
  - <stem>.png  (high-resolution composited raster via CairoSVG)
"""
import base64
import io
import json
import os
import re
from xml.sax.saxutils import escape

import cairosvg
from PIL import Image


def _format_rich_text(text: str, font_size: float) -> str:
    """Convert simple math markup (_{sub}, ^{sup}, _x, ^x, including Unicode ⊥∥ℙΛ & Greek) into SVG <tspan>."""
    tokens = re.split(r"(_\{[^}]+\}|\^\{[^}]+\}|_[*\w\+\-⊥∥ℙΛ]|\^[*\w\+\-⊥∥ℙΛ])", text)
    out = []
    sub_fs = font_size * 0.68
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("_{") and tok.endswith("}"):
            out.append(f'<tspan dy="{font_size*0.24:.1f}" font-size="{sub_fs:.1f}">{escape(tok[2:-1])}</tspan><tspan dy="{-font_size*0.24:.1f}">&#8203;</tspan>')
        elif tok.startswith("^{") and tok.endswith("}"):
            out.append(f'<tspan dy="{-font_size*0.32:.1f}" font-size="{sub_fs:.1f}">{escape(tok[2:-1])}</tspan><tspan dy="{font_size*0.32:.1f}">&#8203;</tspan>')
        elif tok.startswith("_") and len(tok) == 2:
            out.append(f'<tspan dy="{font_size*0.24:.1f}" font-size="{sub_fs:.1f}">{escape(tok[1])}</tspan><tspan dy="{-font_size*0.24:.1f}">&#8203;</tspan>')
        elif tok.startswith("^") and len(tok) == 2:
            out.append(f'<tspan dy="{-font_size*0.32:.1f}" font-size="{sub_fs:.1f}">{escape(tok[1])}</tspan><tspan dy="{font_size*0.32:.1f}">&#8203;</tspan>')
        else:
            out.append(escape(tok))
    return "".join(out)


def collision_overlap_inset_svg(cx: float, cy: float, r: float = 92.0, sep: float = 96.0) -> str:
    """Minimalist pure B&W 2D impact-parameter inset (-b/2, b/2, x, y axes) matching PRL/Nature style."""
    x1, x2 = cx - sep * 0.5, cx + sep * 0.5
    ax_x0, ax_x1 = cx - r - sep * 0.5 - 38, cx + r + sep * 0.5 + 48
    ax_y0, ax_y1 = cy - r - 40, cy + r + 52
    return f'''  <g id="inset_impact_parameter" stroke="#111111" fill="none" stroke-linecap="round">
    <defs>
      <marker id="bw_arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#111111"/>
      </marker>
    </defs>
    <circle cx="{x1:.1f}" cy="{cy:.1f}" r="{r:.1f}" stroke-width="3.2"/>
    <circle cx="{x2:.1f}" cy="{cy:.1f}" r="{r:.1f}" stroke-width="3.2"/>
    <line x1="{ax_x0:.1f}" y1="{cy:.1f}" x2="{ax_x1:.1f}" y2="{cy:.1f}" stroke-width="2.2" marker-end="url(#bw_arr)"/>
    <line x1="{cx:.1f}" y1="{ax_y0:.1f}" x2="{cx:.1f}" y2="{ax_y1:.1f}" stroke-width="2.2" marker-end="url(#bw_arr)"/>
    <line x1="{x1:.1f}" y1="{cy-9:.1f}" x2="{x1:.1f}" y2="{cy+9:.1f}" stroke-width="2.6"/>
    <line x1="{x2:.1f}" y1="{cy-9:.1f}" x2="{x2:.1f}" y2="{cy+9:.1f}" stroke-width="2.6"/>
    <text x="{x1-20:.1f}" y="{cy+44:.1f}" text-anchor="middle" font-family="DejaVu Sans, Cambria Math, Georgia, serif" font-size="26" font-style="italic" fill="#111111" stroke="none">−b/2</text>
    <text x="{x2+20:.1f}" y="{cy+44:.1f}" text-anchor="middle" font-family="DejaVu Sans, Cambria Math, Georgia, serif" font-size="26" font-style="italic" fill="#111111" stroke="none">b/2</text>
    <text x="{ax_x1-6:.1f}" y="{cy+38:.1f}" text-anchor="middle" font-family="Cambria Math, Georgia, serif" font-size="36" fill="#111111" stroke="none">x</text>
    <text x="{cx-30:.1f}" y="{ax_y1-4:.1f}" text-anchor="middle" font-family="Cambria Math, Georgia, serif" font-size="36" fill="#111111" stroke="none">y</text>
  </g>'''


def build_hybrid_svg_and_png(
    raw_rgba_png: str,
    anchors_json: str,
    out_svg: str,
    out_png: str,
    labels: list,
    leaders: list = None,
    curved_labels: list = None,
    extra_svg_fragments: list = None,
):
    """Composite transparent Blender PNG on white + project native SVG annotations."""
    im = Image.open(raw_rgba_png).convert("RGBA")
    W, H = im.size
    white_bg = Image.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 255)), im).convert("RGB")
    buf = io.BytesIO()
    white_bg.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")

    anchors = {}
    if anchors_json and os.path.exists(anchors_json):
        with open(anchors_json, "r", encoding="utf-8") as f:
            anchors = json.load(f)

    def _resolve(pt):
        if isinstance(pt, str):
            return anchors[pt]
        return pt

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f'  <rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'  <g id="layer_3d_blender_render">',
        f'    <image x="0" y="0" width="{W}" height="{H}" href="data:image/png;base64,{b64}"/>',
        f'  </g>',
    ]

    if extra_svg_fragments:
        parts.extend(extra_svg_fragments)

    # Leader lines (Nature editorial callout style: crisp hairline + subtle anchor dot at target end)
    if leaders:
        parts.append('  <g id="layer_leaders" fill="none" stroke-linecap="round">')
        for ld in leaders:
            p0 = _resolve(ld["from"])
            p1 = _resolve(ld["to"])
            dx0, dy0 = ld.get("dfrom", (0, 0))
            dx1, dy1 = ld.get("dto", (0, 0))
            col = ld.get("color", "#334155")
            sw = ld.get("width", 2.0)
            dash = f' stroke-dasharray="{ld["dash"]}"' if ld.get("dash") else ""
            x0, y0 = p0[0] + dx0, p0[1] + dy0
            x1, y1 = p1[0] + dx1, p1[1] + dy1
            parts.append(
                f'    <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="{sw}"{dash}/>'
            )
            if ld.get("dot", True):
                parts.append(f'    <circle cx="{x1:.1f}" cy="{y1:.1f}" r="{max(3.2, sw*1.8):.1f}" fill="{col}" stroke="#ffffff" stroke-width="1.4"/>')
        parts.append('  </g>')

    # Curved labels along paths
    if curved_labels:
        parts.append('  <g id="layer_curved_labels">')
        parts.append('    <defs>')
        for i, cl in enumerate(curved_labels):
            p0 = _resolve(cl["p0"])
            pc = _resolve(cl["pc"])
            p1 = _resolve(cl["p1"])
            parts.append(
                f'      <path id="cpath_{i}" d="M {p0[0]:.1f} {p0[1]:.1f} Q {pc[0]:.1f} {pc[1]:.1f} {p1[0]:.1f} {p1[1]:.1f}"/>'
            )
        parts.append('    </defs>')
        for i, cl in enumerate(curved_labels):
            fs = cl.get("size", 40)
            col = cl.get("color", "#2b1ab5")
            ff = cl.get("font", "Cambria Math, Georgia, serif")
            fw = cl.get("weight", "normal")
            parts.append(
                f'    <text font-family="{ff}" font-size="{fs}" font-weight="{fw}" fill="{col}">'
                f'<textPath href="#cpath_{i}" startOffset="50%" text-anchor="middle">{_format_rich_text(cl["text"], fs)}</textPath></text>'
            )
        parts.append('  </g>')

    # Straight / tilted native SVG text labels (with optional \vec / \hat accents & auto overlap guard)
    placed_boxes = []
    parts.append('  <g id="layer_labels">')
    for lb in labels:
        pt = _resolve(lb["anchor"]) if "anchor" in lb else lb["pos"]
        x = pt[0] + lb.get("dx", 0)
        y = pt[1] + lb.get("dy", 0)
        fs = lb.get("size", 40)
        col = lb.get("color", "#111111")
        ff = lb.get("font", "DejaVu Sans, Cambria Math, Georgia, serif")
        if ff.strip().startswith("Arial"):
            ff = "DejaVu Sans, Cambria Math, Arial, sans-serif"
        fw = lb.get("weight", "normal")
        fst = lb.get("style", "normal")
        ta = lb.get("align", "middle")
        rot = lb.get("rotate", 0.0)
        halo = lb.get("halo", True)
        accent = lb.get("accent", None)  # "vec" (over-arrow) or "hat" (circumflex ^)

        # Estimate label bbox, clamp within canvas margin, and nudge vertically if overlapping
        raw_txt = lb["text"]
        clean_len = max(1, len(re.sub(r"[_^{}]", "", raw_txt)))
        est_w = clean_len * fs * 0.56
        est_h = fs * 1.05
        margin = lb.get("margin", 24.0)
        if lb.get("clamp_canvas", True):
            if ta == "middle":
                x = max(margin + est_w * 0.5, min(W - margin - est_w * 0.5, x))
            elif ta == "end":
                x = max(margin + est_w, min(W - margin, x))
            else:
                x = max(margin, min(W - margin - est_w, x))
            y = max(margin + est_h * 0.85, min(H - margin, y))
        x0 = x - est_w * (0.5 if ta == "middle" else (1.0 if ta == "end" else 0.0))
        if lb.get("auto_avoid", True) and abs(rot) < 1.0:
            for _ in range(4):
                box = (x0, y - est_h * 0.85, x0 + est_w, y + est_h * 0.25)
                hit = False
                for bx0, by0, bx1, by1 in placed_boxes:
                    if box[0] < bx1 and box[2] > bx0 and box[1] < by1 and box[3] > by0:
                        y += (est_h * 0.85) if (y >= (by0 + by1) * 0.5) else (-est_h * 0.85)
                        hit = True
                        break
                if not hit:
                    break
            y = max(margin + est_h * 0.85, min(H - margin, y))
            placed_boxes.append((x0, y - est_h * 0.85, x0 + est_w, y + est_h * 0.25))
        elif abs(rot) >= 1.0:
            # Record conservative AABB for rotated label so subsequent straight labels avoid it
            rad = abs(rot) * 3.14159265 / 180.0
            import math as _m
            rw = abs(est_w * _m.cos(rad)) + abs(est_h * _m.sin(rad))
            rh = abs(est_w * _m.sin(rad)) + abs(est_h * _m.cos(rad))
            placed_boxes.append((x - rw * 0.5, y - rh * 0.5, x + rw * 0.5, y + rh * 0.5))

        tf = f' transform="rotate({rot:.1f} {x:.1f} {y:.1f})"' if abs(rot) > 0.1 else ""
        rich = _format_rich_text(raw_txt, fs)
        if halo:
            # Dual-layer halo (100% CairoSVG + Inkscape + Illustrator compatible; avoids unsupported paint-order)
            parts.append(
                f'    <text x="{x:.1f}" y="{y:.1f}" text-anchor="{ta}" font-family="{ff}" '
                f'font-size="{fs}" font-weight="{fw}" font-style="{fst}" '
                f'stroke="#ffffff" stroke-width="{max(4.5, fs*0.18):.1f}" stroke-linejoin="round" '
                f'fill="none"{tf}>{rich}</text>'
            )
        parts.append(
            f'    <text x="{x:.1f}" y="{y:.1f}" text-anchor="{ta}" font-family="{ff}" '
            f'font-size="{fs}" font-weight="{fw}" font-style="{fst}" stroke="none" fill="{col}"{tf}>{rich}</text>'
        )
        # Native crisp vector arrow (\vec) or unit hat (\hat) over the leading symbol (zero font tofu!)
        if accent == "vec":
            ax_c = x - (est_w * 0.25 if clean_len > 1 else 0.0)
            ay = y - fs * 0.86
            aw = fs * 0.34
            sw = max(2.2, fs * 0.055)
            parts.append(
                f'    <g stroke="{col}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
                f'<line x1="{ax_c-aw:.1f}" y1="{ay:.1f}" x2="{ax_c+aw:.1f}" y2="{ay:.1f}"/>'
                f'<path d="M {ax_c+aw-fs*0.16:.1f} {ay-fs*0.12:.1f} L {ax_c+aw+2:.1f} {ay:.1f} L {ax_c+aw-fs*0.16:.1f} {ay+fs*0.12:.1f}"/></g>'
            )
        elif accent == "hat":
            ax_c = x - (est_w * 0.25 if clean_len > 1 else 0.0)
            ay = y - fs * 0.84
            aw = fs * 0.22
            sw = max(2.4, fs * 0.06)
            parts.append(
                f'    <path d="M {ax_c-aw:.1f} {ay+fs*0.10:.1f} L {ax_c:.1f} {ay-fs*0.10:.1f} L {ax_c+aw:.1f} {ay+fs*0.10:.1f}" '
                f'stroke="{col}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    parts.append('  </g>')
    parts.append('</svg>')

    svg_str = "\n".join(parts)
    os.makedirs(os.path.dirname(os.path.abspath(out_svg)), exist_ok=True)
    with open(out_svg, "w", encoding="utf-8") as f:
        f.write(svg_str)
    cairosvg.svg2png(bytestring=svg_str.encode("utf-8"), write_to=out_png, output_width=W, output_height=H)
    return out_svg, out_png
