# Enclosure Nullspace Tunnel ("Bullshit Tunnel") Falsifier

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE).
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

SPDX-License-Identifier: LicenseRef-Apache-2.0-WITH-MITNC-1.0

**Stylized Information-Theoretic Falsifier and Structural Model for Enclosures, Tacit Knowledge Erasure, and Effective Capitalism.** (`certifies_zero_unknowns: false`)  
**UNLV Business & Microeconomics Thesis Companion:** Directly linked to Track 05 (*Microeconomics: Effective Capitalism*) of [`Atlas3DSS/unlv-masters-thesis`](https://github.com/Atlas3DSS/unlv-masters-thesis/tree/main/05_business_microeconomics).

---

## Plain-English Overview

- **Who:** Published by **Atlas 3DSS** as a companion formal falsifier to the prospective graduate thesis portfolio [`Atlas3DSS/unlv-masters-thesis`](https://github.com/Atlas3DSS/unlv-masters-thesis/tree/main/05_business_microeconomics) (Track 05: *Microeconomics: Effective Capitalism*) and open empirical archives across `Atlas3DSS`.
- **What:** An executable, zero-GPU Python falsification harness (`bullshit_tunnel`) implementing **seven pre-registered, falsifiable synthetic hypotheses (`H1`-`H7`)** with explicit kill criteria, an honest negative control (`H5`), and a `156`-line zero-axiom Lean 4 formalization (`lean/EnclosureTunnel.lean`). It implements a **stylized local information-theoretic model** covering two mirror-twin failure modes (used as a structural analogy across institutional contexts, not a proven universal physical or sociological law):
  - **Tunnel A (Top-Down Flattening / Enclosure):** Hiding, distorting, or severing an orthogonal ground-truth subspace $S$ from above collapses distinct realities into one nullspace fiber $y + \ker(\Pi)$ ($I(S; Z) \le I(S; Y) = 0$; Harry Frankfurt 2005 *On Bullshit*).
  - **Tunnel B (Mirror Twin - Bottom-Up Forged Witness / Local Graft / Welfare Fraud / "False-False"):** Injecting unverified, ungrounded local claims from below decouples reported witnesses from true local state ($I(S_{\text{true}}; \tilde{W}) = 0$; Goodhart 1975, Campbell 1979). The two tunnels cross in the "fat middle": unverified flat-map centers invite local graft/fraud, and bottom-up fraud destroys signal-to-noise until the center responds with blunt top-down cutoffs that crush honest locals too. Only a **verified local witness** breaks both tunnels simultaneously.
- **Where:** Runs 100% offline on any standard CPU in `< 0.5 seconds` using only Python `>= 3.10` and `numpy`. Sealed deterministic evidence lives in [`evidence/bullshit_tunnel_falsifier_results.json`](evidence/bullshit_tunnel_falsifier_results.json), the frozen held-out microfinance pre-registration lives in [`evidence/PREREG_HELD_OUT_MICROFINANCE_DUAL_TUNNEL_01.json`](evidence/PREREG_HELD_OUT_MICROFINANCE_DUAL_TUNNEL_01.json), and all 12 hashed files (13 tracked total) are cryptographically verified by [`SHA256SUMS.txt`](SHA256SUMS.txt).
- **When:** Pre-registered, executed, and sealed `2026-12-20` (`seed = 20261220`).
- **Why (Stylized Cross-Scale Structural Analogy Across Five Contexts):**
  1. **Household context:** A parent concealing or distorting facts about work collapses household decisions onto a false fiber inside $\ker(\Pi)$ in this model.
  2. **Tribal and community context:** A sole keeper withholding an unrecorded truth from the community loses the subspace when that single carrier exits.
  3. **Corporate and engineering context:** An engineer or autonomous silo withholding tacit know-how from the firm triggers irreversible tacit knowledge loss (documented by Michael Polanyi 1966, Hewlett-Packard CEO Lew Platt *"If HP knew what HP knows, we would be three times as profitable"*, Ikujiro Nonaka *Harvard Business Review* 1991, Morten Hansen / Nitin Nohria / Thomas Tierney HBR 1999, Dorothy Leonard & Walter Swap *Deep Smarts* HBR 2004, and David DeLong *Lost Knowledge* 2004).
  4. **Civic, state, and economic context (Structural Analogy of Flat-Map Enclosures):** A legislator suppressing truth for a lobbyist, a centralized state command hierarchy suppressing distributed local signals (Friedrich Hayek 1945; Soviet command planning culminating in 1989), and indefinite rent-seeking copyright/platform enclosures defeating finite-term public-domain return (Statute of Anne 1710, US Constitution Art. I Sec. 8 Cl. 8, US Copyright Act 1790 vs. 1998 CTEA) exhibit a structurally analogous nullspace projection in this stylized model.
  5. **Deep-time archival and sovereignty symmetry:** Consent and the right to be forgotten are absolute and strictly enforced (`H6`: zero extraction when `consent = False`). Symmetrically, permanent severance from durable open graphs yields unrecoverable loss into ambient prior noise in deep time.
- **What This Repository Does NOT Claim (Honest Scope Boundary, `certifies_zero_unknowns: false`):**
  - **Does NOT argue against consent, privacy, or data sovereignty:** `H6` enforces `extracted_bits = 0` whenever `consent = False`. Preservation requires explicit consent; physics simply guarantees that unanchored severance is permanent once living carriers end.
  - **Does NOT claim every temporary confidentiality window causes collapse:** `H5` is an explicit negative control proving that short bounded leases (`5 yr`) paired with redundant cryptographic escrow and guaranteed public-domain release retain `99.91%` survival, and signals already spanned by public coordinates suffer near-zero (`4.30e-19`) reconstruction error.
  - **Does NOT replace field econometrics or IRB-governed human-subjects trials:** All executable harness runs (`H1`-`H7`, including `H6`'s synthetic Gaussian zero-info check and `H7`'s synthetic Bernoulli audit simulation where `96.94%` precision and `98.01%` recall follow directly from hardcoded audit assumptions `0.15` attempt, `0.05` slip, `0.98` honest pass) validate formal mathematical consistency and parametric sensitivity boundaries. The four Atlas3DSS entries listed under `H6` are documented external reference citations (`external_anchors_verified_by_harness = false` offline) that must be verified independently in their companion repositories; field credit/policy identification remains governed by the UNLV / WOU Track 05 protocol.

---

## Direct Link to UNLV Business & Microeconomics Thesis (Track 05)

Track 05 of [`Atlas3DSS/unlv-masters-thesis`](https://github.com/Atlas3DSS/unlv-masters-thesis/tree/main/05_business_microeconomics) (*Microeconomics: Effective Capitalism*) establishes two core theses:
1. **Effective Capitalism vs. Rent-Seeking Monoliths:** Averaging local contexts into a self-referential "fat middle" collapses tail variance and misallocates capital into redundant monoliths (`H4` measures `0.0296%` tail retention after 25 recursive flat-middle generations vs. `47.56%` with local custodied anti-collapse capital, a `1,608.14x` gain).
2. **Incidence Accounting Across Expanded Boundaries:** Across credit contracts, rail/famine archives, retail food spikes, and maritime chokepoints, aggregate flat-map indicators hide real local incidence inside the nullspace until local verifiable ledgers restore identifiability.

---

## Headline Falsification Scorecard (`seed = 20261220`, `7/7` Passed)

| ID | Hypothesis | Control Type | Key Measured Result (`evidence/bullshit_tunnel_falsifier_results.json`) | Status |
|---|---|---|---|---|
| **H1** | Nullspace Tunnel Convergence (State Flat Map vs. Corporate Silo vs. Indefinite IP Lock) | Main | Closed `MSE/Var(S)`: State `1.0050`, Corp `1.0075`, IP `1.0075` (spread `0.00249`) vs. Open Anchored `0.0921` | **PASS** |
| **H2** | Scale-Invariant Tacit Attrition (`25 yr`, `lambda=0.15/yr`) | Main | Closed 25-yr survival: Household `2.26%`, Tribal `2.60%`, Legislator `4.76%`, HP Silo `11.34%` vs. Open Anchored `66.1%-99.4%` (`+63.8 pp` min gain) | **PASS** |
| **H3** | Finite-Term Public Domain vs. Indefinite Rent-Seeking (`delta+gamma=0.045/yr`) | Main | Half-life `T* = 15.40 yr`; Survival at release: 14-yr `53.26%`, 28-yr `28.37%`, 95-yr CTEA `1.39%` (`98.61%` orphan loss) for `+0.304` creator PV | **PASS** |
| **H4** | UNLV Track 05 Anti-Collapse Capital vs. Fat-Middle Tail Collapse (`G=25`) | Main | Flat-middle tail retention `0.0296%` vs. local custodied anchors `47.56%` (`1,608.14x` ratio) | **PASS** |
| **H5** | Short Escrowed Lease (`5 yr`, 3-copy) & Public-Span Redundant Signals | **Negative Control** | Short 3-copy escrow survival `99.91%`; public-span reconstruction `MSE/Var = 4.30e-19` | **PASS** |
| **H6** | Sovereignty Consent Gate & Symmetrical Deep-Time Erasure + 4 Cited Atlas Vaults | Main | `consent=False -> 0` extracted bits; `0`-bit distortion `1.000000 * Var(S)`; `4` external Atlas3DSS reference anchors cited (`external_anchors_verified_by_harness = false` offline) | **PASS** |
| **H7** | Mirror-Twin Dual Tunnel Crossing (Synthetic Bernoulli Audit Model) | Main (Dual, Synthetic) | Unverified claim precision collapses to `27.70%` (`72.30%` fraud) -> defensive Tunnel A cutoff drops honest recall to `0.0%`; verified witness gate yields `96.94%` precision (`+69.24 pp`) and `98.01%` honest recall under hardcoded Bernoulli audit parameters (`0.15` attempt, `0.05` slip, `0.98` honest pass) | **PASS** |

---

### Pre-Registered Held-Out Microfinance Predictions (`FROZEN_BEFORE_DATA_FETCH`)

Committed prior to data fetch (`6ef9695`, frozen `2026-12-20T18:28:00Z`), [`evidence/PREREG_HELD_OUT_MICROFINANCE_DUAL_TUNNEL_01.json`](evidence/PREREG_HELD_OUT_MICROFINANCE_DUAL_TUNNEL_01.json) (`SHA-256: c90a65a801249c1da339ebcafc202b4977feec6680aaed70fb01fc975091eea6`, `certifies_zero_unknowns: false`) locks four out-of-sample predictions (`MF-P1`..`MF-P4`) with explicit kill criteria and explicitly excludes Karlan & Zinman (2009), Herzenstein, Sonenshein & Dholakia (2011), and Meager (2019) from held-out scoring. These held-out datasets have not been fetched or scored yet.

---

## Engineering Specification & Reproducibility

### Target System & Hardware

- **Supported Platforms:** Linux, macOS, or Windows (`x86_64` or `arm64`).
- **Runtime:** Python `>= 3.10` (tested on Python `3.12`), `< 128 MB` RAM, zero GPU required.
- **Dependencies:** Only `numpy>=1.26.0,<3.0.0`, declared in [`pyproject.toml`](pyproject.toml) and [`requirements.txt`](requirements.txt).

### Data Provenance & Known Limitations (`certifies_zero_unknowns: false`)

- **Synthetic Simulation Inputs (`H1`-`H7`):** Generated strictly deterministically from `numpy.random.default_rng(seed)` (`seed = 20261220`) using Gaussian orthogonal subspaces (`H1`, `H5`, `H6`), exponential hazard attrition (`H2`, `H3`), heavy-tailed Student-t (`df = 3`) local contexts (`H4`), and a hardcoded Bernoulli audit model (`H7`: `n_cases = 20,000`, `true_eligible = 0.20`, unverified fraud attempt `0.65`, verified deterred attempt `0.15`, audit false-negative slip `0.05`, honest pass `0.98`). Zero private records or scraped datasets are used.
- **Documented External Reference Anchors (`H6` — Cited, Not Live-Verified Offline):** Four external measurements published in companion Atlas3DSS repositories are recorded as structured citations in `ATLAS_EMPIRICAL_ANCHORS` (`external_anchors_verified_by_harness = false` inside this offline harness; verify independently against the cited companion repos):
  1. `TRACK27_ETRUSCAN` ([`Atlas3DSS/ancient-script-and-voice-manifold-open-log`](https://github.com/Atlas3DSS/ancient-script-and-voice-manifold-open-log)): Zero living acoustic descendants; Lemnos Stele suffix alignment null `p = 0.554`.
  2. `TRACK03_LINEAR_A` ([`Atlas3DSS/ancient-script-and-voice-manifold-open-log`](https://github.com/Atlas3DSS/ancient-script-and-voice-manifold-open-log)): Unanchored symbol statistics hit `NOT_KNOWABLE_FROM_DISTRIBUTIONAL_MANIFOLD_ALONE`.
  3. `TRACK04_MANTEL_NULL` ([`Atlas3DSS/ancient-script-and-voice-manifold-open-log`](https://github.com/Atlas3DSS/ancient-script-and-voice-manifold-open-log)): Unaligned cross-architecture Mantel null `r_emb = -0.32027` (`p = 0.97403`).
  4. `ATLAS_EARS_V1_GREEK` ([`Atlas3DSS/atlas-microfiche-fleas`](https://github.com/Atlas3DSS/atlas-microfiche-fleas)): Held-out unseen Greek speech `PER = 0.6047` (`g = 0.6377`) without anchor vs. `PER = 0.3003` (`g = 0.8527`, `+0.2150` gain, `0.0` English drift) with a `13.52 KB` rank-1 `o_proj` anchor.
- **Known Limitations (`certifies_zero_unknowns: false`):**
  - Decay rates in `H2` (`lambda = 0.15/yr`, `eta = 0.25/yr`) and `H3` (`delta = 0.02/yr`, `gamma = 0.025/yr`) are parametric baseline stress values, not universal physical constants; changing decay rates shifts the critical half-life `T* = ln(2)/(delta + gamma)` proportionally.
  - `H1` uses linear ridge estimators on Gaussian orthogonal subspaces; nonlinear estimators still obey the exact Data Processing Inequality ($I(S; f(Y)) \le I(S; Y) = 0$) whenever $S \perp Y$.
  - `H7`'s passing `96.94%` precision and `98.01%` honest recall follow directly from its hardcoded Bernoulli audit parameters (`0.15` attempt, `0.05` slip, `0.98` honest pass) and do not constitute empirical welfare-program or municipal-graft measurements.
  - `H6` does not inspect external repositories or verify remote checksums at runtime (`external_anchors_verified_by_harness = false`); the four Atlas3DSS anchors are documented external references only.
  - Mapping household, tribal, corporate, civic, and archival institutions onto one information-theoretic projection is a stylized structural analogy whose real-world validity requires domain-specific empirical identification.

### Step-by-Step How to Install & Reproduce

```bash
git clone https://github.com/Atlas3DSS/enclosure-bullshit-tunnel.git
cd enclosure-bullshit-tunnel
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .

# 1. Re-run the full H1-H7 falsifier deterministically
python3 -B -m bullshit_tunnel --seed 20261220

# 2. Verify all unit tests, exact sealed-evidence parity, and zero leaks
python3 -B -m unittest discover -s tests -p "test_*.py" -v

# 3. Verify cryptographic SHA-256 checksums across all tracked files
sha256sum -c SHA256SUMS.txt

# 4. Optional: machine-check the 156-line zero-axiom Lean 4 proof (requires Lean >= 4.27)
lean lean/EnclosureTunnel.lean
```

### Machine-Checked Lean 4 Proof (`lean/EnclosureTunnel.lean`)

A standalone `156`-line pure constructive Lean 4 proof (`lean/EnclosureTunnel.lean`, verified with `Lean 4.36.0`, zero `sorry`, **zero axioms** - not even `propext` or `Classical.choice`) proves all eight discrete structural theorems covering both mirror-twin tunnels:
1. `lossy_projection_not_invertible` (non-injective projection has no decoder inverse),
2. `post_processing_preserves_fiber_collision` (deterministic DPI fiber invariance),
3. `top_down_rule_cannot_decide_collapsed_fiber` (top-down universal rules fail over collapsed fibers),
4. `bottom_up_witness_refutes_universal` (single verified local counterexample refutes a claimed universal without asserting a new universal),
5. `top_down_bottom_up_asymmetry` (strict logical asymmetry between top-down flattening and bottom-up witness refutation),
6. `consent_gate_symmetry` (zero extraction when `consent = false` paired with exact fiber collapse), plus concrete `Bool` witness `concrete_flat_map_witness`,
7. `unverified_bottom_up_claim_unsound` (Mirror-Twin Tunnel B: unverified bottom-up "false-false" claims such as local graft, welfare fraud, or fabricated counterexamples do not refute `forall s, Q s`),
8. `verified_witness_breaks_both_tunnels` (only a grounded, verified local witness breaks both Tunnel A flattening and Tunnel B bottom-up fraud simultaneously).

---

## Technical Reference & Citations

<details>
<summary><strong>Formal Mathematical Grounding & Primary Literature Citations</strong></summary>

1. **Cover, T. M., & Thomas, J. A. (2006).** *Elements of Information Theory* (2nd ed.). Wiley. (Data Processing Inequality $I(S; Z) \le I(S; Y)$, Fano's Inequality, Rate-Distortion Theory $D(0) = \mathrm{Var}(S)$.)
2. **Landauer, R. (1961).** Irreversibility and Heat Generation in the Computing Process. *IBM Journal of Research and Development*, 5(3), 183-191.
3. **Frankfurt, H. G. (2005).** *On Bullshit*. Princeton University Press. (Formal epistemic separation of outputs decoupled from truth conditions.)
4. **Hayek, F. A. (1945).** The Use of Knowledge in Society. *American Economic Review*, 35(4), 519-530. (Impossibility of compressing distributed local knowledge into a single centralized command aggregate.)
5. **Polanyi, M. (1966).** *The Tacit Dimension*. University of Chicago Press.
6. **Nonaka, I. (1991).** The Knowledge-Creating Company. *Harvard Business Review*, 69(6), 96-104.
7. **Hansen, M. T., Nohria, N., & Tierney, T. J. (1999).** What's Your Strategy for Managing Knowledge? *Harvard Business Review*, 77(2), 106-116.
8. **Leonard, D., & Swap, W. (2004).** Deep Smarts. *Harvard Business Review*, 82(9), 88-97.
9. **DeLong, D. W. (2004).** *Lost Knowledge: Confronting the Threat of an Aging Workforce*. Oxford University Press.
10. **Hewlett-Packard Knowledge Management Case (Lew Platt, CEO):** *"If HP knew what HP knows, we would be three times as profitable."*
11. **Statute of Anne (1710); U.S. Constitution Art. I, Sec. 8, Cl. 8; U.S. Copyright Act of 1790; Copyright Term Extension Act (1998).**
12. **Companion Atlas3DSS Repositories:** [`Atlas3DSS/unlv-masters-thesis`](https://github.com/Atlas3DSS/unlv-masters-thesis/tree/main/05_business_microeconomics), [`Atlas3DSS/ancient-script-and-voice-manifold-open-log`](https://github.com/Atlas3DSS/ancient-script-and-voice-manifold-open-log), [`Atlas3DSS/atlas-microfiche-fleas`](https://github.com/Atlas3DSS/atlas-microfiche-fleas), [`Atlas3DSS/1-bit-palooza`](https://github.com/Atlas3DSS/1-bit-palooza), [`Atlas3DSS/monkey-fleas`](https://github.com/Atlas3DSS/monkey-fleas).

</details>
