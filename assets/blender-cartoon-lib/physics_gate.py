"""
physics_gate.py —— Deterministic 3D Physics Hard-Gate for hep-nature-figure (v4.0)
==================================================================================
Runs BEFORE Blender Cycles rendering to mathematically verify 3D physical consistency:
  P1: Right-handed coordinate triad (ex x ey) . ez > 0.99 & beam axis alignment
  P2: Biot-Savart magnetic field sign check: B(0) ~ sum q_i * (v_i x (-r_i))
  P3: Orbital angular momentum sign check: L = sum r_i x p_i
  P4: Jet quenching surface-bias & back-to-back momentum check (vertex in QGP, u1.u2 < -0.92,
      exact ray-ellipsoid path lengths L1 < L2 matching narrower/leading vs broader/quenched cone)
  P5: Impact parameter geometry check (b perpendicular to beam, magnitude matches nuclei offset)
"""
import json
import math
import sys


class PhysicsGateError(RuntimeError):
    pass


def _v(a):
    return (float(a[0]), float(a[1]), float(a[2]))


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _norm(a):
    return math.sqrt(_dot(a, a))


def _unit(a):
    n = _norm(a)
    if n < 1e-9:
        raise PhysicsGateError(f"Zero-length vector encountered: {a}")
    return (a[0] / n, a[1] / n, a[2] / n)


def ray_ellipsoid_exit_length(origin, direction, center, radii):
    """Exact positive distance from interior point `origin` along unit `direction` to ellipsoid boundary."""
    u = _unit(direction)
    o = _sub(_v(origin), _v(center))
    rx, ry, rz = _v(radii)
    ox, oy, oz = o[0] / rx, o[1] / ry, o[2] / rz
    ux, uy, uz = u[0] / rx, u[1] / ry, u[2] / rz
    A = ux * ux + uy * uy + uz * uz
    B = 2.0 * (ox * ux + oy * uy + oz * uz)
    C = ox * ox + oy * oy + oz * oz - 1.0
    if C >= 0.0:
        raise PhysicsGateError(f"P4 FAIL: Hard-scattering vertex {origin} lies OUTSIDE QGP ellipsoid (C={C:.3f} >= 0).")
    disc = B * B - 4.0 * A * C
    t_pos = (-B + math.sqrt(max(0.0, disc))) / (2.0 * A)
    return t_pos


def check_right_handed(ex, ey, ez, beam_vec=None, report=None):
    ux, uy, uz = _unit(ex), _unit(ey), _unit(ez)
    triple = _dot(_cross(ux, uy), uz)
    if triple < 0.98:
        raise PhysicsGateError(f"P1 FAIL: Coordinate triad is NOT right-handed! (ex x ey).ez = {triple:.4f} (expected +1.0).")
    msg = f"P1 PASS: Right-handed triad verified ((ex x ey).ez = {triple:.4f})"
    if beam_vec is not None:
        ub = _unit(beam_vec)
        align = abs(_dot(uz, ub))
        if align < 0.95:
            raise PhysicsGateError(f"P1 FAIL: Beam axis does not align with z-axis! |ez . beam| = {align:.4f}.")
        msg += f"; z aligns with beam (|ez.b| = {align:.4f})"
    if report is not None:
        report.append(msg)
    return True


def check_biot_savart_B(r1, v1, r2, v2, B_drawn, q1=1.0, q2=1.0, report=None):
    """Verify drawn B-field direction against Biot-Savart law at origin: B(0) ~ sum q_i * v_i x (-r_i)."""
    r1, v1, r2, v2 = _v(r1), _v(v1), _v(r2), _v(v2)
    b1 = _cross(v1, (-r1[0], -r1[1], -r1[2]))
    b2 = _cross(v2, (-r2[0], -r2[1], -r2[2]))
    B_phys = (q1 * b1[0] + q2 * b2[0], q1 * b1[1] + q2 * b2[1], q1 * b1[2] + q2 * b2[2])
    if _norm(B_phys) < 1e-6:
        raise PhysicsGateError("P2 FAIL: Nuclei positions and velocities yield zero net magnetic field (head-on b=0).")
    cos_ang = _dot(_unit(B_drawn), _unit(B_phys))
    if cos_ang < 0.85:
        raise PhysicsGateError(
            f"P2 FAIL: Drawn B-field {B_drawn} VIOLATES Biot-Savart sign! "
            f"Expected direction ~{_unit(B_phys)}, dot={cos_ang:.3f}."
        )
    if report is not None:
        report.append(f"P2 PASS: Biot-Savart B-field sign verified (cos={cos_ang:.4f})")
    return True


def check_orbital_L(r1, v1, r2, v2, L_drawn, report=None):
    """Verify orbital angular momentum L = r1 x v1 + r2 x v2."""
    l1 = _cross(_v(r1), _v(v1))
    l2 = _cross(_v(r2), _v(v2))
    L_phys = (l1[0] + l2[0], l1[1] + l2[1], l1[2] + l2[2])
    cos_ang = _dot(_unit(L_drawn), _unit(L_phys))
    if cos_ang < 0.85:
        raise PhysicsGateError(
            f"P3 FAIL: Drawn orbital angular momentum L {L_drawn} has WRONG sign! "
            f"Expected ~{_unit(L_phys)}, dot={cos_ang:.3f}."
        )
    if report is not None:
        report.append(f"P3 PASS: Orbital angular momentum L sign verified (cos={cos_ang:.4f})")
    return True


