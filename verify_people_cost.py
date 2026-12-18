"""Check the synthetic people cost CSV. Standard library only.
Usage: python3 verify_people_cost.py   (run from this folder)
All figures are synthetic. The 42% charges rate and the EUR 135 monthly benefits
(90 meal vouchers + 45 health cover) are demonstration assumptions, not legal rates."""
import csv, collections
rows = list(csv.DictReader(open("people-cost-model-synthetic.csv")))
errors = 0
for r in rows:
    g, c, b, t = (float(r[k]) for k in ("gross_pay_eur", "employer_charges_eur", "benefits_eur", "employer_cost_eur"))
    h = int(r["headcount"])
    if abs(c - 0.42 * g) > 0.011: errors += 1
    if abs(b - 135 * h) > 0.011: errors += 1
    if abs(g + c + b - t) > 0.011: errors += 1
tot = collections.defaultdict(float)
for r in rows: tot[r["scenario"]] += float(r["employer_cost_eur"])
print(len(rows), "rows,", errors, "errors")
for k, v in tot.items(): print(f"{k}: {v:,.2f}")
