# A-CUT C6 TOPIQ + KonIQ Cap Policy

> **A-CUT Negative-Result Study — Asymmetric Soft-Capping Policy (C6) Between TOPIQ-Lite and KonIQ-Mobile**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Project: A-CUT](https://img.shields.io/badge/Project-A--CUT%20Capstone-success.svg)](https://github.com/gwanjongkim/photo_score_project)

## 1. Overview

- **Role in A-CUT**: Evaluated & Rejected Technical IQA Policy (Documented Negative Result)
- **Task**: Hard False-Positive Guarding via Soft Upper-Bound Capping
- **Architecture**: Piecewise soft-cap rule (`C6`) that caps `TOPIQ-Lite` predictions whenever `KonIQ-Mobile` falls below a safety threshold or diverges by more than a cap margin.

## 2. Input / Output Contract & Model Artifacts

- **Input Contract**: Paired `topiq_score` and `koniq_score` on `[0, 100]` scale
- **Output Contract**: Capped technical score on `[0, 100]` scale
- **Model Files (`models/model_files/` & Releases)**:
  - `Policy layer over `topiq_lite_mixed112_frozen_fp16.tflite` and `koniq_mobile.tflite``

## 3. Benchmark Results

| Policy Variant | Official 4,967 SRCC | Common Split SRCC | MAE | Hard-FP Overscore Reduction | Decision |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `c6_topiq_koniq_cap` | 0.7314 | 0.7036 | 15.39 | Demotes top hard-FPs | **Rejected (No Replacement)** |
| `topiq_flive_60_40` | **0.8069** | **0.8218** | **5.08** | Moderate | Log-Only Candidate |
| `production_existing` | 0.7168 | 0.7036 | 12.00 | **0 Severe FP** | Production |

## 4. Key Engineering Notes & 2026 Audit Findings

- **Why C6 Was Rejected**: While C6 successfully demoted several overscored hard-FP images (`results/top_demoted_by_c6.csv`), the asymmetric cap compressed high-quality SPAQ scores, inflating MAE (`15.39`) and forfeiting most of TOPIQ's SRCC advantage (`0.7314` vs `0.8069`).

## 5. Quick Start

```bash
pip install -r requirements.txt
python scripts/audit_script.py --help
python scripts/benchmark_technical_iqa_signals_20260604.py --help
```

For full documentation, see:
- [`docs/model_card.md`](./docs/model_card.md) — Architecture, tensor contracts, and limitations
- [`docs/benchmark_summary.md`](./docs/benchmark_summary.md) — Detailed metrics and dataset evaluations
- [`docs/reproduction_notes.md`](./docs/reproduction_notes.md) — Environment and reproduction guide
- [`models/download.md`](./models/download.md) — Model binary hashes and download notes

## 6. A-CUT Ecosystem Repositories

| Repository | Dimension | Role / Status | Key Metric |
| :--- | :---: | :--- | :--- |
| [acut-nima-mobile](https://github.com/gwanjongkim/acut-nima-mobile) | Aesthetic (IAA) | **Production Ensemble (0.40)** | AVA SRCC `0.5894`, AUC `0.8018` |
| [acut-rgnet-mobile](https://github.com/gwanjongkim/acut-rgnet-mobile) | Aesthetic (IAA) | **Production Ensemble (0.45)** | AADB SRCC `0.6819` (FP16 `0.6648`) |
| [acut-mobile-alamp](https://github.com/gwanjongkim/acut-mobile-alamp) | Aesthetic (IAA) | **Production Ensemble (0.15)** | AVA Acc `0.7633`, AUC `0.7877` |
| [acut-icaa-color-aesthetics](https://github.com/gwanjongkim/acut-icaa-color-aesthetics) | Color Aesthetics | **Verified TF-Native Port** | ICAA17K Color SRCC `0.8791`, MOS `0.9058` |
| [acut-koniq-flive-technical-iqa](https://github.com/gwanjongkim/acut-koniq-flive-technical-iqa) | Technical (IQA) | **Production Baseline (4/7 + 3/7)** | Official SRCC `0.7168` (`0.7958` recon), `0` Severe FP |
| [acut-technical-iqa](https://github.com/gwanjongkim/acut-technical-iqa) | Technical (IQA) | **Umbrella Benchmark** | 4,967-Image Official Protocol Suite |
| [acut-topiq-mixed112](https://github.com/gwanjongkim/acut-topiq-mixed112) | Technical (IQA) | **Evaluated Candidate** | SPAQ SRCC `0.8990`, KonIQ `0.8630` |
| [acut-topiq-flive-hybrid](https://github.com/gwanjongkim/acut-topiq-flive-hybrid) | Technical (IQA) | **Best Log-Only Shadow (60/40)** | Official SRCC `0.8069`, MAE `5.04` |
| [acut-c6-topiq-koniq](https://github.com/gwanjongkim/acut-c6-topiq-koniq) | Technical (IQA) | **Negative Result (Rejected)** | Official SRCC `0.7314`, MAE `15.39` |
| [acut-mdiqa-benchmark](https://github.com/gwanjongkim/acut-mdiqa-benchmark) | Technical (IQA) | **Teacher Ceiling Reference** | KonIQ SRCC `0.9464`, SPAQ `0.9136` |
| [acut-musiq-probe](https://github.com/gwanjongkim/acut-musiq-probe) | Technical (IQA) | **Reference & Probe Study** | Official SPAQ `0.9460`, KonIQ `0.9275` |
| [acut-student-iqa](https://github.com/gwanjongkim/acut-student-iqa) | Technical (IQA) | **Distillation Study (No-Go)** | 14k Student SRCC `0.7436`, SPAQ `0.8984` |
| [photo_score_project](https://github.com/gwanjongkim/photo_score_project) | Full Monorepo | **Core Research Workspace** | Complete Training, Audit & Pipeline Code |

## 7. References & Citation

- Chen et al. (2024), *TOPIQ*, IEEE TIP.
- Hosu et al. (2020), *KonIQ-10k*, IEEE TIP.

```bibtex
@misc{acut_c6_topiq_koniq_2026,
  title        = {A-CUT C6 TOPIQ + KonIQ Cap Policy: A-CUT Negative-Result Study — Asymmetric Soft-Capping Policy (C6) Between TOPIQ-Lite and KonIQ-Mobile},
  author       = {Kim, Gwanjung},
  year         = {2026},
  howpublished = {\url{https://github.com/gwanjongkim/acut-c6-topiq-koniq}}
}
```