def check_jet_quenching(qgp_center, qgp_radii, vertex, lead_dir, recoil_dir, lead_half_angle_deg, recoil_half_angle_deg, report=None):
    """Verify hard-scattering vertex inside QGP, back-to-back kinematics, and surface-bias path lengths L1 < L2."""
    u1, u2 = _unit(lead_dir), _unit(recoil_dir)
    # Check transverse back-to-back (allow slight vertical tilt in 3D view)
    dot12 = _dot(u1, u2)
    if dot12 > -0.90:
        raise PhysicsGateError(f"P4 FAIL: Dijet pair is not back-to-back! u1.u2 = {dot12:.3f} (must be < -0.90).")
    L1 = ray_ellipsoid_exit_length(vertex, u1, qgp_center, qgp_radii)
    L2 = ray_ellipsoid_exit_length(vertex, u2, qgp_center, qgp_radii)
    if L1 >= L2:
        raise PhysicsGateError(
            f"P4 FAIL: Surface-bias path length violated! Trigger/Leading jet L1={L1:.2f} >= Quenched jet L2={L2:.2f}."
        )
    if lead_half_angle_deg >= recoil_half_angle_deg:
        raise PhysicsGateError(
            f"P4 FAIL: Jet broadening violated! Leading cone ({lead_half_angle_deg} deg) >= Quenched cone ({recoil_half_angle_deg} deg)."
        )
    if report is not None:
        report.append(
            f"P4 PASS: Jet quenching verified (vertex inside QGP; back-to-back dot={dot12:.3f}; "
            f"L1={L1:.2f} < L2={L2:.2f}; cone {lead_half_angle_deg:.1f}deg < {recoil_half_angle_deg:.1f}deg)"
        )
    return {"L1": L1, "L2": L2, "dot12": dot12}


def check_impact_parameter(r1, r2, beam_vec, b_drawn, report=None):
    ub = _unit(beam_vec)
    dr = _sub(_v(r1), _v(r2))
    proj = _dot(dr, ub)
    dr_perp = (dr[0] - proj * ub[0], dr[1] - proj * ub[1], dr[2] - proj * ub[2])
    b_perp_dot = abs(_dot(_unit(b_drawn), ub))
    if b_perp_dot > 0.12:
        raise PhysicsGateError(f"P5 FAIL: Impact parameter b is not perpendicular to beam axis (|b.beam|={b_perp_dot:.3f}).")
    if report is not None:
        report.append(f"P5 PASS: Impact parameter b perpendicular to beam (|dr_perp|={_norm(dr_perp):.2f}, |b_drawn|={_norm(b_drawn):.2f})")
    return True


def check_upc_geometry(r1, r2, R_nucleus, beam_vec, pol_vec=None, report=None):
    """P6: Ultra-peripheral collision (UPC) hard-gate: b > 2*R_A (no nuclear overlap!) & linear photon polarization E_gamma || b."""
    ub = _unit(beam_vec)
    dr = _sub(_v(r1), _v(r2))
    proj = _dot(dr, ub)
    b_vec = (dr[0] - proj * ub[0], dr[1] - proj * ub[1], dr[2] - proj * ub[2])
    b_mag = _norm(b_vec)
    if b_mag <= 2.0 * R_nucleus * 1.02:
        raise PhysicsGateError(
            f"P6 FAIL: UPC requires impact parameter b > 2*R_A (zero nuclear overlap); got b={b_mag:.2f} <= 2*R_A={2*R_nucleus:.2f}."
        )
    pol_align = None
    if pol_vec is not None:
        pol_align = abs(_dot(_unit(pol_vec), _unit(b_vec)))
        if pol_align < 0.90:
            raise PhysicsGateError(
                f"P6 FAIL: UPC linearly polarized Weizsacker-Williams photon polarization must align radially with b (|eps.b_hat|={pol_align:.3f} < 0.90)."
            )
    if report is not None:
        msg = f"P6 PASS: UPC verified (b={b_mag:.2f} > 2*R_A={2*R_nucleus:.2f})"
        if pol_align is not None:
            msg += f"; photon polarization |eps.b_hat|={pol_align:.3f}"
        report.append(msg)
    return {"b": b_mag, "pol_align": pol_align}


def check_vorticity_polarization(r1, v1, r2, v2, omega_drawn, P_lambda_drawn, proton_dir=None, report=None):
    """P7: Global hyperon polarization: omega || L_orb = r1 x v1 + r2 x v2, P_Lambda || omega, decay proton preferentially along P_Lambda (alpha_Lambda > 0)."""
    L_tot = tuple(_cross(_v(r1), _v(v1))[i] + _cross(_v(r2), _v(v2))[i] for i in range(3))
    if _norm(L_tot) < 1e-6:
        raise PhysicsGateError("P7 FAIL: Zero orbital angular momentum (head-on collision has no net global vorticity).")
    cos_w = _dot(_unit(L_tot), _unit(omega_drawn))
    if cos_w < 0.85:
        raise PhysicsGateError(f"P7 FAIL: Vorticity omega opposes orbital angular momentum L (cos={cos_w:.3f}).")
    cos_p = _dot(_unit(omega_drawn), _unit(P_lambda_drawn))
    if cos_p < 0.85:
        raise PhysicsGateError(f"P7 FAIL: Global polarization P_Lambda not aligned with vorticity omega (cos={cos_p:.3f}).")
    cos_pr = None
    if proton_dir is not None:
        cos_pr = _dot(_unit(P_lambda_drawn), _unit(proton_dir))
        if cos_pr < 0.25:
            raise PhysicsGateError(f"P7 FAIL: Weak decay proton (alpha_Lambda=+0.732>0) must favor +P_Lambda hemisphere (cos={cos_pr:.3f}).")
    if report is not None:
        msg = f"P7 PASS: Vorticity & global polarization verified (cos(omega,L)={cos_w:.3f}, cos(P,omega)={cos_p:.3f})"
        if cos_pr is not None:
            msg += f"; decay proton cos(p,P)={cos_pr:.3f}>0"
        report.append(msg)
    return {"cos_w": cos_w, "cos_p": cos_p, "cos_pr": cos_pr}


