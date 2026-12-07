# Sudanese Sickle Cell Landscape

**Author:** Njood Basheer Salih Musa - Biotechnology, Al-Neelain University  
**Focus:** HBB E6V Mutation, Population Genetics & CRISPR Design for Sudan

## Overview
This project maps the landscape of Sickle Cell Disease (SCD) in Sudan, from the molecular mutation to population prevalence and a CRISPR-based correction strategy.

## Key Findings

### Day 1 - HBB E6V Mutation
- **Mutation:** GAG (Glu) -> GTG (Val) at Codon 6 of HBB gene
- **Effect:** Glutamic acid replaced by Valine, causing HbS polymerization
- **GC Content:** 58.33% in the target region

### Day 2 - Darfur vs Khartoum
- **Darfur:** 15% HbS / 85% HbA - High prevalence region
- **Khartoum:** 3% HbS / 97% HbA - Low prevalence region
- **Interpretation:** 5x higher burden in Darfur, highlighting need for targeted screening

### Day 3 - CRISPR Design for E6V Correction
- **Best Guide:** `AGTCTGCCGTTACTGCCCTG`
- **PAM:** CCT
- **GC Content:** 60.0%
- **Distance to E6V:** 7 bp
- **Strategy:** ABE8e Adenine Base Editing (A-to-G) to revert GTG -> GAG

## Project Structure
- `hbb_analysis.py` - Day 1: E6V mutation analysis
- `darfur_analysis.py` - Day 2: Darfur vs Khartoum visualization
- `crispr_design.py` - Day 3: CRISPR guide design
- `darfur_vs_khartoum.png` - Visualization plot

## How to Run
```bash
python hbb_analysis.py
python darfur_analysis.py
python crispr_design.py
