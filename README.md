# Home Service Ops Math — Open Bid, Route Payback & Payment Fee Worksheets

Open, vendor-neutral spreadsheets and formulas for US residential/commercial cleaning and lawn-care operators. Every worksheet uses transparent math with zero email gates or hidden multipliers.

Prefer a browser calculator with live presets? Use the free interactive versions at [HomeServStack Tools](https://homeservstack.com/tools/).

---

## 1. Cleaning Bid Margin vs. Markup Worksheet

- **Spreadsheet file**: [`templates/cleaning-bid-worksheet.csv`](templates/cleaning-bid-worksheet.csv) (opens directly in Excel, Google Sheets, or LibreOffice Calc with live formulas)
- **Interactive web calculator**: [Cleaning Bid Calculator — HomeServStack](https://homeservstack.com/tools/cleaning-bid-calculator/)

### Core Formulas
- `Labor Hours = Cleanable Sq Ft / Production Rate (sq ft/hr)`
- `Burdened Wage = Base Hourly Wage * (1 + Payroll Burden % / 100)`
- `Direct Cost = (Labor Hours * Burdened Wage) + Supplies per Visit`
- `Bid per Visit = Direct Cost / (1 - Target Gross Margin % / 100)`

> **Why not multiply by `(1 + 0.35)`?** Adding 35% **markup** leaves only a **25.9% gross margin**. Dividing direct cost by `(1 - 0.35)` produces a true **35.0% gross margin**.

### Worked Default Example (2,000 sq ft @ 600 sq ft/hr, $18/hr, 18% burden, $15 supplies, 35% margin)
- Labor hours: `3.33 hrs`
- Burdened wage: `$21.24 / hr`
- Direct cost: `$70.80 labor + $15.00 supplies = $85.80`
- **Bid per visit**: `$132.00` (`$0.066 / sq ft`, `$39.60 / labor-hr`, `$46.20` gross profit)
- Monthly (4 visits): `$528.00`

---

## 2. Lawn Care Route Optimization Payback Worksheet

- **Spreadsheet file**: [`templates/lawn-route-payback-worksheet.csv`](templates/lawn-route-payback-worksheet.csv)
- **Interactive web calculator**: [Lawn Care Route Payback Calculator — HomeServStack](https://homeservstack.com/tools/lawn-care-route-payback/)

### Core Formulas
- `Truck Hours Saved / mo = Routes * (Minutes Saved per Route per Day / 60) * Operating Days`
- `Crew Hours Recovered / mo = Truck Hours Saved * Workers per Route`
- `Labor Savings / mo = Crew Hours Recovered * Burdened Crew Hourly Wage`
- `Fuel & Mileage Savings / mo = Routes * Miles Cut per Route per Day * Operating Days * Cost per Mile`
- `Net Monthly Benefit = Labor Savings + Fuel Savings - Monthly Software Cost`
- `Labor Break-Even = Monthly Software Cost / Burdened Crew Hourly Wage`

### Worked Default Example (2 routes, 2 workers/truck, 20 min & 8 mi cut/day, 21 days/mo, $18.82/hr BLS May 2025 median, $0.70/mi, $100/mo software)
- Truck hours freed: `14.0 hrs/mo` (~`33` extra 25-min stops)
- Crew hours recovered: `28.0 crew-hrs/mo`
- Labor value: `$526.96/mo`
- Fuel/mileage savings: `336 miles * $0.70 = $235.20/mo`
- **Net monthly benefit**: `$662.16/mo` (labor break-even: `5.3 crew-hrs/mo`, or `3.8 drive min / route / day`)

---

## 3. Payment Processing vs. Flat SaaS Fee Comparison

- **Spreadsheet file**: [`templates/payment-fee-vs-saas-worksheet.csv`](templates/payment-fee-vs-saas-worksheet.csv)
- **Interactive web calculators**: [Cleaning Software Cost Calculator](https://homeservstack.com/tools/cleaning-software-cost/) · [Lawn Software Cost Calculator](https://homeservstack.com/tools/lawn-software-cost/)

### Worked 5-Person Cleaning Shop Example (110 visits/mo × $217.91 avg ticket = $23,970.10/mo)
- Standard online card (`2.9% + $0.30`): **`$728.13/mo`** (`4.9x` a `$149/mo` 5-user SaaS plan)
- Card-on-file (`3.49%`): **`$836.56/mo`** (`+$108.43/mo` vs. `2.9% + $0.30`)
- ACH bank transfer (`1.0%`): **`$239.70/mo`** (shifting 25% of volume from `2.9% + $0.30` card to `1%` ACH saves **`$122.11/mo`**)

---

## Verify All Numbers Locally

```bash
python3 calc_verify.py
```

## License

MIT — see [`LICENSE`](LICENSE). Maintained by [HomeServStack](https://homeservstack.com/).