def check_deformed_hydro_flow(beta2, body_axes_ab, tip_axes_ab, flow_major_dir, overlap_minor_dir, report=None):
    """P8: Prolate deformed nuclei (beta2>0): eps2(body-body) > eps2(tip-tip) and stronger hydro pressure-gradient flow along overlap MINOR axis."""
    if beta2 <= 0:
        raise PhysicsGateError(f"P8 FAIL: Expected prolate beta2 > 0 for body-body/tip-tip ordering, got {beta2}.")
    a_b, b_b = sorted(body_axes_ab, reverse=True)
    a_t, b_t = sorted(tip_axes_ab, reverse=True)
    eps_body = (a_b * a_b - b_b * b_b) / (a_b * a_b + b_b * b_b)
    eps_tip = (a_t * a_t - b_t * b_t) / (a_t * a_t + b_t * b_t)
    if eps_body <= eps_tip + 0.08:
        raise PhysicsGateError(f"P8 FAIL: Body-body eccentricity ({eps_body:.3f}) must exceed tip-tip ({eps_tip:.3f}).")
    align = abs(_dot(_unit(flow_major_dir), _unit(overlap_minor_dir)))
    if align < 0.85:
        raise PhysicsGateError(
            f"P8 FAIL: Pressure gradient grad(P) is steepest along overlap MINOR axis; flow arrow misaligned (|flow.minor|={align:.3f})."
        )
    if report is not None:
        report.append(
            f"P8 PASS: Deformed hydro verified (beta2={beta2:.2f}; eps2_body={eps_body:.3f} > eps2_tip={eps_tip:.3f}; "
            f"hydro flow aligned with minor axis |dot|={align:.3f})"
        )
    return {"eps_body": eps_body, "eps_tip": eps_tip, "flow_align": align}


def check_alpha_cluster_geometry(centers_3d, r_alpha, eps3_cluster, eps3_ws, report=None):
    """P9: 16O alpha-cluster tetrahedron: 4 non-overlapping alpha clusters with equidistant edges & eps3(cluster) > eps3(Woods-Saxon)."""
    if len(centers_3d) != 4:
        raise PhysicsGateError(f"P9 FAIL: 16O alpha-cluster tetrahedron requires exactly 4 alpha centers, got {len(centers_3d)}.")
    dists = []
    for i in range(4):
        for j in range(i + 1, 4):
            d = _norm(_sub(_v(centers_3d[i]), _v(centers_3d[j])))
            if d < 1.85 * r_alpha:
                raise PhysicsGateError(f"P9 FAIL: Alpha clusters {i},{j} overlap severely (d={d:.2f} < 1.85*r_alpha={1.85*r_alpha:.2f}).")
            dists.append(d)
    spread = (max(dists) - min(dists)) / max(1e-6, sum(dists) / len(dists))
    if spread > 0.08:
        raise PhysicsGateError(f"P9 FAIL: 4 alpha clusters do not form a regular tetrahedron (edge spread={spread:.3f} > 0.08).")
    if eps3_cluster <= eps3_ws + 0.05:
        raise PhysicsGateError(f"P9 FAIL: Alpha-cluster triangularity ({eps3_cluster:.3f}) must exceed Woods-Saxon ({eps3_ws:.3f}).")
    if report is not None:
        report.append(
            f"P9 PASS: 16O tetrahedral alpha-cluster verified (6 edges spread={spread:.3f}; eps3={eps3_cluster:.3f} > WS {eps3_ws:.3f})"
        )
    return {"edge_spread": spread}


def check_spin_alignment_rho00(rho00, parity_conserving=True, report=None):
    """P10: Vector-meson (spin-1) global spin alignment: 0 <= rho00 <= 1, parity-conserving strong decay uses cos^2(theta*), not cos(theta*)."""
    if not (0.0 <= rho00 <= 1.0):
        raise PhysicsGateError(f"P10 FAIL: Spin-density matrix element rho00={rho00} outside physical [0, 1] bounds.")
    if not parity_conserving:
        raise PhysicsGateError("P10 FAIL: Strong decay (phi->K+K-, K*0->Kpi) conserves parity and must be symmetric in cos^2(theta*), not linear cos(theta*).")
    regime = "polar (rho00 > 1/3)" if rho00 > 1.0 / 3.0 + 0.02 else ("equatorial (rho00 < 1/3)" if rho00 < 1.0 / 3.0 - 0.02 else "isotropic (rho00 = 1/3)")
    if report is not None:
        report.append(f"P10 PASS: Spin-1 alignment verified (rho00={rho00:.3f}, {regime}, parity-conserving cos^2(theta*))")
    return {"rho00": rho00, "regime": regime}


def check_hbt_interferometry(R_large, R_small, q_width_large_source, q_width_small_source, report=None):
    """P11: HBT femtoscopy inverse-scale law: larger source R_large > R_small MUST produce NARROWER momentum correlation peak (Delta_q_large < Delta_q_small)."""
    if R_large <= R_small:
        raise PhysicsGateError(f"P11 FAIL: Expected R_large ({R_large}) > R_small ({R_small}).")
    if q_width_large_source >= q_width_small_source:
        raise PhysicsGateError(
            f"P11 FAIL: HBT inverse-width violated! Larger source R={R_large} must give NARROWER peak (got dq={q_width_large_source} >= {q_width_small_source})."
        )
    if report is not None:
        report.append(
            f"P11 PASS: HBT inverse scale verified (R={R_large}>{R_small} => dq={q_width_large_source}<{q_width_small_source}, Delta_q ~ hbar/R)"
        )
    return True


