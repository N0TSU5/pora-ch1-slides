"""Interactive demos. Each draws widgets and returns a text description of the
current settings and results, which is included in the copied context."""

import numpy as np
import plotly.graph_objects as go
import streamlit as st

G = 9.81


def rk4_step(h, x, t, dt):
    k1 = h(x, t)
    k2 = h(x + dt / 2 * k1, t + dt / 2)
    k3 = h(x + dt / 2 * k2, t + dt / 2)
    k4 = h(x + dt * k3, t + dt)
    return x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def euler_step(h, x, t, dt):
    return x + dt * h(x, t)


def midpoint_step(h, x, t, dt):
    return x + dt * h(x + dt / 2 * h(x, t), t + dt / 2)


def integrate(h, x0, T, dt, step=rk4_step):
    n = max(1, int(round(T / dt)))
    t = np.linspace(0, T, n + 1)
    x = np.zeros((n + 1, len(x0)))
    x[0] = x0
    for k in range(n):
        x[k + 1] = step(h, x[k], t[k], t[k + 1] - t[k])
    return t, x


def plot(traces, xlab, ylab, equal=False):
    fig = go.Figure()
    for name, xs, ys in traces:
        fig.add_trace(go.Scatter(x=xs, y=ys, name=name, mode="lines"))
    fig.update_layout(height=340, margin=dict(l=10, r=10, t=10, b=10),
                      xaxis_title=xlab, yaxis_title=ylab, showlegend=True)
    if equal:
        fig.update_yaxes(scaleanchor="x", scaleratio=1)
    st.plotly_chart(fig)


def superposition():
    c = st.columns(2)
    u1 = c[0].slider("u₁", -3.0, 3.0, 1.0, 0.1)
    u2 = c[1].slider("u₂", -3.0, 3.0, 2.0, 0.1)
    gaps = []
    for col, label, f in ((c[0], "linear: -x + u", lambda x: -x),
                          (c[1], "nonlinear: -x³ + u", lambda x: -x**3)):
        sim = lambda u: integrate(lambda x, t: f(x) + u, [0.0], 5, 0.02)
        t, a = sim(u1)
        _, b = sim(u2)
        _, s = sim(u1 + u2)
        gaps.append(np.max(np.abs(s - a - b)))
        with col:
            st.caption(label)
            plot([("x(u₁+u₂)", t, s[:, 0]), ("x(u₁)+x(u₂)", t, a[:, 0] + b[:, 0])], "t", "x")
            st.metric("max gap", f"{gaps[-1]:.3f}")
    return f"u1={u1}, u2={u2}. Max superposition gap: linear {gaps[0]:.3f}, cubic {gaps[1]:.3f}."


def companion():
    c = st.columns(3)
    a2 = c[0].slider("a₂", -2.0, 6.0, 3.0, 0.5)
    a1 = c[1].slider("a₁", -2.0, 12.0, 3.0, 0.5)
    a0 = c[2].slider("a₀", -2.0, 8.0, 1.0, 0.5)
    A = np.array([[-a2, -a1, -a0], [1, 0, 0], [0, 1, 0]])
    eig = np.linalg.eigvals(A)
    rows = r"\\".join("&".join(f"{v + 0:g}" for v in r) for r in A)
    st.latex(rf"A=\begin{{bmatrix}}{rows}\end{{bmatrix}},\quad B=\begin{{bmatrix}}1\\0\\0\end{{bmatrix}}")
    stable = bool(np.all(eig.real < -1e-6))
    text = ", ".join(f"{e:.2f}" for e in eig)
    (st.success if stable else st.warning)(
        f"Eigenvalues: {text} → {'asymptotically stable' if stable else 'not asymptotically stable'}")
    return f"a2={a2}, a1={a1}, a0={a0}. Eigenvalues {text}; asymptotically stable: {stable}."


def double_integrator():
    c = st.columns(2)
    m = c[0].slider("mass m", 0.5, 5.0, 1.0, 0.5)
    F = c[1].slider("force F (switches sign at t = 2)", -5.0, 5.0, 2.0, 0.5)
    t, x = integrate(lambda x, t: np.array([x[1], (F if t < 2 else -F) / m]), [0, 0], 4, 0.01)
    plot([("position s", t, x[:, 0]), ("velocity ṡ", t, x[:, 1])], "t", "")
    return f"m={m}, F={F} for t<2 then -F. Final position {x[-1, 0]:.2f}, velocity {x[-1, 1]:.2f}."


