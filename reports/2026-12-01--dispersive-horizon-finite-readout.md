# Finite-L localized-emission readout

Preregistration d8e265908438b52fa3592859242d9a8dfdae874f.
Implementation 72cf61a6f934cf41da2b47444f4e9e02e52024a9.
Author numerical diagnostic. NOVELTY = OPEN.

Run from the branch root with Python 3.12.3 and NumPy 1.26.4.

```sh
python3 -B scripts/compute_dispersive_horizon_finite_readout.py \
  --csv reports/2026-12-01--dispersive-horizon-finite-readout.csv
```

[Full CSV](2026-12-01--dispersive-horizon-finite-readout.csv).
SHA-256 b502f3640c733abc5d44a27d4f6c85a0fdb884ac4401965a66a706065a14773f.

The default bump is the fixed witness of the intermediate readout contract.
The equal case uses the real spinor (1,1)/sqrt(2) at every site. The outgoing
case uses the sitewise spinor (cos theta, sin theta). Each sampled state is
normalized independently at time zero. The update uses real float64
arithmetic and exact-rule departures, with no spatial or time continuum
approximation. The finite grid contains the initial support enlarged by
the full microscopic cone [−7m_L,5m_L], the detector and eight padding
sites at each end. Open shifts introduce no wraparound.

The independent sparse source-site comparison passed for three updates
on a complex spinor, and both extreme one-step displacements were
verified. All production updates passed the per-step squared-norm check.
The largest observed absolute drift was 3.109e-15, below the preset
5e-12 cutoff. No state reached the padded endpoints.

Delta P is negative at all nine declared L in both polarizations and
is nonmonotone. At L=128 it is −0.01191870 for equal spin amplitudes and
−0.01429889 for the outgoing spinor. The largest absolute contrast is
at L=80 in both cases. The finite data do not determine the asymptotic
limit. They yield no separation of 0.05 in this readout at the sampled
sizes. The equal-amplitude case and the outgoing-branch case are
different preparations, so only the latter uses the frozen analytic
polarization. No asymptotic or experimental-threshold verdict follows.