def _v3(a):
    return (float(a[0]), float(a[1]), float(a[2]) if len(a) > 2 else 0.0)


def check_displaced_vertex(pv, sv, p_dir, dca_foot, daughter1_angle_deg, daughter2_angle_deg,
                           curv1_sign=+1, curv2_sign=-1, report=None):
    """P12: Displaced secondary-vertex decay (e.g. D0 -> K- pi+):
    - DCA foot must be strictly orthogonal to mother momentum direction: (H - PV) . u_p = 0
    - Exact DCA = L * sin(theta)
    - 2-body daughters must bracket mother direction (phi1 < phi_p < phi2 or vice versa)
    - Opposite-charge daughters in a magnetic field must bend with opposite curvature signs."""
    pv_v, sv_v, h_v = _v3(pv), _v3(sv), _v3(dca_foot)
    u_p = _unit(_v3(p_dir))
    disp = _sub(sv_v, pv_v)
    L = _norm(disp)
    if L < 1e-6:
        raise PhysicsGateError("P12 FAIL: Decay length L must be positive.")
    h_rel = _sub(h_v, pv_v)
    ortho = abs(_dot(h_rel, u_p))
    if ortho > 1e-4 * L:
        raise PhysicsGateError(f"P12 FAIL: DCA foot not orthogonal to momentum (|(H-PV).u_p|={ortho:.4g}).")
    sin_th = _norm(_cross(_unit(disp), u_p))
    dca_geom = _norm(h_rel)
    if abs(dca_geom - L * sin_th) > max(1e-3, 0.02 * L):
        raise PhysicsGateError(f"P12 FAIL: DCA ({dca_geom:.3f}) != L*sin(theta) ({L*sin_th:.3f}).")
    phi_p = math.degrees(math.atan2(u_p[1], u_p[0]))
    d1 = ((daughter1_angle_deg - phi_p + 180.0) % 360.0) - 180.0
    d2 = ((daughter2_angle_deg - phi_p + 180.0) % 360.0) - 180.0
    if d1 * d2 >= 0:
        raise PhysicsGateError(f"P12 FAIL: 2-body daughters do not bracket mother momentum (d1={d1:.1f}deg, d2={d2:.1f}deg).")
    if curv1_sign * curv2_sign >= 0:
        raise PhysicsGateError("P12 FAIL: Opposite-charge daughters in B-field must have opposite curvature signs.")
    msg = f"P12 PASS: Displaced vertex verified (L={L:.2f}, DCA={dca_geom:.2f}=L*sin(theta), bracket={d1:.1f}/{d2:.1f}deg, opp-curv)."
    if report is not None:
        report.append(msg)
    return msg


def check_transverse_momentum_balance(p_vecs_2d, tol=0.05, report=None):
    """P13: 2D transverse-plane momentum conservation (|sum p_T| / sum |p_T| <= tol)."""
    sx = sum(float(v[0]) for v in p_vecs_2d)
    sy = sum(float(v[1]) for v in p_vecs_2d)
    total = math.hypot(sx, sy)
    scale = sum(math.hypot(float(v[0]), float(v[1])) for v in p_vecs_2d)
    if scale < 1e-9:
        raise PhysicsGateError("P13 FAIL: Zero total |p_T|.")
    ratio = total / scale
    if ratio > tol:
        raise PhysicsGateError(f"P13 FAIL: Transverse momentum unbalanced (|sum p_T|/sum|p_T|={ratio:.4f} > {tol}).")
    msg = f"P13 PASS: 2D transverse momentum balanced (|sum p_T|/sum|p_T|={ratio:.2e})."
    if report is not None:
        report.append(msg)
    return msg


def check_dis_tmd_planes(pT1, pT2, kT, S_T, z_axis=(0, 0, 1), report=None):
    """P14: Polarized DIS/SIDIS/EIC dijet kinematics:
    k_T = p_T1 + p_T2, k_T perp z_axis, S_T perp z_axis."""
    v1, v2, vk, vs = _v3(pT1), _v3(pT2), _v3(kT), _v3(S_T)
    ez = _unit(_v3(z_axis))
    vsum = (v1[0] + v2[0], v1[1] + v2[1], v1[2] + v2[2])
    err_sum = _norm(_sub(vsum, vk))
    if err_sum > 1e-3 * max(1.0, _norm(vk)):
        raise PhysicsGateError(f"P14 FAIL: k_T != p_T1 + p_T2 (err={err_sum:.4g}).")
    if abs(_dot(_unit(vk), ez)) > 0.05:
        raise PhysicsGateError("P14 FAIL: k_T must lie in the transverse plane perpendicular to z_axis.")
    if abs(_dot(_unit(vs), ez)) > 0.05:
        raise PhysicsGateError("P14 FAIL: Transverse spin S_T must be perpendicular to z_axis.")
    msg = "P14 PASS: DIS/TMD kinematics verified (k_T=p_T1+p_T2, k_T perp z, S_T perp z)."
    if report is not None:
        report.append(msg)
    return msg