def wheel_pose():
    c = st.columns(3)
    x = c[0].slider("x", -2.0, 2.0, 0.5, 0.1)
    y = c[1].slider("y", -2.0, 2.0, 0.5, 0.1)
    th = c[2].slider("θ (deg)", -180, 180, 30, 5)
    ct, sn = np.cos(np.radians(th)), np.sin(np.radians(th))
    plot([("wheel", [x - .4 * ct, x + .4 * ct], [y - .4 * sn, y + .4 * sn]),
          ("heading", [x, x + .8 * ct], [y, y + .8 * sn]),
          ("polar radius", [0, x], [0, y])], "x", "y", equal=True)
    r, phi = np.hypot(x, y), np.degrees(np.arctan2(y, x))
    st.write(f"Cartesian q = ({x}, {y}, {th}°) · polar (r, φ, θ) = ({r:.2f}, {phi:.0f}°, {th}°)")
    return f"q=(x={x}, y={y}, theta={th} deg)."


def pendulum_constraint():
    th = st.slider("θ (deg)", -180, 180, 40, 5)
    rate = st.slider("θ̇ (rad/s)", -3.0, 3.0, 1.0, 0.5)
    r = np.radians(th)
    x, y = np.sin(r), -np.cos(r)
    vx, vy = np.cos(r) * rate, np.sin(r) * rate
    a = np.linspace(0, 2 * np.pi, 100)
    plot([("constraint circle", np.cos(a), np.sin(a)), ("rod", [0, x], [0, y]),
          ("velocity (scaled)", [x, x + .3 * vx], [y, y + .3 * vy])], "x", "y", equal=True)
    dot = x * vx + y * vy
    st.latex(rf"x\dot x + y\dot y = {abs(dot) if abs(dot) < 1e-9 else dot:.2f}")
    return f"L=1, theta={th} deg, theta_dot={rate}. q=({x:.2f},{y:.2f}), q_dot=({vx:.2f},{vy:.2f})."


def noslip():
    c = st.columns(3)
    th = c[0].slider("heading θ (deg)", -180, 180, 30, 5)
    vx = c[1].slider("ẋ", -1.0, 1.0, 1.0, 0.1)
    vy = c[2].slider("ẏ", -1.0, 1.0, 0.0, 0.1)
    r = np.radians(th)
    res = vx * np.sin(r) - vy * np.cos(r)
    ok = abs(res) < 0.02
    plot([("heading", [0, np.cos(r)], [0, np.sin(r)]), ("velocity", [0, vx], [0, vy])],
         "x", "y", equal=True)
    (st.success if ok else st.error)(
        f"Lateral slip = {res:.2f} → {'allowed' if ok else 'violates no-slip'}")
    return f"theta={th} deg, velocity=({vx},{vy}), lateral slip {res:.2f}."


def _unicycle_path(segments, dt=0.02):
    state, path = np.zeros(3), [np.zeros(3)]
    for v, w, T in segments:
        _, xs = integrate(lambda x, t: np.array([v * np.cos(x[2]), v * np.sin(x[2]), w]),
                          state, T, dt)
        state = xs[-1]
        path.extend(xs[1:])
    return np.array(path)


def parking():
    a = st.slider("turn angle (deg)", 0, 90, 45, 5)
    d = st.slider("drive distance d", 0.2, 3.0, 1.5, 0.1)
    r = np.radians(a)
    segs = [(0, r, 1), (d, 0, 1), (0, -r, 1), (-d * np.cos(r), 0, 1)]
    p = _unicycle_path(segs)
    plot([("path", p[:, 0], p[:, 1])], "x", "y", equal=True)
    st.write(f"Final (x, y, θ) = ({p[-1,0]:.2f}, {p[-1,1]:.2f}, {np.degrees(p[-1,2]):.0f}°): pure sideways shift d·sin(angle).")
    return (f"Turn {a} deg, drive {d}, turn back, reverse d*cos(angle). "
            f"Final x={p[-1,0]:.2f}, y={p[-1,1]:.2f}, theta=0.")


