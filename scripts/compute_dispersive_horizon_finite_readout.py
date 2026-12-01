#!/usr/bin/env python3
"""Finite detector readings for the inhomogeneous six-coin horizon walk."""

import argparse
import csv
import math
from pathlib import Path

import numpy as np


DEFAULT_LENGTHS = (16, 24, 32, 40, 48, 64, 80, 96, 128)
PADDING = 8
NORM_TOLERANCE = 5e-12


def envelope(z, profile):
    """Both profiles have strictly interior support in the rescaled coordinate."""
    values = np.zeros_like(z)
    if profile == "bump":
        radius = 4 * (z + 1.5)
        inside = np.abs(radius) < 1
        values[inside] = np.exp(-1 / (1 - radius[inside] ** 2))
    else:
        radius = z + 3
        inside = np.abs(radius) < 2
        values[inside] = np.exp(-radius[inside] ** 2 / 2)
    return values


def angles(sites, length):
    return np.arccos(np.sqrt(3 / 8 + np.tanh(sites / length) / 16))


def make_coins(theta):
    # Precompute exact-rule coefficients at the sites of departure.
    return tuple((np.cos(beta), np.sin(beta)) for beta in (-2 * theta, theta, theta))


def step(state, coins):
    """Apply W twice, then L_-. Slices implement open boundaries."""
    for cosine, sine in coins + coins:
        up, down = state
        shifted = np.zeros_like(state)
        shifted[0, 1:] = (cosine * up - sine * down)[:-1]
        shifted[1, :-1] = (sine * up + cosine * down)[1:]
        state = shifted
    result = np.zeros_like(state)
    result[:, :-1] = state[:, 1:]
    return result


def reference_step(state, left, length):
    """Independent sparse scatter by source site for the orientation check."""
    support = np.flatnonzero(np.any(state != 0, axis=0))
    field = {left + j: tuple(state[:, j]) for j in support}
    for factor in (-2, 1, 1, -2, 1, 1):
        next_field = {}
        for site, (up, down) in field.items():
            theta = math.acos(math.sqrt(3 / 8 + math.tanh(site / length) / 16))
            cosine, sine = math.cos(factor * theta), math.sin(factor * theta)
            next_field.setdefault(site + 1, [0, 0])[0] += cosine * up - sine * down
            next_field.setdefault(site - 1, [0, 0])[1] += sine * up + cosine * down
        field = next_field
    result = np.zeros_like(state)
    for site, spinor in field.items():
        result[:, site - 1 - left] = spinor
    return result


def check_update():
    sites = np.arange(-26, 27)
    state = np.zeros((2, sites.size), dtype=np.complex128)
    state[:, 24:29] = [[1j, 2, -3j, 4, 1], [1, -2j, 3, 0, 1j]]
    state /= np.linalg.norm(state)
    coins = make_coins(angles(sites, 16))
    reference = state.copy()
    for _ in range(3):
        state = step(state, coins)
        reference = reference_step(reference, int(sites[0]), 16)
        np.testing.assert_allclose(state, reference, rtol=0, atol=2e-14)
    # Verify both extreme displacements on a state that excites both spins.
    impulse = np.zeros_like(state)
    impulse[:, 26] = 1 / math.sqrt(2)
    nonzero = sites[np.any(step(impulse, coins) != 0, axis=0)]
    if (nonzero[0], nonzero[-1]) != (-7, 5):
        raise AssertionError("unexpected one-step causal support")


def norm_squared(state):
    return float(np.sum(np.abs(state) ** 2))


def readout(length, width, time, profile, polarization, window):
    candidates = np.arange(math.floor(-5 * width), 0)
    weights = envelope(candidates / width, profile)
    support = candidates[weights != 0]
    if support.size == 0:
        raise ValueError(f"empty sampled {profile}, L={length}, width={width}")

    # The full-step support can expand by seven sites left and five right.
    # Eight extra sites cover every intermediate substep, including W²
    # before the global left shift. The window itself is included as well.
    left = min(int(support[0]) - 7 * time, window[0]) - PADDING
    right = max(int(support[-1]) + 5 * time, window[1]) + PADDING
    sites = np.arange(left, right + 1)
    theta = angles(sites, length)
    coins = make_coins(theta)
    weights = envelope(sites / width, profile)
    if polarization == "equal":
        state = np.stack((weights, weights)) / math.sqrt(2)
    elif polarization == "outgoing":
        state = np.stack((weights * np.cos(theta), weights * np.sin(theta)))
    else:
        state = np.stack((weights, np.zeros_like(weights)))

    state /= math.sqrt(norm_squared(state))
    max_drift = 0.0
    for instant in range(1, time + 1):
        state = step(state, coins)
        drift = abs(norm_squared(state) - 1.0)
        if not math.isfinite(drift) or drift > NORM_TOLERANCE:
            raise FloatingPointError(f"norm drift {drift} at step {instant} for L={length}")
        if np.any(state[:, [0, -1]] != 0):
            raise AssertionError(f"state reached the padded grid edge at L={length}")
        max_drift = max(max_drift, drift)

    detector = slice(window[0] - left, window[1] - left + 1)
    return norm_squared(state[:, detector]), max_drift, sites.size


def results(lengths, profile, polarizations):
    for length in lengths:
        if length < 2:
            raise ValueError("L must be an integer of at least two")
        time = math.floor((length / 3) * math.log(length))
        window = (math.isqrt(length - 1) + 1, math.isqrt(4 * length))
        narrow, wide = length ** (1 / 3), math.sqrt(length)
        for polarization in polarizations:
            p_narrow, drift_narrow, sites_narrow = readout(
                length, narrow, time, profile, polarization, window)
            p_wide, drift_wide, sites_wide = readout(
                length, wide, time, profile, polarization, window)
            yield dict(
                L=length, m_L=time, profile=profile, polarization=polarization,
                detector_left=window[0], detector_right=window[1],
                ell_1_3=narrow, P_1_3=p_narrow, ell_1_2=wide, P_1_2=p_wide,
                delta_P=p_narrow - p_wide, norm_drift_1_3=drift_narrow,
                norm_drift_1_2=drift_wide, grid_sites_1_3=sites_narrow,
                grid_sites_1_2=sites_wide,
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lengths", nargs="+", type=int, default=DEFAULT_LENGTHS)
    parser.add_argument("--profile", choices=("bump", "gaussian"), default="bump")
    parser.add_argument("--polarizations", nargs="+",
                        choices=("equal", "outgoing", "up"), default=("equal", "outgoing"))
    parser.add_argument("--csv", type=Path, help="Save full numerical results as CSV")
    args = parser.parse_args()
    check_update()
    rows = list(results(args.lengths, args.profile, args.polarizations))
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    print("polarization     L   m_L   ell_1/3       P_1/3   ell_1/2       P_1/2     delta_P")
    for row in rows:
        print("{polarization:12s} {L:5d} {m_L:5d} {ell_1_3:9.4f} {P_1_3:11.8f}"
              " {ell_1_2:9.4f} {P_1_2:11.8f} {delta_P:11.8f}".format(**row))
    max_drift = max(max(row["norm_drift_1_3"], row["norm_drift_1_2"]) for row in rows)
    print(f"Max per-step absolute norm-squared drift: {max_drift:.3e}")


if __name__ == "__main__":
    main()