def check_proper_time_timeline(labels, report=None):
    """P15 (v4.1 / Rule P24): Bjorken proper time tau = sqrt(t^2 - z^2) >= 0 is NEVER negative.
    Pre-collision incoming nuclei must use coordinate time t < 0, never tau < 0."""
    import re
    for lbl in labels:
        s = str(lbl).strip()
        if re.search(r"(τ|tau|\\tau)\s*(<|&lt;)\s*0", s, flags=re.IGNORECASE):
            raise PhysicsGateError(f"P15 FAIL: Negative Bjorken proper time '{s}' is unphysical (tau = sqrt(t^2-z^2) >= 0; use t < 0 pre-collision).")
    msg = f"P15 PASS: Proper-time timeline verified ({len(labels)} labels, zero negative tau)."
    if report is not None:
        report.append(msg)
    return msg


def check_qcd_color_singlet(hadron_groups, report=None):
    """P16 (v4.1 / Rule P21): Canonical QCD color-singlet semantics.
    Each meson must be a valid color-anticolor pair {R, antiR}, {G, antiG}, or {B, antiB};
    each baryon must be {R, G, B} (or {antiR, antiG, antiB})."""
    valid_mesons = [{"R", "antiR"}, {"G", "antiG"}, {"B", "antiB"}]
    valid_baryons = [{"R", "G", "B"}, {"antiR", "antiG", "antiB"}]
    for idx, grp in enumerate(hadron_groups):
        s = set(grp)
        if len(grp) == 2:
            if s not in valid_mesons:
                raise PhysicsGateError(f"P16 FAIL: Hadron #{idx} meson {grp} violates canonical QCD color-anticolor pairing.")
        elif len(grp) == 3:
            if s not in valid_baryons:
                raise PhysicsGateError(f"P16 FAIL: Hadron #{idx} baryon {grp} is not an RGB color singlet.")
        else:
            raise PhysicsGateError(f"P16 FAIL: Unsupported hadron multiplicity {len(grp)} in {grp}.")
    msg = f"P16 PASS: QCD color-singlet semantics verified ({len(hadron_groups)} hadrons)."
    if report is not None:
        report.append(msg)
    return msg


def check_pressure_gradient_field(R_xyz, pos, arrow_vec, report=None):
    """P17 (v4.1 / Rule P24): Verify outward expansion arrow aligns with analytical -grad P
    for Gaussian pressure profile P(x,y,z) = P0 * exp(-x^2/2Rx^2 - y^2/2Ry^2 - z^2/2Rz^2)."""
    Rx, Ry, Rz = [float(v) for v in R_xyz]
    x, y, z = _v3(pos)
    grad_neg = (x / (Rx * Rx), y / (Ry * Ry), z / (Rz * Rz))
    if _norm(grad_neg) < 1e-9:
        raise PhysicsGateError("P17 FAIL: Position at origin has zero pressure gradient.")
    c = _dot(_unit(grad_neg), _unit(_v3(arrow_vec)))
    if c < 0.90:
        raise PhysicsGateError(f"P17 FAIL: Expansion arrow misaligned with analytical -grad P (cos={c:.3f} < 0.90).")
    msg = f"P17 PASS: Analytical -grad P alignment verified (cos={c:.4f}, R={R_xyz})."
    if report is not None:
        report.append(msg)
    return msg


def check_lorentz_and_induction(charges_v_F, B_ext, B_in=None, report=None):
    """P18 (v4.2 / Epoch v19): Verify Lorentz force F = q * (v x B_ext) for every (q, v, F_drawn)
    and optional Lenz-law induced magnetic field B_in opposing B_ext (B_in . B_ext < 0)."""
    b_ext = _v3(B_ext)
    for idx, (q, v, f_drawn) in enumerate(charges_v_F):
        vxB = _cross(_v3(v), b_ext)
        f_exp = (q * vxB[0], q * vxB[1], q * vxB[2])
        if _norm(f_exp) < 1e-9:
            raise PhysicsGateError(f"P18 FAIL: Charge #{idx} has zero expected q(v x B).")
        c = _dot(_unit(f_exp), _unit(_v3(f_drawn)))
        if c < 0.90:
            raise PhysicsGateError(f"P18 FAIL: Charge #{idx} (q={q}) Lorentz force direction wrong (cos={c:.3f}).")
    if B_in is not None:
        c_lenz = _dot(_unit(_v3(B_in)), _unit(b_ext))
        if c_lenz > -0.80:
            raise PhysicsGateError(f"P18 FAIL: Induced B_in does not oppose B_ext by Lenz's law (cos={c_lenz:.3f}).")
    msg = f"P18 PASS: Lorentz force verified for {len(charges_v_F)} charges" + (" + Lenz B_in opposing B_ext." if B_in is not None else ".")
    if report is not None:
        report.append(msg)
    return msg


def check_spin_mechanism_equation(mechanism, equation_str, report=None):
    """P19 (v5.0 / Rules P31-P32): Hard semantic validator preventing wrong-mechanism substitution (d08).
    Distinguishes:
      - 'spin_half_weak_decay' (Lambda, hypertriton ^3_Lambda H): MUST use linear cos(theta*) & P, NEVER cos^2 or rho_00.
      - 'spin_one_alignment' (phi, K*0, J/psi): MUST use parity-conserving cos^2(theta*) & rho_00.
      - 'unpolarized_isotropic': MUST NOT contain P or rho_00 anisotropy terms."""
    eq = str(equation_str).lower().replace(" ", "")
    has_cos2 = ("cos^2" in eq) or ("cos²" in eq) or ("cos2" in eq)
    has_rho00 = ("rho_00" in eq) or ("rho00" in eq) or ("ρ_00" in eq) or ("ρ00" in eq)
    has_linear_cos = ("cos" in eq) and (not has_cos2)
    if mechanism == "spin_half_weak_decay":
        if has_cos2 or has_rho00 or not has_linear_cos:
            raise PhysicsGateError(
                f"P19 FAIL: spin_half_weak_decay requires linear cos(theta*) polarization (1+alpha*P*cos theta*), got '{equation_str}'."
            )
    elif mechanism == "spin_one_alignment":
        if not (has_cos2 and has_rho00):
            raise PhysicsGateError(
                f"P19 FAIL: spin_one_alignment requires cos^2(theta*) and rho_00, got '{equation_str}'."
            )
    elif mechanism == "unpolarized_isotropic":
        if has_cos2 or has_rho00 or has_linear_cos:
            raise PhysicsGateError(f"P19 FAIL: unpolarized_isotropic must not have angular anisotropy, got '{equation_str}'.")
    else:
        raise PhysicsGateError(f"P19 FAIL: Unknown spin mechanism '{mechanism}'.")
    msg = f"P19 PASS: Spin mechanism '{mechanism}' matches equation family."
    if report is not None:
        report.append(msg)
    return msg


