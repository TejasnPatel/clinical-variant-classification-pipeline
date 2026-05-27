# clinical-variant-classification-pipeline
# 🧬 Variant Interpretation Pipeline (ACMG-style)

## Overview
This project simulates a clinical genomics workflow for variant filtering and interpretation using simplified ACMG-style rules.

## What it does
- Filters rare genetic variants
- Applies rule-based classification
- Categorizes variants as:
  - Pathogenic
  - Likely Pathogenic
  - VUS (Variant of Uncertain Significance)
- Generates summary report

## Tools Used
- Python (Pandas)
- SQL basics

## How to run

```bash
pip install pandas
python scripts/01_filter_variants.py
python scripts/02_classify_acmg.py
python scripts/03_summary_report.py
