"""dynamic_gate.py — Layer-2 Per-Figure Dynamic Physics Contracts (D1..Dk) for HEP-Nature-Figure V6.0.2.

Architecture (Two-Layer Test-Driven Scientific Visualization):
  - Layer 1 (Static Kernel): P1-P25 in physics_gate.py (immutable universal HEP invariants; never waived).
  - Layer 2 (Dynamic Contracts): D1-Dk synthesized per figure before rendering, presented in the
    Pre-Render Spec for author sign-off, and executed deterministically against 3D world geometry
    and 2D projected label bounding boxes before final delivery.

Pure Python (math/json only) so it runs identically inside Blender Python and system Python.
"""
import json
import math
import sys


def _v3(v):
    return (float(v[0]), float(v[1]), float(v[2]))


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _norm(a):
    return math.sqrt(_dot(a, a))


def _unit(a):
    n = _norm(a)
    if n < 1e-12:
        return (0.0, 0.0, 0.0)
    return (a[0] / n, a[1] / n, a[2] / n)


def _angle_deg(a, b):
    ua, ub = _unit(_v3(a)), _unit(_v3(b))
    c = max(-1.0, min(1.0, _dot(ua, ub)))
    return math.degrees(math.acos(c))


class DynamicContract:
    """Container for per-figure dynamic physics & geometry gates (D1..Dk)."""

    def __init__(self, figure_id: str, author_confirmed: bool = False):
        self.figure_id = figure_id
        self.author_confirmed = author_confirmed
        self.results = []

    def _record(self, gate_id, name, description, passed, measured, threshold, severity="HARD"):
        entry = {
            "id": gate_id,
            "layer": "dynamic",
            "name": name,
            "description": description,
            "passed": bool(passed),
            "measured": measured,
            "threshold": threshold,
            "severity": severity,
        }
        self.results.append(entry)
        return entry

    def check_coplanar(self, gate_id, name, vec, plane_normal, tol=1e-4, description=None):
        """Verify vector lies strictly inside a plane: |u . n_plane| <= tol."""
        u = _unit(_v3(vec))
        n = _unit(_v3(plane_normal))
        val = abs(_dot(u, n))
        desc = description or f"Vector coplanar with reference plane (|u.n| <= {tol})"
        return self._record(gate_id, name, desc, val <= tol, round(val, 6), f"<= {tol}")

    def check_perpendicular(self, gate_id, name, v1, v2, tol_deg=1.5, description=None):
        """Verify two 3D axes/vectors are perpendicular within tol_deg."""
        ang = _angle_deg(v1, v2)
        err = abs(ang - 90.0)
        desc = description or f"Axes perpendicular (|angle - 90°| <= {tol_deg}°)"
        return self._record(gate_id, name, desc, err <= tol_deg, f"{ang:.2f}°", f"90° ± {tol_deg}°")

    def check_parallel(self, gate_id, name, v1, v2, mode="parallel", tol_deg=2.0, description=None):
        """Verify two vectors are parallel (0°), antiparallel (180°), or collinear (either)."""
        ang = _angle_deg(v1, v2)
        if mode == "parallel":
            ok = ang <= tol_deg
            thr = f"<= {tol_deg}°"
        elif mode == "antiparallel":
            ok = abs(ang - 180.0) <= tol_deg
            thr = f"180° ± {tol_deg}°"
        else:
            ok = (ang <= tol_deg) or (abs(ang - 180.0) <= tol_deg)
            thr = f"0° or 180° ± {tol_deg}°"
        desc = description or f"Vectors {mode} ({thr})"
        return self._record(gate_id, name, desc, ok, f"{ang:.2f}°", thr)

    def check_point_side_separation(self, gate_id, name, p1, p2, plane_point, plane_normal, description=None):
        """Verify two 3D objects sit on strictly opposite sides of a plane (e.g., colliding nucleons)."""
        n = _unit(_v3(plane_normal))
        d1 = _dot(_sub(_v3(p1), _v3(plane_point)), n)
        d2 = _dot(_sub(_v3(p2), _v3(plane_point)), n)
        ok = (d1 * d2) < -1e-6
        desc = description or "Objects located on strictly opposite sides of plane"
        return self._record(gate_id, name, desc, ok, f"d1={d1:.3f}, d2={d2:.3f}", "d1*d2 < 0")

    def check_sector_partition(self, gate_id, name, sectors_deg, expected_total=360.0, tol=0.5, description=None):
        """Verify azimuthal sectors [(deg0, deg1), ...] cover expected_total with zero overlap/gaps."""
        spans = [float(b) - float(a) for a, b in sectors_deg]
        total = sum(spans)
        positive = all(s > 0 for s in spans)
        # Check pairwise interior overlap after sorting modulo 360
        intervals = sorted([(a % 360.0, (a % 360.0) + (b - a)) for a, b in sectors_deg])
        overlap = False
        for i in range(len(intervals) - 1):
            if intervals[i][1] - intervals[i + 1][0] > tol:
                overlap = True
        ok = positive and (not overlap) and (abs(total - expected_total) <= tol)
        desc = description or f"Azimuthal sectors partition {expected_total}° cleanly without overlap"
        return self._record(
            gate_id, name, desc, ok,
            f"sum={total:.2f}°, overlap={overlap}", f"sum={expected_total}°±{tol}°, overlap=False"
        )

    def check_arc_matches_label(self, gate_id, name, deg0, deg1, label_deg, tol=0.5, description=None):
        """Verify a drawn angle arc [deg0, deg1] matches its printed degree label."""
        span = abs(float(deg1) - float(deg0))
        err = abs(span - float(label_deg))
        desc = description or f"Drawn angle arc matches printed label {label_deg}°"
        return self._record(gate_id, name, desc, err <= tol, f"arc={span:.2f}° vs label={label_deg}°", f"err <= {tol}°")

    def check_clearance(self, gate_id, name, spheres, min_gap=0.0, description=None):
        """Verify zero 3D interpenetration among spheres [(label, (x,y,z), radius), ...]."""
        worst_gap = float("inf")
        worst_pair = "none"
        for i in range(len(spheres)):
            l1, p1, r1 = spheres[i]
            for j in range(i + 1, len(spheres)):
                l2, p2, r2 = spheres[j]
                gap = _norm(_sub(_v3(p1), _v3(p2))) - (float(r1) + float(r2))
                if gap < worst_gap:
                    worst_gap = gap
                    worst_pair = f"{l1}-{l2}"
        ok = worst_gap >= min_gap
        desc = description or f"3D object clearance >= {min_gap}"
        return self._record(gate_id, name, desc, ok, f"min_gap={worst_gap:.3f} ({worst_pair})", f">= {min_gap}")

    def check_arrow_target_alignment(self, gate_id, name, origin, tip, target_center, max_angle_deg=5.0, description=None):
        """Verify a vector arrow (origin -> tip) points accurately toward target_center."""
        v_arr = _sub(_v3(tip), _v3(origin))
        v_tgt = _sub(_v3(target_center), _v3(origin))
        ang = _angle_deg(v_arr, v_tgt)
        desc = description or f"Arrow points at target center (<= {max_angle_deg}°)"
        return self._record(gate_id, name, desc, ang <= max_angle_deg, f"{ang:.2f}°", f"<= {max_angle_deg}°")

    def check_bbox_canvas_and_overlap(self, gate_id, name, bboxes, canvas_w, canvas_h, margin=10.0, description=None):
        """Verify 2D label/legend bboxes [(label, x0, y0, x1, y1), ...] are inside canvas and non-overlapping."""
        clipped = []
        overlaps = []
        for lbl, x0, y0, x1, y1 in bboxes:
            if x0 < margin or y0 < margin or x1 > (canvas_w - margin) or y1 > (canvas_h - margin):
                clipped.append(lbl)
        for i in range(len(bboxes)):
            l1, ax0, ay0, ax1, ay1 = bboxes[i]
            for j in range(i + 1, len(bboxes)):
                l2, bx0, by0, bx1, by1 = bboxes[j]
                ix = min(ax1, bx1) - max(ax0, bx0)
                iy = min(ay1, by1) - max(ay0, by0)
                if ix > 1.0 and iy > 1.0:
                    overlaps.append(f"{l1}&{l2}")
        ok = (len(clipped) == 0) and (len(overlaps) == 0)
        desc = description or "All 2D labels/legends inside canvas margin with zero pairwise overlap"
        return self._record(
            gate_id, name, desc, ok,
            f"clipped={clipped}, overlaps={overlaps}", "clipped=[], overlaps=[]"
        )

    def check_custom(self, gate_id, name, description, measured, threshold, passed, severity="HARD"):
        """Arbitrary domain-specific numerical check requiring explicit measured + threshold (anti-tautology)."""
        if measured is None or threshold is None:
            raise ValueError("Dynamic custom gate must provide non-empty measured and threshold values.")
        return self._record(gate_id, name, description, bool(passed), measured, threshold, severity=severity)

    def format_spec_table(self) -> str:
        """Render D1..Dk as a concise Markdown table for Pre-Render Spec sign-off."""
        lines = ["| Gate | Check | Measured | Threshold | Status |", "|---|---|---|---|---|"]
        for r in self.results:
            st = "PASS" if r["passed"] else "FAIL"
            lines.append(f"| `{r['id']}` | {r['name']} | `{r['measured']}` | `{r['threshold']}` | **{st}** |")
        return "\n".join(lines)

    def certify(self, static_report=None, out_json=None):
        """Merge Layer-1 Static (P1-P25) + Layer-2 Dynamic (D1-Dk) into a fail-closed certification."""
        static_list = list(static_report or [])
        static_fail = [r for r in static_list if not r.get("passed", r.get("ok", True))]
        dyn_fail = [r for r in self.results if (not r["passed"]) and r["severity"] == "HARD"]
        tier = "COMPLETE" if (not static_fail and not dyn_fail) else "ABSTAIN"
        payload = {
            "figure_id": self.figure_id,
            "engine_version": "V6.0.2",
            "author_confirmed": self.author_confirmed,
            "tier": tier,
            "static_summary": {"total": len(static_list), "failed": len(static_fail)},
            "dynamic_summary": {"total": len(self.results), "failed": len(dyn_fail)},
            "static_gates": static_list,
            "dynamic_gates": self.results,
        }
        if out_json:
            with open(out_json, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2, ensure_ascii=False)
        return payload


