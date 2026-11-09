# Reproduction & Execution Notes — A-CUT C6 TOPIQ + KonIQ Cap Policy

## Environment Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Available Scripts (`scripts/`)
```bash
python scripts/audit_script.py --help
python scripts/benchmark_technical_iqa_signals_20260604.py --help
```

## Preprocessing & Parity Verification
- **Input Specification**: Paired `topiq_score` and `koniq_score` on `[0, 100]` scale
- **Output Specification**: Capped technical score on `[0, 100]` scale
- Ensure EXIF orientation transposition (`ImageOps.exif_transpose`) is applied prior to resizing so portrait smartphone photos are not evaluated rotated.
