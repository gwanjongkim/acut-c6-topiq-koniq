# A-CUT C6 TOPIQ + KonIQ Cap

#### A-CUT Capstone Project — Mobile Image Quality and Aesthetic Assessment

> Evaluated C6 formula: min(0.7 * TOPIQ + 0.3 * KonIQ, KonIQ + 8)

## Introduction

Evaluation of the C6 formula which attempts to cap TOPIQ scores using KonIQ. The formula used is: min(0.7 * TOPIQ + 0.3 * KonIQ, KonIQ + 8).

- **Role**: Evaluated but not selected.
- **Task**: Image Quality and Aesthetic Assessment.

## Model / Method

Experimental signal combination intended to mitigate TOPIQ overscoring. Under official benchmarking, it underperformed compared to the TOPIQ+FLIVE hybrid and was subsequently rejected for production.

- **Artifacts**: Inferred from scripts

## Dataset and Benchmark

- Benchmark results are summarized below. See `docs/benchmark_summary.md` for detailed per-dataset analysis.
- Note: Large datasets are excluded due to size/license constraints.

## Model Weights / Artifacts

- Due to size constraints, artifacts larger than 50MB are not included in this repository.
- Recommended hosting: GitHub Releases.
- See `models/download.md`.

## Repository Structure

```
.
├── configs/
├── docs/
├── models/
├── results/
├── scripts/
└── requirements.txt
```

## Requirements

Please refer to `requirements.txt`. Minimal dependencies include `torch`, `tensorflow`, `numpy`, and `pillow`.

## Quick Start

```bash
pip install -r requirements.txt
python scripts/benchmark_technical_iqa_signals_with_c6_20260604.py
```
*(Verify path assumptions in `docs/reproduction_notes.md`)*

## Results

| Dataset | Metric | Value | Evidence Path | Decision |
|---------|--------|-------|---------------|----------|
| Official Protocol | C6 SRCC | 0.7314 | outputs/official_protocol_technical_signal_benchmark_20260604/report.md | Rejected |
| Official Protocol | C6 PLCC | 0.8100 | outputs/official_protocol_technical_signal_benchmark_20260604/report.md | Rejected |
| Official Protocol | C6 MAE | 13.67 | outputs/official_protocol_technical_signal_benchmark_20260604/report.md | Rejected |

## Limitations

- Results are based on local reproduction and may not exactly match original papers.
- See `docs/model_card.md` for detailed limitations.

## Citation

```bibtex
@misc{acut_c6_2026,
  title        = {A-CUT C6 TOPIQ + KonIQ Cap: Mobile Image Quality and Aesthetic Assessment Model},
  author       = {Kim, Gwanjung},
  year         = {2026},
  note         = {Capstone project repository}
}
```
### Original References

- Internal A-CUT Experiment (C6 Signal Design)

## Related Repositories

- [A-CUT Public Model Repositories](..)