def _selftest():
    # 1. Positive suite (valid Toward/Transverse/Away + valid Lambda/anti-Lambda)
    pos = DynamicContract("selftest_positive", author_confirmed=True)
    pos.check_perpendicular("D1", "Beam perp transverse plane", (0, 0, 1), (1, 0, 0))
    pos.check_point_side_separation("D1b", "Nucleons opposite sides", (0, 0, 2.2), (0, 0, -2.2), (0, 0, 0), (0, 0, 1))
    pos.check_sector_partition("D2", "360 deg UE partition", [(-60, 60), (60, 120), (120, 240), (240, 300)])
    pos.check_arc_matches_label("D2b", "60 deg arc", -60, 0, 60)
    pos.check_parallel("D3", "Back-to-back jets", (1, 0, 0), (-1, 0, 0), mode="antiparallel")
    pos.check_coplanar("D4", "Lambda in production plane", (0.839, 0.287, 0.462), (0.0, 0.85, -0.527), tol=1e-2)
    pos.check_clearance("D5", "No nucleon-hadron clash", [("nuc", (0, 0, 2.2), 0.5), ("pi", (1.2, 0.4, 0.1), 0.15)])
    pos.check_arrow_target_alignment("D6", "q1 aimed at proton", (0, 0, 0), (-1.1, 0, 0.4), (-1.5, 0, 0.545))
    pos.check_bbox_canvas_and_overlap("D7", "Zero label overlap/clip", [("Toward", 100, 100, 260, 145), ("Away", 400, 100, 520, 145)], 1800, 1200)
    cert_pos = pos.certify()
    assert cert_pos["tier"] == "COMPLETE", f"Expected COMPLETE, got {cert_pos}"

    # 2. Negative trap suite (reproducing real baseline failures!)
    traps = []
    # Trap A: Gemini Image in-plane beam (beam parallel to transverse plane, NOT perpendicular!)
    t1 = DynamicContract("trap_gemini_beam")
    t1.check_perpendicular("D1", "Beam perp plane", (1, 0, 0), (1, 0, 0))
    traps.append(("Trap-A Gemini in-plane beam", t1.certify()["tier"] == "ABSTAIN"))

    # Trap B: Gemini Image 90°/crossed-arc sectors
    t2 = DynamicContract("trap_gemini_arc")
    t2.check_arc_matches_label("D2b", "120 deg arc drawn as 90 deg", 0, 90, 120)
    traps.append(("Trap-B Gemini 90° vs 120° arc", t2.certify()["tier"] == "ABSTAIN"))

    # Trap C: Vanilla LLM clipped legend & overlapping Transverse labels
    t3 = DynamicContract("trap_vanilla_clip_overlap")
    t3.check_bbox_canvas_and_overlap(
        "D6", "Clipped & overlapping labels",
        [("Underlying-Event Had", 1500, 820, 1615, 895), ("Transverse", 100, 700, 280, 740), ("Soft UE", 120, 725, 300, 760)],
        1600, 900,
    )
    traps.append(("Trap-C Vanilla LLM clip/overlap", t3.certify()["tier"] == "ABSTAIN"))

    # Trap D: Non-coplanar Lambda momentum escaping production plane
    t4 = DynamicContract("trap_non_coplanar")
    t4.check_coplanar("D4", "Out-of-plane hyperon", (0.5, 0.7, 0.5), (0.0, 1.0, 0.0), tol=1e-3)
    traps.append(("Trap-D Non-coplanar hyperon", t4.certify()["tier"] == "ABSTAIN"))

    # Trap E: Overlapping 3D spheres
    t5 = DynamicContract("trap_3d_clash")
    t5.check_clearance("D5", "Clashing spheres", [("A", (0, 0, 0), 0.6), ("B", (0.8, 0, 0), 0.5)])
    traps.append(("Trap-E 3D mesh interpenetration", t5.certify()["tier"] == "ABSTAIN"))

    # Trap F: Nucleons on same side of transverse plane
    t6 = DynamicContract("trap_same_side")
    t6.check_point_side_separation("D1b", "Same-side nucleons", (0, 0, 1.5), (0, 0, 2.5), (0, 0, 0), (0, 0, 1))
    traps.append(("Trap-F Same-side nucleons", t6.certify()["tier"] == "ABSTAIN"))

    assert all(ok for _, ok in traps), f"Negative trap failed: {traps}"
    print(f"dynamic_gate.py --selftest PASS: {len(pos.results)} positive checks + {len(traps)}/{len(traps)} negative traps caught!")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        _selftest()
    else:
        print("Usage: python dynamic_gate.py --selftest")