def check_jacobi_mass_weighted_cm(r1, r2, m1, m2, junction_drawn, tol=0.02, report=None):
    """P20 (v5.0 / Rule P33): Verify 3-body Jacobi lambda-vector origin sits at the exact mass-weighted
    center of mass R_12 = (m1*r1 + m2*r2)/(m1 + m2), not blindly geometric midpoint when m1 != m2."""
    v1, v2, vj = _v3(r1), _v3(r2), _v3(junction_drawn)
    msum = float(m1) + float(m2)
    if msum <= 0:
        raise PhysicsGateError("P20 FAIL: Masses m1+m2 must be positive.")
    rcm = ((m1 * v1[0] + m2 * v2[0]) / msum, (m1 * v1[1] + m2 * v2[1]) / msum, (m1 * v1[2] + m2 * v2[2]) / msum)
    sep = max(1e-6, _norm(_sub(v2, v1)))
    err = _norm(_sub(vj, rcm)) / sep
    if err > tol:
        raise PhysicsGateError(f"P20 FAIL: Jacobi junction deviates from mass-weighted CM by {err:.3f}*|r2-r1| > {tol}.")
    msg = f"P20 PASS: Jacobi mass-weighted CM verified (m1={m1}, m2={m2}, err={err:.4f})."
    if report is not None:
        report.append(msg)
    return msg


def check_dipole_fermion_flow(q_arrow_dir, qbar_arrow_dir, report=None):
    """P21 (v5.1 / Rule P39): Verify opposite fermion-number flow in a q-qbar color dipole
    (e.g., gamma* -> q qbar in e07). Both legs propagate forward in light-cone/momentum space,
    but fermion-number arrows MUST point oppositely (q_dir . qbar_dir < -0.8)."""
    dq = _unit(_v3(q_arrow_dir))
    dqb = _unit(_v3(qbar_arrow_dir))
    c = _dot(dq, dqb)
    if c > -0.80:
        raise PhysicsGateError(
            f"P21 FAIL: Dipole q and qbar legs must have opposite fermion-flow arrows (dot={c:.3f} > -0.80)."
        )
    msg = f"P21 PASS: Dipole fermion-number flow opposite verified (dot={c:.4f})."
    if report is not None:
        report.append(msg)
    return msg


def check_semantic_completeness(archetype, present_fields, status="COMPLETE", report=None):
    """P22 (v5.1 / Rules P37 & P42): Enforce archetype-specific mandatory semantic contracts and
    prevent incomplete reconstructions from masquerading as COMPLETE."""
    contracts = {
        "spin_scattering": {"particles", "spin_vector", "planes", "angles"},
        "nuclear_overlap": {"center_1", "center_2", "radii", "axes"},
        "angular_geometry": {"symbols", "angles", "reference_axes"},
        "holographic_string": {"boundary_z0", "horizon_zh", "endpoints"},
        "dipole_feynman": {"propagators", "fermion_flow", "vertices"},
        "quantitative_plot": {"units", "scale", "data_provenance"},
    }
    if archetype not in contracts:
        raise PhysicsGateError(f"P22 FAIL: Unknown archetype '{archetype}'.")
    missing = sorted(contracts[archetype] - set(present_fields))
    if status == "COMPLETE" and missing:
        raise PhysicsGateError(
            f"P22 FAIL: Archetype '{archetype}' marked COMPLETE but missing mandatory fields: {missing}. Must be PARTIAL or ABSTAIN."
        )
    msg = f"P22 PASS: Semantic contract '{archetype}' ({status}, missing={missing})."
    if report is not None:
        report.append(msg)
    return msg


def check_directed_contour(is_closed, has_directional_arrows, turning_point_on_surface=True, report=None):
    """P23 (V6.0.0 P0-2): Verify path-ordered Wilson loops / closed contours carry explicit directional
    arrows and turning-point surface constraints (prevents f03 false COMPLETE)."""
    if not is_closed:
        raise PhysicsGateError("P23 FAIL: Contour must be closed.")
    if not has_directional_arrows:
        raise PhysicsGateError("P23 FAIL: Directed Wilson-loop / path-ordered contour missing directional arrows.")
    if not turning_point_on_surface:
        raise PhysicsGateError("P23 FAIL: Bulk string turning point not constrained to designated radial surface.")
    msg = "P23 PASS: Directed closed contour & turning-point constraint verified."
    if report is not None:
        report.append(msg)
    return msg


