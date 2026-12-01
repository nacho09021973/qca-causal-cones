# Dispersive-horizon communication by localized emission

**Frozen contract.** Initial status OPEN. NOVELTY = OPEN.
Branch `research/dispersive-horizon-channels`. Reference `dc9ef32`,
preregistration parent `8ef1b2c3f7a04285b75158cf79b2f61d99e69448`.
The user authorized freezing with the addition of control B′. Execution
requires a separate user decision.

## 1. Known, question and scope

Use the full one-particle, two-component walk $U_L=L_-W^2$ of the
[three-step transfer report](../reports/2026-11-26--dispersive-horizon-three-step-transfer.md)
with $t_L(x)=3/8+\tanh(x/L)/16$. The [turning-point conjecture, §§3–5](DISPERSIVE_HORIZON_TURNING_POINT_CONJECTURE.md)
specifies stationary channels and the cubic local expansion. The
[auxiliary passage gate](DISPERSIVE_HORIZON_AUXILIARY_PASSAGE_GATE.md) concerns
unit-flux stationary incidence between moving frozen leads. This protocol
asks whether strictly interior preparation with a declared long-wave
resolution produces a detectable bit outside the horizon.

The [infrared corona protocol, §3](https://github.com/nacho09021973/qca-causal-cones/blob/3774c0f/papers/ir-corona-operational-response-draft.md#3-the-infrared-protocol-and-strict-separation-from-gamma)
fixes Alice's resources, Bob's region and a response observable up front.
Here the messages are vacuum and one particle with compact position support.
The first phase tests the contrast between two emitter scales in a scalar
initial-value problem.

## 2. Preparation and resolution

Use only $\ell_1=L^{1/3}$ and $\ell_2=L^{1/2}$. At step zero Alice
selects the vacuum or the normalized lattice state
\[
  \psi_{L,f}(x)=N_{L,f}^{-1}f(x/\ell_j)u_+(t_L(x)),
  \qquad N_{L,f}^2=\sum_{x\in\mathbb Z}|f(x/\ell_j)|^2 .
\]
Here $f\in C_c^\infty((-2,-1))$ is nonzero and fixed independently of $L$.
Allow a factor $e^{-iq_0 x/\ell_j}$ by absorbing it into $f$, for fixed
$q_0$. A carrier $k\asymp L^{-1/4}$ at $\ell_2$ is outside the experiment.

Fix $u_+(t)$ as the unit eigenvector of
$V(t)=-i\partial_k U(k;t)|_{k=0}$ on the simple eigenvalue $8t-3$.
Use a smooth phase chosen by parallel transport in $t$ from a fixed
unit eigenvector at $3/8$. The two velocity eigenvalues differ by
$16t-4>0$ on the profile. This sitewise multiplication preserves
support. Both states restrict to the vacuum in the exterior at step zero.

Take the unitary Fourier transform with reconstruction by $e^{-ikx}$
and $k\in[-\pi,\pi)$. Admission requires, for every integer $M\ge1$,
\[
 \int_{\ell_j|k|>K}\|\widehat\psi_{L,f}(k)\|^2\,dk
 \le C_{M,f}(1+K)^{-2M}\qquad(K\ge1)
\]
uniformly for sufficiently large $L$. The proof should use the
$M$-th lattice difference bound $O_f(\ell_j^{-M})$ in normalized
$\ell^2$, the multiplier $|e^{-ik}-1|\ge 2|k|/\pi$ in the
Brillouin zone, and $N_{L,f}\sim\ell_j^{1/2}\|f\|_2$.
Use the analogous Sobolev tail bound for $f/\|f\|_2$ in the scalar model.

## 3. First phase — scalar exit from the layer

Use $H_{\rm loc}=\kappa\{x,k\}/(2L)+\gamma k^3$ with
$k=i\partial_x$, $\kappa=1/2$, $\gamma=35/32$ and evolution
$e^{inH_{\rm loc}}$. The scalar initial state in $x$ is
$\ell_j^{-1/2} f(x/\ell_j)/\|f\|_2$. In $z=x/\ell_j$,
$\tau=n/L$ and $q=i\partial_z$, the generator in the exponential
is $h_j=\kappa\{z,q\}/2+\gamma\lambda_j q^3$, where
$\lambda_j=L/\ell_j^3$. Thus $\lambda_1=1$ and
$\lambda_2=L^{-1/2}$.

**Convention and readout check for freezing.** The Fourier convention
gives $q e^{-ipz}=p e^{-ipz}$, so
$i\kappa\{z,q\}/2=-\kappa(z\partial_z+1/2)$.
The pure dilation takes an initial coordinate $z_0$ to
$e^{\kappa\tau}z_0$. With $R_L=L^{1/2}$ and the common time
\[
 I_L=[R_L,2R_L],\qquad
 m_L=\left\lfloor\frac{L}{\kappa}\log(R_L/\ell_1)\right\rfloor ,
\]
the pullback of $I_L$ under $x=\ell_j e^{\kappa m_L/L}z_0$
is $[a_{L,j},2a_{L,j}]$, where
$a_{L,j}=(\ell_1/\ell_j)e^{O(1/L)}$.
For $j=1$ this approaches $[1,2]$. For $j=2$ it stays on the
positive side and shrinks toward zero. Also $L^{1/3}\ll R_L\ll L$.
These facts fix the common readout before the propagation test.

**Required proof after freezing.** On normalizable packets establish
the exact factorization into the unitary dilation $D_\tau$ followed
in the moving coordinate by cubic Fourier evolution. Use
$D_\tau^{-1}qD_\tau=e^{-\kappa\tau}q$ and track operator order
and the sign of the cubic phase with $e^{+inH_{\rm loc}}$.
Determine its effective time and prove a bound by $C\lambda_j$
uniformly for $	au\ge0$, including $	au=m_L/L$.
Use this representation to decide both tests for the squared norm
of the scalar state restricted to $I_L$ at $m_L$.

- **A — existence at $\ell_1$.** Prove positive liminf for at least
  one fixed admissible $f$. An admissible existence proof is to
  show that the limiting cubic propagator from $(-2,-1)$ to
  $(1,2)$ has a nonzero kernel on some open subrectangle, then use
  a smooth test profile and norm convergence on the moving readout.
- **B — suppression in $I_L$ at $\ell_2$ and $m_L$.** Prove convergence to zero for
  every fixed admissible $f$, with a bound on the full packet.
  One route is the $L^2$ difference between the cubic evolution
  and the identity using $|e^{isq^3}-1|\le |s||q|^3$ and $f\in H^3$,
  or a low-momentum estimate with the remaining Fourier tail bounded
  explicitly. The initial packet has zero mass on the positive
  pullback interval.
- **B′ — total exterior mass at $\ell_2$ and $m_L$.** As an additional
  scalar control, determine whether
  $\|\mathbf1_{(0,\infty)}e^{im_LH_{\rm loc}}\psi^{\rm loc}_{L,2,f}\|_2^2\to0$
  for every fixed admissible $f$, where $\psi^{\rm loc}_{L,2,f}$ is the
  normalized scalar initial state in $x$ defined above. The dilation
  preserves the positive half-line, so test the full positive half-line
  in the moving coordinate, accounting for the momentum tails. This
  control implies B if proved. Record its outcome separately.

The scalar proof uses the local linear velocity model throughout.
Its accuracy for the discrete walk up to the intermediate readout is
a later matching question. The test uses neither (C3) nor a stationary
logistic transition coefficient as a detection probability.

## 4. Closure and later discrete objective

- **PASS** for the scalar contrast if A and B are both proved.
  The evidence required to advance is a strictly positive lower bound
  for a specified witness or a proved existence class in A, together
  with a vanishing bound on the mass in the declared window for every
  fixed profile in B. A and B alone decide the protocol. If B is proved
  without B′ being proved, the suppression conclusion is restricted to
  the window and instant of B.
- **COUNTEREXAMPLE_VERIFIED** if A or B is disproved. Abandon the
  contrast as stated and record the mechanism and which test fails.
- **OPEN** if a proof is incomplete. Record the missing inequality
  and the strongest bound available.

A scalar PASS justifies proposing a separate discrete phase. On the full
tanh walk, the eventual readout is a single measurement of presence
in $[L,2L]$ with both messages equiprobable. Its probability contrast
is
\[
 p_L(f)=\|\mathbf1_{[L,2L]}U_L^{n_L}\psi_{L,f}\|^2 ,
\]
since vacuum yields no click. Predeclare a common integer $n_L$ for
both scales before evaluating $p_L$, after estimating arrival and
arrival-time spread. $L\log L$ is the candidate scale. The discrete
phase must establish preparation-to-layer matching, transport to Bob,
and control of other channels and momentum tails. Intermediate mass
alone leaves $p_L$ open.

The dispersive broadening of the horizon has prior art, including
[Coutant and Parentani, arXiv:1402.2514](https://arxiv.org/abs/1402.2514).
The candidate contribution is a detection law for strictly interior
preparation, a declared resolution and one exterior readout.
**NOVELTY = OPEN.**
