---
name: trip-expense-tracker
description: Build or repair a multi-currency trip expense workbook that reconciles cash acquisition, card payments, fees, reimbursements and remaining cash in a configurable base currency.
---

# Trip Expense Tracker

Report total trip outlay, reimbursable expenses and remaining cash separately. Outlay includes card purchases and external cash funding, even for money still on hand.

Use an available spreadsheet tool to create the workbook. If file creation is unavailable, provide the tables and formulas and identify the missing workbook.

## Step 1: Ask (only what is missing)

1. **Base currency**: the one all totals use (e.g. CNY, USD). Default: ask.
2. **Primary cash currency**: the main destination currency obtained as cash (e.g. UZS).
3. **Other currencies** paid in (card currency, home currency, etc.).
4. **Cards** used (names or last four digits).
5. **Reimbursable categories** (e.g. visa fee only).
6. **Trip dates**.

Never hard-code a currency. Everything reads from Settings.

## Step 2: Workbook structure

Sheet order: `Summary`, `Expenses`, `Cash_in`, `Rates`, `Lists`. Sheet names have no spaces.

Each data range is an Excel Table with the `tbl` prefix: `tblExpenses`, `tblCashIn`, `tblRates`, and one single-column table per list (`tblCategories`, `tblCurrencies`, `tblMethods`, `tblCards`, `tblSources`, `tblYesNo`). Use a separate `tblFundingMethods` list for Cash_in.

**Settings** (top of Rates, rows 1-2, tables start in row 4): named cells `Base_currency` and `Cash_currency`, each with a dropdown from `tblCurrencies`. Cash_currency sets the primary cash display. Use row currencies for all balances and conversions.

### tblExpenses (one row per payment)
`Date | Category | Description | Amount | Currency | Amount_base | Method | Card | Reimb | Note`
- Amount_base: `=[@Amount]/XLOOKUP([@[Currency]],tblRates[Currency],tblRates[Official_per_base])`
- Method is Card or Cash. Card is filled only when Method = Card.
- Reimb is Yes only for reimbursable items. Never subtract the reimbursement from the row.

### tblCashIn (one row per cash received)
`Date | Source | Description | Amount | Currency | Cost | Cost_currency | Method | Card | Cost_base | Rate_got`
- Source: ATM, Exchange, Person. Set Method to `Card`, `Other external`, `Tracked cash` or `No cost`. Fill the Card column for card-funded receipts. A tracked-cash exchange credits Amount in Currency and debits Cost in Cost_currency. Record it once in Cash_in. If an existing row says only Cash and its funding source is unclear, ask before reclassifying it and flag affected totals as pending.
- Amount is the cash actually received after any fee withheld from the proceeds. Cost is the amount paid in Cost_currency, including any fee paid together in that currency. Log a separately posted fee once in Expenses with its actual currency and payment method. For cash received at no cost, such as a gift or repayment, set Method to `No cost`, Cost to zero and Cost_currency to Base_currency.
- Cost_base: `=[@Cost]/XLOOKUP([@[Cost_currency]],tblRates[Currency],tblRates[Official_per_base])`. Always use Official_per_base here, never an effective rate (circular).
- For a bundled reimbursable fee, record its eligible amount and currency in optional `Reimb_fee` and `Fee_currency` columns. Use the currency in which the fee was charged, including the received currency for a withheld fee. Calculate `Reimb_fee_base` with `=IF([@[Reimb_fee]]="","",[@[Reimb_fee]]/XLOOKUP([@[Fee_currency]],tblRates[Currency],tblRates[Official_per_base]))` so changes to Base_currency revalue it. This amount is already included in outlay. When the fee has its own expense row, mark that row reimbursable instead.
- Rate_got: `=IF([@[Cost_base]]=0,"",[@Amount]/[@[Cost_base]])`

### tblRates (units per 1 base currency)
`Currency | Official_rate | Official_per_base`
- Enter Official_rate as units of each row’s currency per one unit of a common reference currency. Give the reference currency a rate of 1. Require one positive rate per used currency, including the base; flag missing, duplicate or invalid rates before displaying dependent totals.
- Official_per_base: `=[@[Official_rate]]/INDEX([Official_rate],MATCH(Base_currency,[Currency],0))`

### Lists
One single-column table per dropdown. Data validation sources: `=INDIRECT("tblCategories[Category]")` etc.

Default categories: Lodging, Food, Local transport, Intercity transport, Tours, SIM, Visa fee, Fees, Shopping, Tips, Other.

## Step 3: Summary (formulas only; columns Item | Value | Note)

Stack blocks vertically with a blank row and a coloured title row between them:

1. **Headline.** Add Cost_base for `Card` and `Other external` receipts to card purchases. Exclude tracked-cash exchanges from external funding. Total the flagged expense amounts and any bundled Reimb_fee_base once, then subtract that reimbursement total from outlay for personal outlay.
2. **Cash exchange.** For each received currency, divide the units received in paid acquisitions by their total Cost_base to get units per base. Compare the paid cost with the official value of those same receipts to show the difference and percentage of official value. Separate fees from the exchange spread only when the fee amounts are documented. Omit ratios with no positive denominator. Gifts stay in balances.
3. **By card.** Sum card purchases and card-funded cash acquisition per card. Show other external funding separately so the combined total matches headline outlay. Report cash-paid reimbursables separately from card-paid reimbursables.
4. **Cash balances.** In each currency, subtract cash expenses and tracked-cash exchange debits from all cash receipts. Convert the remaining balance at its official rate.
5. **By category.** Sum expense rows by category at official rates. Add two separate reconciliation rows: remaining cash at official rates, and a funding adjustment. Calculate it as `external acquisition cost − official value of all cash receipts + official value of tracked-cash exchange debits`. It can be negative, for example when cash was a gift.
6. **Checks.** Compare the category reconciliation and the card-plus-other-funding total independently to headline outlay, within base-currency rounding tolerance. Flag negative cash balances, unresolved funding and missing rate inputs. A missing value must not produce an “OK” check.

For example, at one cash unit per base unit, receiving 100 units for 110 and spending 60 gives 60 of expenses + 40 remaining + 10 funding adjustment = 110 outlay.

Headings that name the currency use formulas such as `="Total trip outlay ("&Base_currency&")"`.

## Design rules

- Dates are real dates, displayed `yyyy-mm-dd`. Date is always column A.
- Same header style on every sheet; freeze row 1 of data sheets.
- Yellow fill = typed input, grey = formula.
- Number formats: `#,##0` for large-unit currencies, `#,##0.00` for others.
- Column names have no spaces or brackets. Use structured references for calculated columns.
- Headers must contain no trailing spaces.
- Do not count cash twice: spending cash is recorded in Expenses (Method = Cash) but only externally funded acquisition cost enters the trip outlay.

## Daily use (tell the user)

Log each payment and each cash receipt the same day, identify the funding method and applicable card, keep receipt photos for reimbursable items, then open Summary and confirm every check says OK.

## Known pitfalls

- `Base_currency` must be a workbook-scoped name pointing at the value cell. Do not quote it inside formulas.
- Table structured references need Excel; Google Sheets needs plain ranges instead.
- If a reimbursement is paid in another currency, keep the original amount and currency on that row.