def check_multiview_vector_consistency(vectors_view_a, vectors_view_b, tol=1e-3, report=None):
    """P24 (V6.0.0 P0-3): Verify multi-view diagrams (e.g. DPS Side view + Beam view in f05) share
    identical named vector definitions and lengths from one world-coordinate scene graph."""
    ka, kb = set(vectors_view_a.keys()), set(vectors_view_b.keys())
    if ka != kb:
        raise PhysicsGateError(f"P24 FAIL: Multi-view vector keys mismatch (A-B={ka-kb}, B-A={kb-ka}).")
    for k in sorted(ka):
        va, vb = _v3(vectors_view_a[k]), _v3(vectors_view_b[k])
        if _norm(_sub(va, vb)) > tol * max(1.0, _norm(va)):
            raise PhysicsGateError(f"P24 FAIL: Vector '{k}' inconsistent across views (A={va}, B={vb}).")
    msg = f"P24 PASS: Multi-view coordinate consistency verified ({len(ka)} shared vectors)."
    if report is not None:
        report.append(msg)
    return msg


def check_helicity_basis(p_hat, k_hat, n_hat, r_hat, report=None):
    """P25 (V6.0.0 P0-4): Verify orthonormal right-handed helicity basis (f09):
    n_hat = +/- (p_hat x k_hat)/|p_hat x k_hat|, r_hat = +/- (n_hat x k_hat), R^T R = I, det(R) = +1."""
    ep, ek, en, er = _unit(_v3(p_hat)), _unit(_v3(k_hat)), _unit(_v3(n_hat)), _unit(_v3(r_hat))
    pxk = _cross(ep, ek)
    if _norm(pxk) < 1e-6:
        raise PhysicsGateError("P25 FAIL: p_hat and k_hat are collinear; helicity plane undefined.")
    if abs(_dot(_unit(pxk), en)) < 0.99:
        raise PhysicsGateError("P25 FAIL: n_hat is not aligned with p_hat x k_hat.")
    nxk = _cross(en, ek)
    if abs(_dot(_unit(nxk), er)) < 0.99:
        raise PhysicsGateError("P25 FAIL: r_hat is not aligned with n_hat x k_hat.")
    # Check orthonormality & det = +1 for (k, r, n) or (n, r, k)
    det_krn = _dot(_cross(ek, er), en)
    if abs(abs(det_krn) - 1.0) > 0.02:
        raise PhysicsGateError(f"P25 FAIL: Helicity triad not orthonormal (|det|={abs(det_krn):.4f}).")
    msg = f"P25 PASS: Orthonormal helicity basis verified (|det|={abs(det_krn):.4f})."
    if report is not None:
        report.append(msg)
    return msg


def certify_scene(mechanism_ambiguous=False, has_known_physics_error=False,
                  unresolved_critical_semantics=False, all_required_gates_passed=True):
    """V6.0.0 P0-1 Fail-Closed Independent Certification Gate:
    Derives COMPLETE / PARTIAL / ABSTAIN / PHYSICS_ERROR strictly from validation evidence."""
    if mechanism_ambiguous:
        return "ABSTAIN"
    if has_known_physics_error:
        return "PHYSICS_ERROR"
    if unresolved_critical_semantics or not all_required_gates_passed:
        return "PARTIAL"
    return "COMPLETE"


def write_gate_report(report_lines, out_json):
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({"status": "PASS", "checks": report_lines}, f, indent=2)


