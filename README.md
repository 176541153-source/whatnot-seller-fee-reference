# Whatnot US Seller Fee & Payout Reconciliation Reference

Structured fee formulas, a reconciliation checklist for Whatnot **Weekly Orders Report CSV** exports, and a zero-dependency Python payout estimator for US live sellers.

For an interactive browser calculator and instant Weekly Orders CSV reconciliation (runs locally in your browser without connecting your Whatnot account), use **[Payout Diff](https://payoutdiff.top/)**.

## Typical US Whatnot Fee Components

When comparing an expected sale profit against actual payout deposits, remember that payment processing is calculated on the **total buyer charge** (item price + buyer-paid shipping + buyer sales tax), while commission applies to the item sale price:

- **Standard US Commission**: `8%` of item sale price (varies for specific electronics/coins/bullion categories—verify in your Seller Hub).
- **Payment Processing Fee**: `2.9%` of `(item price + buyer shipping + sales tax)` + `$0.30` fixed fee per order.
- **Seller-Side Adjustments**: Seller-covered shipping overages, giveaway shipping costs, and coupons/discounts.

## Quick CLI Estimator

```bash
python3 estimate_payout.py --price 45 --buyer-shipping 8.77 --tax 3.60 --cogs 18
```

## Weekly Orders Report Reconciliation Checklist

1. Export your **Weekly Orders Report CSV** from Whatnot Seller Hub.
2. Separate **giveaways** and **bundled shipments** from standard paid orders so shipping subsidies do not distort per-item margin.
3. Verify whether `buyer_shipping` and `tax` were included in the payment processing base (`2.9% + $0.30`).
4. Flag any order where `expected_net - actual_payout` exceeds `$0.05` (often caused by weight upgrades, promo fees, or category commission tier differences).

## Browser Tool

- **[Payout Diff — Whatnot Fee Calculator & CSV Reconciler](https://payoutdiff.top/)** — Free calculator across seller markets, free sample report preview, and local browser CSV reconciliation with optional full report export.

## License

MIT
