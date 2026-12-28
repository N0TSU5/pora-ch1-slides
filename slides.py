"""Slide content, following PORA chapter 1 (summarised in our own words).

S(section, title, body, demo=name in demos.py, q=question, a=answer)
"""


def S(section, title, body, demo=None, q=None, a=None):
    return dict(section=section, title=title, body=body.strip(), demo=demo, q=q, a=a)


SLIDES = [
    # ------------------------------------------------------------------ Intro
    S("Intro", "Modeling robot dynamics", r"""
Robots are **dynamic**: their state changes over time.

$$\dot{\mathbf x} = f(\mathbf x, \mathbf u)$$

Roadmap:
1. State space models
2. Kinematics and dynamics
3. Wheeled robot models
4. Numerical simulation

Navigate with the buttons, the ← → keys, or the sidebar.
"""),

    # ------------------------------------------------------------------ 1.1
    S("1.1 State space", "What is a state?", r"""
The **state** $\mathbf x(t_0)$ is a minimal set of variables such that, given $\mathbf u(t)$ for $t \ge t_0$, the future $\mathbf x(t)$ is uniquely determined.

The past before $t_0$ no longer matters.

**Example.** A falling ball: height alone is not enough, but (height, velocity) is.
""", q="Is (x, y) position enough as the state of a car?",
      a="No. The future also depends on heading and, if speed is not an input, on speed."),

    S("1.1 State space", "State, input, output", r"""
| Symbol | Name | Example (car) |
|---|---|---|
| $\mathbf x \in \mathbb R^n$ | state | position, heading |
| $\mathbf u \in \mathbb R^m$ | input / control / action | speed, steering |
| $\mathbf y \in \mathbb R^q$ | output / measurement | GNSS position |

GNSS gives position but not heading. Recovering $\mathbf x$ from $\mathbf y$ is **state estimation**.
"""),

    S("1.1 State space", "How much detail?", r"""
The state depends on the **task**. Drop dynamics that do not matter.

- City navigation: ignore the suspension
- Racing: suspension matters

States are usually finite-dimensional. A bending beam needs a deflection *function*, so it is infinite-dimensional.

We assume $\mathbf x \in \mathbb R^n$.
"""),

    S("1.1 State space", "The model", r"""
$$\dot{\mathbf x}(t) = f(\mathbf x(t), \mathbf u(t)) \qquad \text{(state equation)}$$

$$\mathbf y(t) = h(\mathbf x(t), \mathbf u(t)) \qquad \text{(observation equation)}$$

- $f:\mathbb R^n\times\mathbb R^m\to\mathbb R^n$
- $h:\mathbb R^n\times\mathbb R^m\to\mathbb R^q$

Continuous time (ODE) here. Discrete-time difference equations are the alternative.
"""),

    S("1.1 State space", "Time-invariant vs time-varying", r"""
**Time-invariant:** $f, h$ have no explicit dependence on $t$.

| Model | Type |
|---|---|
| $\dot x = -x + u$ | time-invariant |
| $\dot x = t\,x + u$ | time-varying |

A rocket burning fuel is time-varying if mass is written as $m(t)$.
""", q="Is dx/dt = x + sin(t) time-invariant, if sin(t) is a fixed disturbance and not an input?",
      a="No, t appears explicitly. If you treat sin(t) as the input u(t), then dx/dt = x + u is time-invariant."),

    S("1.1 State space", "Linear vs nonlinear", r"""
**Linear:** $f, h$ are linear in $\mathbf x, \mathbf u$.

More generally, **superposition** holds: if $(\mathbf x_{0,i}, \mathbf u_i) \to \mathbf x_i$, then

$$(\alpha\mathbf x_{0,1}+\beta\mathbf x_{0,2},\; \alpha\mathbf u_1+\beta\mathbf u_2)\;\to\; \alpha\mathbf x_1+\beta\mathbf x_2$$
"""),

    S("1.1 State space", "Try superposition", r"""
Compare $\dot x = -x + u$ with $\dot x = -x^3 + u$.

Two inputs $u_1, u_2$ (constants), $x(0)=0$. Is the response to $u_1+u_2$ equal to the sum of the responses?
""", demo="superposition"),

    S("1.1 State space", "Two examples", r"""
**A (linear, time-invariant)**
$$\dot x = x + u, \qquad y = x$$

**B (nonlinear, time-varying)**
$$\dot x = t\,x + u, \qquad y = x^2$$
""", q="In B, which equation causes the nonlinearity?",
      a="Only the output y = x². The state equation is linear in x and u (but time-varying)."),

    S("1.1 State space", "The linear form", r"""
$$\dot{\mathbf x} = A(t)\,\mathbf x + B(t)\,\mathbf u$$
$$\mathbf y = C(t)\,\mathbf x + D(t)\,\mathbf u$$

| Matrix | Role | Size |
|---|---|---|
| $A$ | dynamics | $n\times n$ |
| $B$ | control | $n\times m$ |
| $C$ | output / sensor | $q\times n$ |
| $D$ | feed-forward | $q\times m$ |

All constant → **LTI**, a cornerstone of control theory.
"""),

    S("1.1 State space", "Linearization (preview)", r"""
Approximate a nonlinear model near an operating point $(\bar{\mathbf x}, \bar{\mathbf u})$ where $f(\bar{\mathbf x},\bar{\mathbf u})=0$:

$$\dot{\delta\mathbf x} \approx \underbrace{\frac{\partial f}{\partial \mathbf x}}_{A}\delta\mathbf x + \underbrace{\frac{\partial f}{\partial \mathbf u}}_{B}\delta\mathbf u$$

**Example.** Pendulum near $\theta=0$: $\sin\theta\approx\theta$, so $\ddot\theta \approx -\tfrac gL\theta$.

(The book treats this in chapter 3.)
""", q="Linearize the pendulum about the upright position θ = π.",
      a="With δ = θ − π, sin θ ≈ −δ, so δ'' ≈ +(g/L) δ. The sign flips: upright is unstable."),

    S("1.1 State space", "Higher-order ODE → first order", r"""
$$\theta^{(n)} + a_{n-1}\theta^{(n-1)} + \dots + a_1\dot\theta + a_0\theta = u$$

Stack the derivatives:

$$\mathbf x = \begin{bmatrix}\theta^{(n-1)} & \cdots & \dot\theta & \theta\end{bmatrix}^\top$$

Then $\dot x_1 = \theta^{(n)}$ (from the ODE), and $\dot x_{i+1} = x_i$.
"""),

    S("1.1 State space", "Companion form", r"""
$$\dot{\mathbf x} = \begin{bmatrix} -a_{n-1} & -a_{n-2} & \cdots & -a_1 & -a_0\\ 1 & 0 & \cdots & 0 & 0\\ 0 & 1 & \cdots & 0 & 0\\ \vdots & & \ddots & & \vdots\\ 0 & 0 & \cdots & 1 & 0\end{bmatrix}\mathbf x + \begin{bmatrix}1\\0\\0\\ \vdots\\0\end{bmatrix}u$$

First row is the ODE. The other rows are bookkeeping.
"""),

    S("1.1 State space", "Build a companion matrix", r"""
Third order: $\dddot\theta + a_2\ddot\theta + a_1\dot\theta + a_0\theta = u$.

Pick coefficients and check stability via the eigenvalues of $A$.
""", demo="companion"),

    S("1.1 State space", "Example: double integrator", r"""
Newton: $F = m\ddot s$, with $u = F$ and $\mathbf x = [s,\ \dot s]^\top$.

$$\dot{\mathbf x} = \begin{bmatrix}0&1\\0&0\end{bmatrix}\mathbf x + \begin{bmatrix}0\\ 1/m\end{bmatrix}u$$

Position = input integrated twice.
""", demo="double_integrator",
      q="With constant force F from rest, what is s(t)?",
      a="s(t) = F t² / (2m)."),

    # ------------------------------------------------------------------ 1.2
    S("1.2 Kinematics & dynamics", "Kinematics vs dynamics", r"""
| Kinematics | Dynamics |
|---|---|
| motion without forces | motion caused by forces |
| positions, velocities | forces, torques, mass |
| *a wheel cannot slide sideways* | *tire forces, gravity, drag* |

Kinematics gives **constraints**. Dynamics explains **what drives** motion.
""", q="'A robot elbow only bends 0 to 150 degrees.' Kinematic or dynamic?",
      a="Kinematic: a geometric limit, no forces involved."),

    S("1.2 Kinematics & dynamics", "Generalized coordinates", r"""
**Configuration:** the position of every point of the robot.

Described by **generalized coordinates** $\mathbf q(t)\in\mathbb R^{n_g}$. The choice is not unique.

The state is usually bigger:

$$\mathbf x = (\mathbf q,\ \dot{\mathbf q},\ \text{actuators, sensors, ...})$$
"""),

    S("1.2 Kinematics & dynamics", "Example: rolling wheel", r"""
An upright wheel on a plane:

$$\mathbf q = [x,\ y,\ \theta]^\top$$

$(x,y)$ is the contact point, $\theta$ the heading. Polar coordinates $(r,\varphi,\theta)$ work too.
""", demo="wheel_pose"),

    S("1.2 Kinematics & dynamics", "Kinematic constraints", r"""
$$\tilde a_i(\mathbf q, \dot{\mathbf q}) = 0, \qquad i = 1,\dots,k < n_g$$

**Pfaffian** constraints are linear in $\dot{\mathbf q}$:

$$\mathbf a_i^\top(\mathbf q)\,\dot{\mathbf q} = 0 \quad\Longleftrightarrow\quad A^\top(\mathbf q)\,\dot{\mathbf q} = \mathbf 0$$

with $A(\mathbf q)\in\mathbb R^{n_g\times k}$.
"""),

    S("1.2 Kinematics & dynamics", "Example: pendulum constraint", r"""
Point mass on a rigid rod of length $L$, $\mathbf q=[x,y]^\top$:

$$\tilde a = x^2+y^2-L^2 = 0$$

Differentiate:

$$2x\dot x + 2y\dot y = 0 \;\Rightarrow\; \mathbf a^\top = [2x,\ 2y]$$

Velocity is always perpendicular to the rod.
""", demo="pendulum_constraint"),

    S("1.2 Kinematics & dynamics", "Better coordinates", r"""
Use the angle $\theta$ from the downward vertical:

$$x = L\sin\theta, \qquad y = -L\cos\theta$$

The constraint holds automatically:

$$x^2 + y^2 = L^2(\sin^2\theta+\cos^2\theta) = L^2$$

One coordinate, **zero** constraints.
"""),

    S("1.2 Kinematics & dynamics", "Example: no side slip", r"""
Heading $\mathbf e_v = [\cos\theta, \sin\theta]^\top$, lateral $\mathbf e_\perp = [\sin\theta, -\cos\theta]^\top$.

No lateral velocity: $[\dot x,\dot y]\cdot\mathbf e_\perp = 0$

$$\dot x\sin\theta - \dot y\cos\theta = 0$$

Linear in $\dot{\mathbf q}$, so Pfaffian.
""", demo="noslip",
      q="At θ = 0, which velocity is forbidden?",
      a="The constraint becomes ẏ = 0: no motion along y."),

    S("1.2 Kinematics & dynamics", "Holonomic constraints", r"""
Expressible in $\mathbf q$ only:

$$\tilde a_i(\mathbf q) = 0$$

They confine $\mathbf q$ to a manifold of dimension $n_g - k$.

Every holonomic constraint has a Pfaffian form (chain rule):

$$\frac{d}{dt}\tilde a_i(\mathbf q) = \frac{\partial \tilde a_i}{\partial \mathbf q}\dot{\mathbf q} = \mathbf a_i^\top(\mathbf q)\,\dot{\mathbf q} = 0$$

A system with only such constraints is a **holonomic system**.
"""),

    S("1.2 Kinematics & dynamics", "Nonholonomic constraints", r"""
The converse fails. A Pfaffian constraint is holonomic only if it is **integrable**.

**Nonholonomic:** $\mathbf a^\top(\mathbf q)\dot{\mathbf q}=0$ is not the total derivative of any function of $\mathbf q$.

| | Holonomic | Nonholonomic |
|---|---|---|
| restricts velocities | yes | yes |
| restricts reachable $\mathbf q$ | yes | **no** |
| example | pendulum rod | rolling wheel |
"""),

    S("1.2 Kinematics & dynamics", "Parallel parking", r"""
A wheel cannot move sideways, **yet** it can end up sideways of where it started:

turn, drive, turn back, reverse.

That is why the no-slip constraint cannot be integrated into $\tilde a(x,y,\theta)=0$.
""", demo="parking"),

    S("1.2 Kinematics & dynamics", "Allowed velocities = null space", r"""
$\dot{\mathbf q}$ must lie in the null space of $A^\top(\mathbf q)$.

Wheel: $\mathbf a^\top = [\sin\theta,\ -\cos\theta,\ 0]$

$$\text{null}(\mathbf a^\top) = \text{span}\left\{\begin{bmatrix}\cos\theta\\ \sin\theta\\0\end{bmatrix},\ \begin{bmatrix}0\\0\\1\end{bmatrix}\right\}$$

Mode 1: roll forward. Mode 2: spin in place.
""", q="3 coordinates, 1 constraint: how many velocity directions?",
      a="3 − 1 = 2."),

    S("1.2 Kinematics & dynamics", "Kinematic models", r"""
Let the columns of $G(\mathbf q)$ span the null space of $A^\top(\mathbf q)$:

$$\dot{\mathbf q} = G(\mathbf q)\,\mathbf u, \qquad G\in\mathbb R^{n_g\times(n_g-k)}$$

Constraints hold for **any** input:

$$A^\top\dot{\mathbf q} = \sum_i \underbrace{A^\top \mathbf g_i}_{=0} u_i = \mathbf 0$$
"""),

    S("1.2 Kinematics & dynamics", "Example: wheel kinematic model", r"""
$$\begin{bmatrix}\dot x\\ \dot y\\ \dot\theta\end{bmatrix} = \begin{bmatrix}\cos\theta & 0\\ \sin\theta & 0\\ 0&1\end{bmatrix}\begin{bmatrix}u_1\\u_2\end{bmatrix}$$

$u_1$: forward speed. $u_2$: turn rate.
""", q="Evaluate q̇ for θ = 90°, u = (2, 0.5).",
      a="q̇ = (0, 2, 0.5): moving along +y while turning left."),

    S("1.2 Kinematics & dynamics", "Dynamics: Newton", r"""
Kinematics does not say what **generates** motion.

Point mass:

$$\mathbf F(\mathbf q,\dot{\mathbf q}) = m\,\ddot{\mathbf q}$$

State space form, $\mathbf x = (\mathbf q, \dot{\mathbf q})$:

$$\dot{\mathbf x} = \begin{bmatrix}\dot{\mathbf q}\\ \mathbf F/m\end{bmatrix}$$
"""),

    S("1.2 Kinematics & dynamics", "Example: mass-spring-damper", r"""
$$m\ddot x + c\dot x + kx = F_\text{ext}, \qquad k, c>0$$

Damping ratio $\zeta = \dfrac{c}{2\sqrt{km}}$

Models joint compliance, actuators, contact.
""", demo="spring"),

    S("1.2 Kinematics & dynamics", "Rigid bodies", r"""
All particles keep fixed relative positions, so only the **pose** of a body frame is needed: 3 translation + 3 rotation DOF.

| Orientation | Note |
|---|---|
| rotation matrix | 9 numbers, redundant, unambiguous |
| Euler angles | 3 numbers, three successive rotations |
| quaternion | 4 numbers, singularity-free |

Rotation (Euler's equation), $\mathbf H$ = angular momentum about the center of mass:

$$\mathbf M = \dot{\mathbf H}$$

Not valid for soft or flexible robots.
"""),

    S("1.2 Kinematics & dynamics", "Lagrangian method", r"""
Use energy instead of forces:

$$L(\mathbf q,\dot{\mathbf q}) = T(\mathbf q,\dot{\mathbf q}) - V(\mathbf q)$$

$$\frac{d}{dt}\frac{\partial L}{\partial \dot q_j} - \frac{\partial L}{\partial q_j} = Q_j, \qquad j=1,\dots,n_g$$

$Q_j$: non-conservative generalized forces (motors, friction). Gravity is already in $V$.
""", q="Apply it to a falling mass: T = ½mẏ², V = mgy.",
      a="d/dt(mẏ) − (−mg) = 0, so ÿ = −g."),

    S("1.2 Kinematics & dynamics", "Lagrange with constraints", r"""
$$\frac{d}{dt}\frac{\partial L}{\partial \dot q_j} - \frac{\partial L}{\partial q_j} = Q_j + \sum_{i=1}^k \lambda_i\, a_{ij}(\mathbf q)$$

$$\mathbf a_i^\top(\mathbf q)\,\dot{\mathbf q} = 0, \qquad i=1,\dots,k$$

$\lambda_i$: Lagrange multipliers (they scale the constraint forces).

$n_g+k$ equations, $n_g+k$ unknowns.
"""),

    S("1.2 Kinematics & dynamics", "Pendulum ①: Newton, Cartesian", r"""
Rod force $F_r = mg\cos\theta + \dfrac{mv^2}{L}$, gravity $mg$ downward, $v^2 = \dot x^2+\dot y^2$.

$$m\ddot x = -F_r\sin\theta, \qquad m\ddot y = F_r\cos\theta - mg$$

Substitute $\sin\theta = x/L$, $\cos\theta=-y/L$:

$$\ddot x = \frac{gxy - xv^2}{L^2}, \qquad \ddot y = -\frac{gx^2+yv^2}{L^2}$$
"""),

    S("1.2 Kinematics & dynamics", "Pendulum ②: Lagrange, Cartesian", r"""
$T = \tfrac m2(\dot x^2+\dot y^2)$, $V = mgy$, constraint $x\dot x+y\dot y=0$:

$$m\ddot x = \lambda x, \qquad m\ddot y + mg = \lambda y$$

Differentiate the constraint: $x\ddot x + y\ddot y + v^2 = 0$. Substitute:

$$\lambda = \frac{m}{L^2}\,(gy - v^2)$$

Back in: same equations as ①.
""", q="Compute λ at rest at the bottom (y = −L). What is its meaning?",
      a="λ = −mg/L. The force on the mass is λ(x, y) = (0, mg): the rod holds the weight."),

    S("1.2 Kinematics & dynamics", "Pendulum ③: Newton-Euler, polar", r"""
About the pivot:

$$M = -mgL\sin\theta, \qquad H = mL^2\dot\theta$$

$M = \dot H$ gives

$$\ddot\theta = -\frac gL\sin\theta$$

$mL^2$ is the moment of inertia, the rotational analogue of mass.
"""),

    S("1.2 Kinematics & dynamics", "Pendulum ④: Lagrange, polar", r"""
$$T = \tfrac12 mL^2\dot\theta^2, \qquad V = -mgL\cos\theta$$

$$\frac{d}{dt}(mL^2\dot\theta) + mgL\sin\theta = 0$$

$$\boxed{\ddot\theta = -\frac gL\sin\theta}$$

**Lesson:** good coordinates remove constraints and shrink the model.
""", demo="pendulum"),

    # ------------------------------------------------------------------ 1.3
    S("1.3 Wheeled robots", "Unicycle model", r"""
The rolling wheel with $u=(v,\omega)$:

$$\dot x = v\cos\theta, \qquad \dot y = v\sin\theta, \qquad \dot\theta = \omega$$

Low fidelity but cheap: good for early design and planning.
""", demo="unicycle",
      q="Constant v and ω ≠ 0 trace what curve? Radius?",
      a="A circle of radius v/|ω|."),

    S("1.3 Wheeled robots", "Differential drive: setup", r"""
Two driven wheels (radius $r$, axle width $L$) plus a passive caster.

Wheel centers:

$$\mathbf p_l = \begin{bmatrix}x-\frac L2\sin\theta\\ y+\frac L2\cos\theta\end{bmatrix}, \quad \mathbf p_r = \begin{bmatrix}x+\frac L2\sin\theta\\ y-\frac L2\cos\theta\end{bmatrix}$$

No slip: $\dot{\mathbf p}_l^\top\mathbf e_\perp = 0$ and $\dot{\mathbf p}_r^\top\mathbf e_\perp = 0$.

Both reduce to $\dot x\sin\theta - \dot y\cos\theta = 0$ (one is redundant).
"""),

    S("1.3 Wheeled robots", "Differential drive: inputs", r"""
Wheel speeds: $v_l = r\omega_l$, $v_r = r\omega_r$.

$$v = \frac{v_l+v_r}{2} = \frac r2(\omega_l+\omega_r)$$

$$\omega = \frac{v_r-v_l}{L} = \frac rL(\omega_r-\omega_l)$$
""", q="r = 0.1 m, L = 0.5 m, ωl = 5, ωr = 10 rad/s. Find v and ω.",
      a="v = 0.05·15 = 0.75 m/s, ω = 0.2·5 = 1 rad/s."),

    S("1.3 Wheeled robots", "Differential drive: model", r"""
$$\begin{bmatrix}\dot x\\ \dot y\\ \dot\theta\end{bmatrix} = \begin{bmatrix}\frac r2\cos\theta & \frac r2\cos\theta\\ \frac r2\sin\theta & \frac r2\sin\theta\\ \frac rL & -\frac rL\end{bmatrix}\begin{bmatrix}\omega_r\\ \omega_l\end{bmatrix}$$

Note the input order: **right first**.
""", demo="diffdrive"),

    S("1.3 Wheeled robots", "Dynamic extension", r"""
Kinematic models assume you set velocities instantly. Real motors cannot.

Add an integrator: $v$ becomes a state, input is $(\omega, a)$.

$$\frac{d}{dt}\begin{bmatrix}x\\y\\ \theta\\ v\end{bmatrix} = \begin{bmatrix}v\cos\theta\\ v\sin\theta\\ \omega\\ a\end{bmatrix}$$

Now acceleration limits can be modeled.
""", q="How would you also limit how fast the turn rate changes?",
      a="Add ω as a state too, with angular acceleration α as the input: ω̇ = α."),

    S("1.3 Wheeled robots", "Bicycle (simple car) model", r"""
Merge each wheel pair into one. Reference point: rear axle. Wheelbase $L$, steering angle $\phi$.

$$\dot x = v\cos\theta, \quad \dot y = v\sin\theta, \quad \dot\theta = \frac vL\tan\phi$$

$\mathbf u = (v,\phi)$. Turn radius $R = L/\tan\phi$.
""", demo="bicycle",
      q="Can this car rotate in place?",
      a="No. v = 0 forces θ̇ = 0, unlike the unicycle."),

    # ------------------------------------------------------------------ 1.4
    S("1.4 Simulation", "Initial value problem", r"""
Simulation = approximately solving

$$\dot{\mathbf x} = h(\mathbf x, t), \qquad \mathbf x(t_0)=\mathbf x_0, \qquad h(\mathbf x,t) = f(\mathbf x, \mathbf u(t))$$

$\mathbf u$ may be open-loop $\mathbf u(t)$ or computed from the state.

A unique solution exists if $h$ is Lipschitz in $\mathbf x$ and continuous in $t$.
"""),

    S("1.4 Simulation", "Discretize time", r"""
$$\mathbf x(t) = \mathbf x(t_0) + \int_{t_0}^t h(\mathbf x(\tau),\tau)\,d\tau$$

Split over a grid $t_0<t_1<\dots<t_N=t$:

$$\mathbf x(t) = \mathbf x(t_0) + \sum_{k=0}^{N-1}\int_{t_k}^{t_{k+1}} h(\mathbf x(\tau),\tau)\,d\tau$$

Each method is a different way to approximate one small integral.
"""),

    S("1.4 Simulation", "Euler method", r"""
Hold the slope constant over the step:

$$\mathbf x_{k+1} = \mathbf x_k + \Delta t\, h(\mathbf x_k, t_k)$$

1 evaluation per step. Local error $O(\Delta t^2)$.

**Example.** $\dot x = x$, $x_0=1$, $\Delta t = 0.5$: $x_1 = 1.5$ (exact $e^{0.5}\approx1.6487$).
""", q="Take one more Euler step. What is x₂, and the exact x(1)?",
      a="x₂ = 1.5 + 0.5·1.5 = 2.25. Exact: e ≈ 2.718."),

    S("1.4 Simulation", "Midpoint method", r"""
Half an Euler step, then use the slope **there**:

$$\mathbf k_1 = h(\mathbf x_k, t_k)$$
$$\mathbf x_{k+1} = \mathbf x_k + \Delta t\, h\!\left(\mathbf x_k + \tfrac{\Delta t}{2}\mathbf k_1,\; t_k+\tfrac{\Delta t}{2}\right)$$

2 evaluations. Local error $O(\Delta t^3)$.

**Example.** $\dot x = x$: $x_1 = 1 + 0.5\,(1.25) = 1.625$.
"""),

    S("1.4 Simulation", "Runge-Kutta 4", r"""
$$\mathbf x_{k+1} = \mathbf x_k + \frac{\Delta t}{6}(\mathbf k_1+2\mathbf k_2+2\mathbf k_3+\mathbf k_4)$$

$$\begin{aligned}
\mathbf k_1 &= h(\mathbf x_k, t_k)\\
\mathbf k_2 &= h(\mathbf x_k+\tfrac{\Delta t}{2}\mathbf k_1,\ t_k+\tfrac{\Delta t}{2})\\
\mathbf k_3 &= h(\mathbf x_k+\tfrac{\Delta t}{2}\mathbf k_2,\ t_k+\tfrac{\Delta t}{2})\\
\mathbf k_4 &= h(\mathbf x_k+\Delta t\,\mathbf k_3,\ t_k+\Delta t)
\end{aligned}$$

4 evaluations. Local error $O(\Delta t^5)$.
""", q="For ẋ = x, x₀ = 1, Δt = 0.5, compute x₁.",
      a="k = 1, 1.25, 1.3125, 1.65625. x₁ = 1 + (0.5/6)(7.78125) = 1.6484 (exact 1.6487)."),

    S("1.4 Simulation", "Compare the integrators", r"""
The book's test problem:

$$\dot x = x\sin^2 t,\quad x(0)=1 \;\Rightarrow\; x(t) = \exp\!\frac{t-\sin t\cos t}{2}$$
""", demo="integrators"),

    S("1.4 Simulation", "Local vs global error", r"""
| Method | Evals/step | Local | Global |
|---|---|---|---|
| Euler | 1 | $O(\Delta t^2)$ | $O(\Delta t)$ |
| Midpoint | 2 | $O(\Delta t^3)$ | $O(\Delta t^2)$ |
| RK4 | 4 | $O(\Delta t^5)$ | $O(\Delta t^4)$ |

Global error accumulates over $\sim 1/\Delta t$ steps, losing one order. (The global column is an addition to the chapter.)
""", q="Halving Δt reduces RK4's global error by about what factor?",
      a="2⁴ = 16."),

    # ------------------------------------------------------------------ Wrap up
    S("Wrap up", "Cheat sheet", r"""
- $\dot{\mathbf x}=f(\mathbf x,\mathbf u)$, $\mathbf y = h(\mathbf x,\mathbf u)$
- LTI: $\dot{\mathbf x}=A\mathbf x+B\mathbf u$
- Pfaffian: $A^\top(\mathbf q)\dot{\mathbf q}=0$
- Kinematic model: $\dot{\mathbf q}=G(\mathbf q)\mathbf u$, $A^\top G = 0$
- Lagrange: $\frac{d}{dt}\partial_{\dot q}L - \partial_q L = Q + A\lambda$
- Unicycle: $(v\cos\theta,\ v\sin\theta,\ \omega)$
- Car: $\dot\theta = \frac vL\tan\phi$
- Euler → Midpoint → RK4: more evaluations, more accuracy
"""),

    S("Wrap up", "Self-test", r"""
1. What makes a set of variables a *state*?
2. Is $\ddot\theta = -\sin\theta$ linear? Time-invariant?
3. Why is no-slip nonholonomic?
4. Derive $G(\mathbf q)$ for the unicycle.
5. Why use RK4 over Euler?
""", q="Show answers",
      a="1) With future inputs, it determines the future. 2) Nonlinear, time-invariant. 3) It is not integrable to a function of q. 4) A basis of null([sin θ, −cos θ, 0]). 5) Far smaller error for a given step, usually worth 4 evaluations."),
]