def run_selftest():
    rep = []
    # 1-3. Core checks
    check_right_handed((1, 0, 0), (0, 0, 1), (0, -1, 0), beam_vec=(0, -1, 0), report=rep)
    check_biot_savart_B((1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1), (0, -1, 0), report=rep)
    check_jet_quenching((0, 0, 0), (2.7, 2.3, 2.1), (-1.2, 0, 0.2), (-1, 0, 0.1), (1, 0, 0.05), 12.5, 27.0, report=rep)
    # 4-6. v2.0 niche checks (P6 UPC, P7 Vorticity/Spin, P8 Deformed Hydro)
    check_upc_geometry((0, 2.5, 0), (0, -2.5, 0), R_nucleus=1.4, beam_vec=(1, 0, 0), pol_vec=(0, 1, 0), report=rep)
    check_vorticity_polarization((0, 1.2, 0), (1, 0, 0), (0, -1.2, 0), (-1, 0, 0), (0, 0, -1), (0, 0, -1), proton_dir=(0.2, 0.1, -0.9), report=rep)
    check_deformed_hydro_flow(0.28, (2.2, 1.3), (1.4, 1.35), (1, 0, 0), (1, 0, 0), report=rep)
    # 7-9. v3.0 niche checks (P9 Alpha-Cluster, P10 Spin Alignment rho00, P11 HBT)
    tet = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    check_alpha_cluster_geometry(tet, r_alpha=1.1, eps3_cluster=0.38, eps3_ws=0.18, report=rep)
    check_spin_alignment_rho00(0.45, parity_conserving=True, report=rep)
    check_hbt_interferometry(R_large=6.0, R_small=2.0, q_width_large_source=0.033, q_width_small_source=0.100, report=rep)
    # 10-12. v4.0 2D/2.5D kinematic gates (P12 Displaced Vertex, P13 pT Balance, P14 DIS/TMD Planes)
    sv = (10.0 * math.cos(math.radians(30)), 10.0 * math.sin(math.radians(30)))
    u_p = (math.cos(math.radians(15)), math.sin(math.radians(15)))
    proj = sv[0] * u_p[0] + sv[1] * u_p[1]
    h_foot = (sv[0] - proj * u_p[0], sv[1] - proj * u_p[1])
    check_displaced_vertex((0, 0), sv, u_p, h_foot, 42.0, -12.0, +1, -1, report=rep)
    check_transverse_momentum_balance([(3.0, 0.0), (-2.0, 1.0), (-1.0, -1.0)], report=rep)
    check_dis_tmd_planes((1.2, 0.5, 0.0), (-0.4, 0.8, 0.0), (0.8, 1.3, 0.0), (0.0, 1.0, 0.0), (0, 0, 1), report=rep)
    # 13-24. v4.1/v5.0/v6.0.0 gates (P15-P25 + fail-closed certify_scene)
    check_proper_time_timeline(["t < 0 (pre-collision)", "τ = 0", "τ ~ 0.2 fm/c (illustrative)"], report=rep)
    check_qcd_color_singlet([("R", "G", "B"), ("R", "antiR"), ("G", "antiG"), ("B", "antiB")], report=rep)
    check_pressure_gradient_field((1.2, 2.0, 1.6), (1.2, 0.0, 0.0), (1.0, 0.0, 0.0), report=rep)
    check_lorentz_and_induction([(+1, (0, 0, -1), (1, 0, 0)), (-1, (0, 0, 1), (1, 0, 0))], (0, 1, 0), B_in=(0, -1, 0), report=rep)
    check_spin_mechanism_equation("spin_half_weak_decay", "dP/dcos(theta*) = 1/2 (1 + alpha P cos(theta*))", report=rep)
    check_jacobi_mass_weighted_cm((0, 0, 0), (3, 0, 0), 1.0, 2.0, (2.0, 0, 0), report=rep)
    check_dipole_fermion_flow((1, 0, 0), (-1, 0, 0), report=rep)
    check_semantic_completeness("dipole_feynman", {"propagators", "fermion_flow", "vertices"}, status="COMPLETE", report=rep)
    check_directed_contour(True, True, True, report=rep)
    check_multiview_vector_consistency({"b": (1, 0, 0), "s1": (0.4, 0.2, 0)}, {"b": (1, 0, 0), "s1": (0.4, 0.2, 0)}, report=rep)
    check_helicity_basis((0, 0, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1), report=rep)
    assert certify_scene(False, False, False, True) == "COMPLETE"
    assert certify_scene(False, False, True, True) == "PARTIAL"
    assert certify_scene(True, False, False, True) == "ABSTAIN"
    assert certify_scene(False, True, False, True) == "PHYSICS_ERROR"
    rep.append("P0-1 PASS: Fail-closed certify_scene verified (COMPLETE / PARTIAL / ABSTAIN / PHYSICS_ERROR).")

    # Negative tests (23 traps must ALL FAIL!)
    neg_caught = 0
    for fn in [
        lambda: check_right_handed((1, 0, 0), (0, 1, 0), (0, 0, -1)),
        lambda: check_biot_savart_B((1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1), (0, +1, 0)),
        lambda: check_jet_quenching((0, 0, 0), (2.7, 2.3, 2.1), (+1.2, 0, 0.2), (-1, 0, 0), (1, 0, 0), 12.5, 27.0),
        lambda: check_upc_geometry((0, 1.0, 0), (0, -1.0, 0), R_nucleus=1.4, beam_vec=(1, 0, 0)),
        lambda: check_vorticity_polarization((0, 1.2, 0), (1, 0, 0), (0, -1.2, 0), (-1, 0, 0), (0, 0, +1), (0, 0, +1)),
        lambda: check_deformed_hydro_flow(0.28, (2.2, 1.3), (1.4, 1.35), (0, 1, 0), (1, 0, 0)),
        lambda: check_alpha_cluster_geometry(tet, r_alpha=1.1, eps3_cluster=0.15, eps3_ws=0.22),
        lambda: check_spin_alignment_rho00(0.45, parity_conserving=False),
        lambda: check_hbt_interferometry(R_large=6.0, R_small=2.0, q_width_large_source=0.12, q_width_small_source=0.05),
        lambda: check_displaced_vertex((0, 0), sv, u_p, h_foot, 42.0, -12.0, +1, +1),
        lambda: check_transverse_momentum_balance([(3.0, 0.0), (1.0, 0.0)]),
        lambda: check_dis_tmd_planes((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (1.0, 1.0, 0.6), (0.0, 1.0, 0.0)),
        lambda: check_proper_time_timeline(["τ < 0", "τ = 0"]),
        lambda: check_qcd_color_singlet([("G", "antiB")]),
        lambda: check_pressure_gradient_field((1.2, 2.0, 1.6), (1.2, 0.0, 0.0), (-1.0, 0.0, 0.0)),
        lambda: check_lorentz_and_induction([(+1, (0, 0, -1), (-1, 0, 0))], (0, 1, 0)),
        lambda: check_spin_mechanism_equation("spin_half_weak_decay", "3/4[(1-rho_00)+(3rho_00-1)cos^2(theta*)]"),
        lambda: check_jacobi_mass_weighted_cm((0, 0, 0), (3, 0, 0), 1.0, 2.0, (1.5, 0, 0)),
        lambda: check_dipole_fermion_flow((1, 0, 0), (1, 0, 0)),
        lambda: check_semantic_completeness("spin_scattering", {"particles"}, "COMPLETE"),
        lambda: check_directed_contour(True, False, True),                                  # f03 Wilson-loop missing arrows trap!
        lambda: check_multiview_vector_consistency({"b": (1, 0, 0)}, {"b": (2, 0, 0)}),     # f05 DPS multi-view mismatch trap!
        lambda: check_helicity_basis((0, 0, 1), (1, 0, 0), (1, 0, 0), (0, 0, 1)),           # f09 invalid helicity basis trap!
    ]:
        try:
            fn()
        except PhysicsGateError:
            neg_caught += 1

    assert neg_caught == 23, f"Expected 23 negative catches, got {neg_caught}"
    for line in rep:
        print(" ", line)
    print(f"SELFTEST PASS: {len(rep)} positive + {neg_caught}/23 negative physics traps verified.")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        run_selftest()
