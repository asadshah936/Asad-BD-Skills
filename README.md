# Transfopower Agent Skills

This repository contains 3 Python-based skills designed to automate daily cognitive tasks for Syed Asad Zulfiqar at Transfopower Industries.

## 1. Proposal Generator (`proposal_generator.py`)
**Problem**: Drafting custom proposals for transformers and switchgear is repetitive and time-consuming.
**Solution**: Generates professional, formatted proposals instantly based on product specs.
**Time Saved**: ~25 mins per proposal.

### Usage
```bash
python proposal_generator.py --type transformer --client_name "ABC Textiles" --product_name "500kVA Transformer" --quantity 2 --unit_price 1500000
```
**Options**:
- `--type`: `transformer` or `switchgear`
- `--client_name`: Name of the client
- `--product_name`: Product description
- `--quantity`: Number of units
- `--unit_price`: Price per unit
- (Optional) `--capacity`, `--cooling`, `--voltage` (for transformers)

---

## 2. Negotiation Advisor (`negotiation_advisor.py`)
**Problem**: Analyzing margins and formulating counter-offers requires manual calculation and mental effort.
**Solution**: Calculates margins, compares against targets, and suggests a "Accept", "Negotiate", or "Walk Away" strategy with a drafted email response.
**Time Saved**: ~15 mins per deal analysis.

### Usage
```bash
python negotiation_advisor.py --cost 1000000 --offer 1150000 --target_margin 0.20
```
**Options**:
- `--cost`: Total cost of the product/project
- `--offer`: Client's offer price
- `--target_margin`: Desired profit margin (decimal, default 0.20)
- `--min_margin`: Minimum acceptable margin (decimal, default 0.10)

---

## 3. Report Synthesizer (`report_synthesizer.py`)
**Problem**: Compiling weekly updates from Production, Sales, and HR into an executive brief is tedious.
**Solution**: Reads raw text files from different departments and formats them into a standard "Weekly Executive Brief".
**Time Saved**: ~55 mins per week.

### Usage
1. Create text files `production.txt`, `sales.txt`, `hr.txt` with bullet points.
2. Run the script:
```bash
python report_synthesizer.py
```
**Options**:
- `--production`, `--sales`, `--hr`: Paths to input files (defaults provided)
- `--output`: Output filename

---

## Total Estimated Time Saved
- **Proposals**: 2-3 hours/week (assuming 5-6 proposals)
- **Negotiations**: 1-2 hours/week
- **Reporting**: 1 hour/week
- **Total**: ~5 hours/week saved on repetitive tasks.
