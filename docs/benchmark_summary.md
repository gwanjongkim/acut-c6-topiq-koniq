# Benchmark Summary — A-CUT C6 TOPIQ + KonIQ Cap Policy

## Overview
- **Repository**: `acut-c6-topiq-koniq`
- **Role in A-CUT**: Evaluated & Rejected Technical IQA Policy (Documented Negative Result)
- **Task**: Hard False-Positive Guarding via Soft Upper-Bound Capping

## Evaluated Metrics

| Policy Variant | Official 4,967 SRCC | Common Split SRCC | MAE | Hard-FP Overscore Reduction | Decision |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `c6_topiq_koniq_cap` | 0.7314 | 0.7036 | 15.39 | Demotes top hard-FPs | **Rejected (No Replacement)** |
| `topiq_flive_60_40` | **0.8069** | **0.8218** | **5.08** | Moderate | Log-Only Candidate |
| `production_existing` | 0.7168 | 0.7036 | 12.00 | **0 Severe FP** | Production |

## Key Engineering & Audit Findings

- **Why C6 Was Rejected**: While C6 successfully demoted several overscored hard-FP images (`results/top_demoted_by_c6.csv`), the asymmetric cap compressed high-quality SPAQ scores, inflating MAE (`15.39`) and forfeiting most of TOPIQ's SRCC advantage (`0.7314` vs `0.8069`).

## Evidence Files in `results/`
All metric tables, per-sample predictions, parity checks, and audit reports backing the numbers above are stored directly in the [`results/`](../results/) directory of this repository.
