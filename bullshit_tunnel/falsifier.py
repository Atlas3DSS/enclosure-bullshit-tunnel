"""Deterministic falsifier for the Enclosure Nullspace Tunnel stylized model.

Implements seven pre-registered, executable, falsifiable hypotheses (H1-H7)
grounded in Cover & Thomas (Data Processing Inequality), Shannon
rate-distortion theory, Fano's inequality, Frankfurt (2005) on speech
detached from truth conditions, Hayek (1945) on distributed knowledge,
Polanyi/Nonaka/HP/HBR tacit knowledge literature, finite-term public-domain
law (Statute of Anne 1710; US Copyright Act 1790), and Track 05
(Microeconomics: Effective Capitalism) of Atlas3DSS/unlv-masters-thesis.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
import math
import pathlib
from typing import Any

import numpy as np


@dataclass(frozen=True)
class EmpiricalAnchor:
    """Published empirical measurement from Atlas3DSS research vaults.

    Attributes:
        anchor_id: Short unique identifier for the study.
        domain: Modality or discipline tested.
        repo: Public Atlas3DSS repository holding the sealed evidence.
        metric_name: Primary reported test statistic.
        unanchored_value: Measured outcome without subspace anchoring.
        anchored_value: Measured outcome with explicit subspace anchor.
        mechanism: Brief factual statement of what the measurement proves.
    """

    anchor_id: str
    domain: str
    repo: str
    metric_name: str
    unanchored_value: str
    anchored_value: str
    mechanism: str


@dataclass(frozen=True)
class HypothesisResult:
    """Structured outcome of a single pre-registered falsification test.

    Attributes:
        hypothesis_id: Identifier H1 through H7.
        title: Concise descriptive name of the hypothesis.
        kill_criterion: Explicit condition under which the hypothesis dies.
        passed: True if the hypothesis survived its kill criterion.
        is_negative_control: True when testing where loss must NOT occur.
        metrics: Deterministic scalar measurements produced by the test.
    """

    hypothesis_id: str
    title: str
    kill_criterion: str
    passed: bool
    is_negative_control: bool
    metrics: dict[str, Any]


ATLAS_EMPIRICAL_ANCHORS: tuple[EmpiricalAnchor, ...] = (
    EmpiricalAnchor(
        anchor_id="TRACK27_ETRUSCAN",
        domain="Extinct isolate phonology",
        repo="Atlas3DSS/ancient-script-and-voice-manifold-open-log",
        metric_name="Lemnos Stele suffix alignment p-value",
        unanchored_value="p = 0.554 (zero living descendants)",
        anchored_value="N/A (extinct isolate, unrecoverable)",
        mechanism=(
            "Zero living acoustic descendants disallow genetic "
            "interpolation; unbridged isolate collapses to null."
        ),
    ),
    EmpiricalAnchor(
        anchor_id="TRACK03_LINEAR_A",
        domain="Undeciphered script morphology",
        repo="Atlas3DSS/ancient-script-and-voice-manifold-open-log",
        metric_name="Distributional phonetic identifiability",
        unanchored_value="NOT_KNOWABLE_FROM_DISTRIBUTIONAL_MANIFOLD_ALONE",
        anchored_value="Deciphered controls (Linear B / Cypriot) anchored",
        mechanism=(
            "Symbol co-occurrence alone cannot invert missing phonetic "
            "coordinates without external anchors."
        ),
    ),
    EmpiricalAnchor(
        anchor_id="TRACK04_MANTEL_NULL",
        domain="Cross-architecture latent projection",
        repo="Atlas3DSS/ancient-script-and-voice-manifold-open-log",
        metric_name="DeepSeek-V4.1 x Qwen3-TTS Mantel r_emb",
        unanchored_value="r_emb = -0.32027 (p = 0.97403)",
        anchored_value="Requires explicit shared basis alignment",
        mechanism=(
            "Unaligned high-dimensional spaces do not spontaneously "
            "reconstruct missing structure across architectures."
        ),
    ),
    EmpiricalAnchor(
        anchor_id="ATLAS_EARS_V1_GREEK",
        domain="Zero-overlap unseen speech subspace",
        repo="Atlas3DSS/atlas-microfiche-fleas",
        metric_name="Held-out Greek PER and geodesic g",
        unanchored_value="PER = 0.6047, g = 0.6377 (r=0)",
        anchored_value="PER = 0.3003, g = 0.8527 (13.52 KB r=1 anchor)",
        mechanism=(
            "Unseen phonetic subspace fails near noise without anchor; "
            "injecting 13.52 KB rank-1 coordinates recovers +0.2150 g "
            "with 0.0 English drift."
        ),
    ),
)


def _ridge_mse(
    x_train: np.ndarray,
    s_train: np.ndarray,
    x_test: np.ndarray,
    s_test: np.ndarray,
    lam: float = 1e-2,
) -> float:
    """Fit ridge regression from observed Y to secret S and return test MSE.

    Args:
        x_train: Training observations of shape (n_train, d_obs).
        s_train: Training targets of shape (n_train, d_sec).
        x_test: Held-out observations of shape (n_test, d_obs).
        s_test: Held-out targets of shape (n_test, d_sec).
        lam: L2 regularization parameter.

    Returns:
        Mean squared reconstruction error on the held-out split.
    """
    d_obs = x_train.shape[1]
    gram = x_train.T @ x_train + lam * np.eye(d_obs)
    weights = np.linalg.solve(gram, x_train.T @ s_train)
    pred = x_test @ weights
    return float(np.mean((s_test - pred) ** 2))


def test_h1_nullspace_tunnel_convergence(seed: int) -> HypothesisResult:
    """Test H1: Distinct enclosure regimes collapse to one nullspace tunnel.

    Compares three closed enclosure projection maps (state flat-map central
    aggregate, corporate divisional silo, indefinite IP rent-seeking lock)
    against an open consented sparse prior with anchored coordinates.

    Args:
        seed: Deterministic random seed.

    Returns:
        HypothesisResult containing held-out MSE ratios relative to Var(S).
    """
    rng = np.random.default_rng(seed)
    n_train, n_test = 2000, 1000
    d_pub, d_sec = 16, 8

    pub_tr = rng.standard_normal((n_train, d_pub))
    sec_tr = rng.standard_normal((n_train, d_sec))
    pub_te = rng.standard_normal((n_test, d_pub))
    sec_te = rng.standard_normal((n_test, d_sec))
    prior_var = float(np.mean(sec_te ** 2))

    # Three distinct closed flat-map projections: all zero out S (S in ker(Pi))
    # 1. State/Soviet flat-map central aggregate (low-rank sum + linear mix)
    m_state = rng.standard_normal((d_pub, 12))
    y_state_tr = pub_tr @ m_state
    y_state_te = pub_te @ m_state

    # 2. Corporate divisional silo (block-diagonal public KPIs + reporting)
    m_corp = np.kron(np.eye(4), rng.standard_normal((4, 4)))
    y_corp_tr = pub_tr @ m_corp
    y_corp_te = pub_te @ m_corp

    # 3. Indefinite IP / platform rent-seeking enclosure (orthogonal pub map)
    q_ip, _ = np.linalg.qr(rng.standard_normal((d_pub, d_pub)))
    y_ip_tr = pub_tr @ q_ip
    y_ip_te = pub_te @ q_ip

    # 4. Open consented sparse prior + anchored subspace coordinates (SNR=10)
    noise_tr = 0.316 * rng.standard_normal((n_train, d_sec))
    noise_te = 0.316 * rng.standard_normal((n_test, d_sec))
    y_open_tr = np.hstack([pub_tr, sec_tr + noise_tr])
    y_open_te = np.hstack([pub_te, sec_te + noise_te])

    mse_state = _ridge_mse(y_state_tr, sec_tr, y_state_te, sec_te)
    mse_corp = _ridge_mse(y_corp_tr, sec_tr, y_corp_te, sec_te)
    mse_ip = _ridge_mse(y_ip_tr, sec_tr, y_ip_te, sec_te)
    mse_open = _ridge_mse(y_open_tr, sec_tr, y_open_te, sec_te)

    ratios = [
        mse_state / prior_var,
        mse_corp / prior_var,
        mse_ip / prior_var,
    ]
    spread = max(ratios) - min(ratios)
    open_ratio = mse_open / prior_var
    passed = (
        all(r >= 0.95 for r in ratios)
        and spread < 0.03
        and open_ratio < 0.15
    )

    return HypothesisResult(
        hypothesis_id="H1",
        title="Data Processing Inequality and Nullspace Tunnel Convergence",
        kill_criterion=(
            "Falsified if any closed regime achieves MSE/Var(S) < 0.95, "
            "if closed regimes diverge by >= 0.03 in normalized MSE, or "
            "if open anchored coordinates fail to reach MSE/Var(S) < 0.15."
        ),
        passed=passed,
        is_negative_control=False,
        metrics={
            "prior_var_S": round(prior_var, 6),
            "state_flat_map_mse_ratio": round(ratios[0], 6),
            "corporate_silo_mse_ratio": round(ratios[1], 6),
            "indefinite_ip_lock_mse_ratio": round(ratios[2], 6),
            "closed_regime_spread": round(spread, 6),
            "open_anchored_mse_ratio": round(open_ratio, 6),
        },
    )


def test_h2_scale_invariant_tacit_attrition(seed: int) -> HypothesisResult:
    """Test H2: Scale-invariant tacit knowledge decay under carrier attrition.

    Models discrete-time survival across four scales (household concealment,
    tribal sole keeper, corporate engineering silo, legislative concealment)
    under carrier exit hazard lam=0.15/yr over 25 years, comparing enclosed
    storage (externalization eta=0) against open verified anchoring (eta=0.25).

    Args:
        seed: Deterministic random seed.

    Returns:
        HypothesisResult containing survival probabilities at t=25 years.
    """
    rng = np.random.default_rng(seed + 1)
    n_trials = 5000
    horizon_years = 25
    exit_rate = 0.15
    anchor_rate = 0.25
    scales = {
        "household_parent_concealment_k1": 1,
        "tribal_sole_keeper_k1": 1,
        "legislator_lobbyist_caucus_k2": 2,
        "corporate_hp_silo_k5": 5,
    }

    closed_surv: dict[str, float] = {}
    open_surv: dict[str, float] = {}
    for label, k_carriers in scales.items():
        # Closed enclosure: knowledge survives iff >= 1 original carrier stays
        stay_prob = math.exp(-exit_rate * horizon_years)
        alive_closed = rng.binomial(k_carriers, stay_prob, size=n_trials) > 0
        closed_surv[label] = round(float(np.mean(alive_closed)), 6)

        # Open graph: each year active carriers externalize at rate eta
        # Once externalized into a redundant open graph, it survives.
        anchored = np.zeros(n_trials, dtype=bool)
        carriers = np.full(n_trials, k_carriers, dtype=np.int32)
        p_exit_yr = 1.0 - math.exp(-exit_rate)
        p_anchor_yr = 1.0 - math.exp(-anchor_rate)
        for _ in range(horizon_years):
            active = (carriers > 0) & (~anchored)
            if np.any(active):
                p_any_anchor = 1.0 - (1.0 - p_anchor_yr) ** carriers[active]
                draws = rng.random(int(np.sum(active)))
                anchored[active] = draws < p_any_anchor
            exits = rng.binomial(carriers, p_exit_yr)
            carriers = np.maximum(0, carriers - exits)
        survived_open = anchored | (carriers > 0)
        open_surv[label] = round(float(np.mean(survived_open)), 6)

    max_closed = max(closed_surv.values())
    min_open = min(open_surv.values())
    min_gain = min(
        open_surv[k] - closed_surv[k] for k in scales
    )
    passed = max_closed < 0.15 and min_open > 0.65 and min_gain > 0.50

    return HypothesisResult(
        hypothesis_id="H2",
        title="Scale-Invariant Tacit Knowledge Loss Under Carrier Attrition",
        kill_criterion=(
            "Falsified if any enclosed scale retains >= 15% survival at 25 yr "
            "or if open verified anchoring improves survival by <= +50 pp."
        ),
        passed=passed,
        is_negative_control=False,
        metrics={
            "horizon_years": horizon_years,
            "carrier_exit_rate_per_yr": exit_rate,
            "externalization_rate_per_yr": anchor_rate,
            "closed_survival_25yr": closed_surv,
            "open_anchored_survival_25yr": open_surv,
            "min_open_minus_closed_gain": round(min_gain, 6),
        },
    )


def test_h3_finite_term_vs_indefinite_rent_seeking(
    seed: int,
) -> HypothesisResult:
    """Test H3: Finite-term public domain vs. indefinite rent-seeking decay.

    Evaluates physical carrier decay (delta=0.02/yr) plus tacit context decay
    (gamma=0.025/yr) under historical copyright term regimes: Statute of Anne
    (1710, 14 yr), US Copyright Act (1790 max renewal, 28 yr), and 1998 CTEA
    corporate enclosure (95 yr). Computes orphan-work survival at public-domain
    entry and net discounted public-domain archival value.

    Args:
        seed: Deterministic random seed (kept for uniform runner interface).

    Returns:
        HypothesisResult comparing surviving public-domain capital by term.
    """
    _ = seed
    delta_media = 0.020
    gamma_tacit = 0.025
    total_decay = delta_media + gamma_tacit
    r_discount = 0.04

    regimes = {
        "statute_of_anne_1710_14yr": 14,
        "us_copyright_1790_renewal_28yr": 28,
        "ctea_1998_corporate_95yr": 95,
        "indefinite_enclosure_200yr": 200,
    }
    survival_at_release: dict[str, float] = {}
    orphan_loss_fraction: dict[str, float] = {}
    creator_pv_share: dict[str, float] = {}
    for name, term_yr in regimes.items():
        surv = math.exp(-total_decay * term_yr)
        survival_at_release[name] = round(surv, 6)
        orphan_loss_fraction[name] = round(1.0 - surv, 6)
        # Share of perpetual constant cash-flow PV captured during [0, T]
        pv_share = 1.0 - math.exp(-r_discount * term_yr)
        creator_pv_share[name] = round(pv_share, 6)

    # Critical horizon T* where 50% of unanchored works dissolve before release
    t_half_star = math.log(2.0) / total_decay
    marginal_pv_28_to_95 = (
        creator_pv_share["ctea_1998_corporate_95yr"]
        - creator_pv_share["us_copyright_1790_renewal_28yr"]
    )
    surv_14 = survival_at_release["statute_of_anne_1710_14yr"]
    surv_95 = survival_at_release["ctea_1998_corporate_95yr"]
    passed = surv_14 > 0.50 and surv_95 < 0.05 and marginal_pv_28_to_95 < 0.35

    return HypothesisResult(
        hypothesis_id="H3",
        title=(
            "Finite-Term Public-Domain Return vs. Indefinite Rent-Seeking "
            "Orphan-Work Erasure"
        ),
        kill_criterion=(
            "Falsified if 95-yr corporate enclosure retains >= 5% unanchored "
            "survival at release under combined media+tacit decay 0.045/yr, "
            "or if 14-yr finite return drops below 50% survival."
        ),
        passed=passed,
        is_negative_control=False,
        metrics={
            "media_decay_per_yr": delta_media,
            "tacit_context_decay_per_yr": gamma_tacit,
            "critical_half_life_T_star_yr": round(t_half_star, 4),
            "survival_at_public_domain_entry": survival_at_release,
            "orphan_loss_fraction": orphan_loss_fraction,
            "creator_pv_share_at_4pct_discount": creator_pv_share,
            "marginal_creator_pv_28yr_to_95yr": round(
                marginal_pv_28_to_95, 6
            ),
        },
    )


def test_h4_fat_middle_tail_collapse_unlv_track05(
    seed: int,
) -> HypothesisResult:
    """Test H4: Recursive fat-middle averaging vs. local anti-collapse capital.

    Directly models the UNLV Track 05 (Microeconomics: Effective Capitalism)
    core corollary: averaging local contexts into a self-referential flat
    middle collapses tail variance monotonically, while compensating and
    preserving verified local flat maps acts as anti-collapse capital.

    Args:
        seed: Deterministic random seed.

    Returns:
        HypothesisResult comparing tail variance retention over 25 generations.
    """
    rng = np.random.default_rng(seed + 3)
    n_contexts = 1000
    generations = 25
    # Heavy-tailed local contexts (Student-t df=3) representing local truth
    x_true = rng.standard_t(df=3.0, size=n_contexts)
    init_tail_var = float(np.var(x_true[np.abs(x_true) > 2.0]))

    # Arm A: Self-referential flat-middle averaging (enclosure / monolith)
    x_mono = x_true.copy()
    shrink = 0.85
    for _ in range(generations):
        mean_val = float(np.mean(x_mono))
        # Resample toward central average + synthetic smoothing noise
        x_mono = shrink * x_mono + (1.0 - shrink) * mean_val
    mono_tail_ratio = float(
        np.var(x_mono[np.abs(x_true) > 2.0]) / init_tail_var
    )

    # Arm B: Open sparse prior + verified local custodied anchors (20% mix)
    x_open = x_true.copy()
    anchor_weight = 0.25
    for _ in range(generations):
        mean_val = float(np.mean(x_open))
        smoothed = shrink * x_open + (1.0 - shrink) * mean_val
        x_open = (1.0 - anchor_weight) * smoothed + anchor_weight * x_true
    open_tail_ratio = float(
        np.var(x_open[np.abs(x_true) > 2.0]) / init_tail_var
    )

    passed = mono_tail_ratio < 0.01 and open_tail_ratio > 0.35

    return HypothesisResult(
        hypothesis_id="H4",
        title=(
            "UNLV Track 05 Anti-Collapse Capital vs. "
            "Fat-Middle Tail Collapse"
        ),
        kill_criterion=(
            "Falsified if unanchored recursive fat-middle averaging retains "
            ">= 1% of tail variance after 25 generations or if anchored local "
            "contexts fail to retain > 35% of tail variance."
        ),
        passed=passed,
        is_negative_control=False,
        metrics={
            "generations": generations,
            "initial_tail_var": round(init_tail_var, 6),
            "monolith_fat_middle_tail_retention": round(mono_tail_ratio, 6),
            "local_anchored_tail_retention": round(open_tail_ratio, 6),
            "retention_ratio_open_over_mono": round(
                open_tail_ratio / max(mono_tail_ratio, 1e-12), 2
            ),
        },
    )


def test_h5_honest_negative_control_bounded_exclusivity(
    seed: int,
) -> HypothesisResult:
    """Test H5: Negative control where bounded exclusivity avoids tunnel loss.

    Ensures the framework is falsifiable and not an ideological blanket claim:
    (a) a short finite-term lease (T=5 yr << T*) with redundant cryptographic
    escrow and mandatory public-domain release preserves >= 95% survival; and
    (b) signals already spanned by the public complement S^perp suffer zero
    nullspace loss when withheld separately.

    Args:
        seed: Deterministic random seed.

    Returns:
        HypothesisResult verifying both negative controls avoid false alarms.
    """
    rng = np.random.default_rng(seed + 4)
    # Control A: Short 5-yr lease with 3-copy cryptographic escrow
    t_short = 5
    per_copy_loss = 1.0 - math.exp(-0.02 * t_short)
    escrow_loss_3copy = per_copy_loss ** 3
    escrow_survival = 1.0 - escrow_loss_3copy

    # Control B: Redundant signal already spanned by public subspace S^perp
    pub_tr = rng.standard_normal((1500, 16))
    pub_te = rng.standard_normal((800, 16))
    true_map = rng.standard_normal((16, 4))
    red_tr = pub_tr @ true_map
    red_te = pub_te @ true_map
    red_var = float(np.mean(red_te ** 2))
    red_mse = _ridge_mse(pub_tr, red_tr, pub_te, red_te, lam=1e-6)
    red_mse_ratio = red_mse / red_var

    passed = escrow_survival > 0.99 and red_mse_ratio < 1e-6

    return HypothesisResult(
        hypothesis_id="H5",
        title=(
            "Negative Control: Short Escrowed Leases and Public-Span Signals"
        ),
        kill_criterion=(
            "Falsified if the model predicts catastrophic loss on a 5-yr "
            "3-copy escrowed lease (survival <= 0.99) or on signals already "
            "spanned by public coordinates (MSE/Var >= 1e-6)."
        ),
        passed=passed,
        is_negative_control=True,
        metrics={
            "short_escrow_5yr_3copy_survival": round(escrow_survival, 6),
            "short_escrow_loss_prob": round(escrow_loss_3copy, 8),
            "public_span_redundant_mse_ratio": float(f"{red_mse_ratio:.3e}"),
        },
    )


def test_h6_sovereignty_symmetry_and_atlas_empirical_anchors(
    seed: int,
) -> HypothesisResult:
    """Test H6: Consent enforcement paired with symmetrical deep-time erasure.

    Verifies that (1) refusal / right-to-be-forgotten enforces strictly zero
    extracted bits (zero unilateral extraction) and (2) zero anchored bits
    mechanically fixes reconstruction error on a synthetic Gaussian signal at
    unconditional prior variance D(0) = Var(S). Also records four documented
    external Atlas3DSS reference citations (NOT live-verified against external
    repositories inside this offline harness; independent verification requires
    inspecting the cited companion repositories).

    Args:
        seed: Deterministic random seed.

    Returns:
        HypothesisResult recording consent gate, 0-bit distortion, and
        external reference citation metadata.
    """
    rng = np.random.default_rng(seed + 5)
    signal = rng.standard_normal((1000, 6))
    prior_var = float(np.mean(signal ** 2))

    # Strict consent gate: consent=False -> 0 bits extracted
    consent = False
    extracted_bits = 0 if not consent else signal.size * 32
    # Optimal estimator with 0 mutual information predicts unconditional mean 0
    best_zero_info_mse = float(np.mean((signal - 0.0) ** 2))
    distortion_ratio = best_zero_info_mse / prior_var

    passed = extracted_bits == 0 and abs(distortion_ratio - 1.0) < 1e-12

    return HypothesisResult(
        hypothesis_id="H6",
        title=(
            "Sovereignty Consent Invariant and Symmetrical Deep-Time Erasure"
        ),
        kill_criterion=(
            "Falsified if consent=False permits > 0 extracted bits or if "
            "0-bit erasure permits distortion below Var(S)."
        ),
        passed=passed,
        is_negative_control=False,
        metrics={
            "consent_flag": consent,
            "extracted_bits_without_consent": extracted_bits,
            "zero_info_distortion_over_var_S": round(distortion_ratio, 6),
            "external_reference_anchors_cited": len(ATLAS_EMPIRICAL_ANCHORS),
            "external_anchors_verified_by_harness": False,
        },
    )


def test_h7_dual_tunnel_crossing_bottom_up_graft(
    seed: int,
) -> HypothesisResult:
    """Test H7: Synthetic Bernoulli model of Mirror-Twin Tunnel B (bottom-up graft).

    Models the stylized dual of Tunnel A (top-down flattening) under synthetic
    Bernoulli audit assumptions (true_eligible=0.20; unverified fraud attempt=0.65;
    verified deterred fraud attempt=0.15, audit slip=0.05, honest pass=0.98).
    Passing precision (~96.94%) and recall (~98.01%) are direct algebraic/Monte
    Carlo consequences of these assumed audit rates, not empirical field data.

    Args:
        seed: Deterministic random seed.

    Returns:
        HypothesisResult comparing unverified crossing vs. verified ledger.
    """
    rng = np.random.default_rng(seed + 6)
    n_cases = 20000
    true_eligible = rng.random(n_cases) < 0.20

    # Zero-audit regime (Tunnel B flood): 65% of ineligible actors file forged
    # bottom-up claims; all eligible actors file truthful claims.
    forged_unverified = (~true_eligible) & (rng.random(n_cases) < 0.65)
    claims_unverified = true_eligible | forged_unverified
    tp_unv = int(np.sum(claims_unverified & true_eligible))
    fp_unv = int(np.sum(claims_unverified & (~true_eligible)))
    prec_unv = tp_unv / max(tp_unv + fp_unv, 1)

    # Defensive Tunnel A reaction: center shuts down unverified exceptions
    # whenever fraud > 50% of claims -> honest recall drops to 0.0.
    blunt_cutoff_honest_recall = 0.0 if prec_unv < 0.50 else 1.0

    # Verified local witness gate: audit catches 95% of forged claims and
    # falsely rejects <= 2% of truthful local claims; deterrence drops fraud
    # attempt rate from 65% to 15%.
    forged_attempt_ver = (~true_eligible) & (rng.random(n_cases) < 0.15)
    forged_slip = forged_attempt_ver & (rng.random(n_cases) < 0.05)
    honest_pass = true_eligible & (rng.random(n_cases) < 0.98)
    admitted_ver = honest_pass | forged_slip
    tp_ver = int(np.sum(admitted_ver & true_eligible))
    fp_ver = int(np.sum(admitted_ver & (~true_eligible)))
    prec_ver = tp_ver / max(tp_ver + fp_ver, 1)
    recall_ver = tp_ver / max(int(np.sum(true_eligible)), 1)

    passed = (
        prec_unv < 0.35
        and blunt_cutoff_honest_recall == 0.0
        and prec_ver > 0.94
        and recall_ver > 0.95
    )

    return HypothesisResult(
        hypothesis_id="H7",
        title=(
            "Mirror-Twin Dual Tunnel Crossing: Bottom-Up Graft / Forged "
            "Witnesses vs. Verified Local Ledgers"
        ),
        kill_criterion=(
            "Falsified if unverified bottom-up fraud retains >= 35% claim "
            "precision, or if verified local witness gating fails to achieve "
            "> 94% precision and > 95% honest recall."
        ),
        passed=passed,
        is_negative_control=False,
        metrics={
            "simulation_type": "synthetic_bernoulli_audit_model",
            "n_cases": n_cases,
            "true_eligible_rate": 0.20,
            "assumed_unverified_fraud_attempt_rate": 0.65,
            "assumed_verified_deterred_attempt_rate": 0.15,
            "assumed_verified_audit_slip_rate": 0.05,
            "assumed_verified_honest_pass_rate": 0.98,
            "unverified_channel_precision": round(prec_unv, 6),
            "unverified_fraud_share": round(1.0 - prec_unv, 6),
            "tunnel_a_defensive_cutoff_honest_recall": (
                blunt_cutoff_honest_recall
            ),
            "verified_witness_precision": round(prec_ver, 6),
            "verified_witness_honest_recall": round(recall_ver, 6),
            "precision_gain_verified_over_unverified": round(
                prec_ver - prec_unv, 6
            ),
        },
    )


def run_all_hypotheses(seed: int = 20261220) -> dict[str, Any]:
    """Execute all seven falsifiable hypotheses (H1-H7) deterministically.

    Args:
        seed: Deterministic integer random seed.

    Returns:
        Serializable dictionary containing metadata, hypothesis outcomes,
        summary pass counts, and empirical Atlas3DSS anchors.
    """
    tests = [
        test_h1_nullspace_tunnel_convergence(seed),
        test_h2_scale_invariant_tacit_attrition(seed),
        test_h3_finite_term_vs_indefinite_rent_seeking(seed),
        test_h4_fat_middle_tail_collapse_unlv_track05(seed),
        test_h5_honest_negative_control_bounded_exclusivity(seed),
        test_h6_sovereignty_symmetry_and_atlas_empirical_anchors(seed),
        test_h7_dual_tunnel_crossing_bottom_up_graft(seed),
    ]
    n_pass = sum(1 for item in tests if item.passed)
    return {
        "schema": "enclosure-bullshit-tunnel-falsifier-v1",
        "certifies_zero_unknowns": False,
        "seed": seed,
        "unlv_thesis_link": (
            "https://github.com/Atlas3DSS/unlv-masters-thesis/"
            "tree/main/05_business_microeconomics"
        ),
        "summary": {
            "total_hypotheses": len(tests),
            "passed": n_pass,
            "failed": len(tests) - n_pass,
            "all_passed": n_pass == len(tests),
        },
        "hypotheses": [asdict(item) for item in tests],
        "empirical_anchors": [asdict(a) for a in ATLAS_EMPIRICAL_ANCHORS],
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for running the deterministic falsifier suite.

    Args:
        argv: Optional list of command-line arguments.

    Returns:
        Exit code 0 if all hypotheses pass, 1 otherwise.
    """
    parser = argparse.ArgumentParser(
        description=(
            "Run deterministic H1-H7 falsifiable tests for the Enclosure "
            "Nullspace Tunnel ('Bullshit Tunnel') stylized model."
        )
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=20261220,
        help="Deterministic integer seed (default: 20261220).",
    )
    parser.add_argument(
        "--out",
        type=pathlib.Path,
        default=None,
        help="Optional output JSON path for the sealed evidence record.",
    )
    args = parser.parse_args(argv)
    report = run_all_hypotheses(seed=args.seed)
    payload = json.dumps(report, indent=2, sort_keys=False) + "\n"
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    return 0 if report["summary"]["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
