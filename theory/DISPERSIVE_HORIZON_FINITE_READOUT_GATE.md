# Finite-L localized-emission readout

Status OPEN. User-authorized numerical experiment. Parent e2d903b.
The [exact walk](../reports/2026-11-26--dispersive-horizon-three-step-transfer.md)
and [intermediate readout](DISPERSIVE_HORIZON_INTERMEDIATE_READOUT_GATE.md)
fix the rule, the interval and the time. The question is the signed
finite-size contrast for L in {16,24,32,40,48,64,80,96,128}.

Use the frozen compact bump for both scales, with a configurable
compact Gaussian alternative. Report equal real spin amplitudes
as requested and, separately, the frozen outgoing spinor for the
same bump. Read the closed integer window at floor((L/3) log L).
Embed the entire finite causal support with extra padding, without
periodic wrapping. Check norm conservation at every step. Verify a
small instance through an independent site-by-site apply. Retain the
implementation and measured probabilities with provenance.

If either discrete sample is empty, the norm check fails, or the
independent update disagrees, stop interpreting the affected run.
The finite data describe the measured contrast at the declared L
values. They do not decide convergence or an experimental threshold.