def spring():
    c = st.columns(3)
    m = c[0].slider("m", 0.5, 5.0, 1.0, 0.5)
    damp = c[1].slider("c", 0.0, 10.0, 1.0, 0.5)
    k = c[2].slider("k", 1.0, 20.0, 5.0, 1.0)
    t, x = integrate(lambda x, t: np.array([x[1], (-damp * x[1] - k * x[0]) / m]), [1, 0], 10, 0.01)
    plot([("x(t)", t, x[:, 0])], "t", "x")
    z = damp / (2 * np.sqrt(k * m))
    kind = "undamped" if z == 0 else "underdamped" if z < 1 else "critically damped" if np.isclose(z, 1) else "overdamped"
    st.write(f"ζ = {z:.2f} → **{kind}** (x(0)=1, at rest, no external force)")
    return f"m={m}, c={damp}, k={k}, x0=1, v0=0, no external force. zeta={z:.2f} ({kind})."


def pendulum():
    c = st.columns(2)
    th0 = c[0].slider("initial angle (deg)", 5, 175, 60, 5)
    L = c[1].slider("length L (m)", 0.2, 3.0, 1.0, 0.1)
    x0 = [np.radians(th0), 0]
    t, a = integrate(lambda x, t: np.array([x[1], -G / L * np.sin(x[0])]), x0, 8, 0.01)
    _, b = integrate(lambda x, t: np.array([x[1], -G / L * x[0]]), x0, 8, 0.01)
    plot([("nonlinear (sin θ)", t, np.degrees(a[:, 0])), ("linearized (θ)", t, np.degrees(b[:, 0]))],
         "t (s)", "θ (deg)")
    return f"theta0={th0} deg, L={L} m, released from rest; comparing nonlinear and linearized pendulum."


def _drive(v, w, T):
    p = _unicycle_path([(v, w, T)])
    plot([("path", p[:, 0], p[:, 1]), ("start", [0], [0])], "x", "y", equal=True)
    return p


def unicycle():
    c = st.columns(3)
    v = c[0].slider("v (m/s)", -2.0, 2.0, 1.0, 0.1)
    w = c[1].slider("ω (rad/s)", -2.0, 2.0, 0.5, 0.1)
    T = c[2].slider("duration (s)", 1, 15, 8)
    p = _drive(v, w, T)
    return f"v={v}, omega={w}, T={T}s from origin. Final (x,y,theta)=({p[-1,0]:.2f},{p[-1,1]:.2f},{p[-1,2]:.2f} rad)."


def diffdrive():
    c = st.columns(2)
    wl = c[0].slider("ω_l (rad/s)", -10.0, 10.0, 5.0, 0.5)
    wr = c[1].slider("ω_r (rad/s)", -10.0, 10.0, 8.0, 0.5)
    r, L = 0.1, 0.5
    v, w = r / 2 * (wl + wr), r / L * (wr - wl)
    st.write(f"r = {r} m, L = {L} m → v = {v:.2f} m/s, ω = {w:.2f} rad/s")
    _drive(v, w, 10)
    return f"r={r}, L={L}, omega_l={wl}, omega_r={wr} → v={v:.2f}, omega={w:.2f}; simulated 10 s."


def bicycle():
    c = st.columns(3)
    v = c[0].slider("v (m/s)", -5.0, 5.0, 2.0, 0.5)
    phi = c[1].slider("steering φ (deg)", -45, 45, 20, 1)
    L = c[2].slider("wheelbase L (m)", 1.0, 5.0, 2.5, 0.5)
    w = v / L * np.tan(np.radians(phi))
    R = "∞" if phi == 0 else f"{L / abs(np.tan(np.radians(phi))):.2f} m"
    st.write(f"θ̇ = {w:.2f} rad/s · turn radius = {R}")
    _drive(v, w, 8)
    return f"v={v}, phi={phi} deg, L={L}. theta_dot={w:.2f} rad/s, turn radius {R}; simulated 8 s."


def integrators():
    dt = st.select_slider("step Δt", [0.05, 0.1, 0.25, 0.5, 1.0, 2.0], 0.5)
    h = lambda x, t: x * np.sin(t) ** 2
    exact = lambda t: np.exp((t - np.sin(t) * np.cos(t)) / 2)
    tf = np.linspace(0, 10, 400)
    traces, errs = [("exact", tf, exact(tf))], {}
    for name, step in (("Euler", euler_step), ("Midpoint", midpoint_step), ("RK4", rk4_step)):
        t, x = integrate(h, [1.0], 10, dt, step)
        traces.append((name, t, x[:, 0]))
        errs[name] = abs(x[-1, 0] - exact(10))
    plot(traces, "t", "x")
    for col, (name, e) in zip(st.columns(3), errs.items()):
        col.metric(f"{name} error at t=10", f"{e:.3g}")
    return f"dt={dt}. Errors at t=10: " + ", ".join(f"{k} {v:.3g}" for k, v in errs.items())
