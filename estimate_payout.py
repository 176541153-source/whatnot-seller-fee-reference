#!/usr/bin/env python3
"""Estimate US Whatnot seller fees, net payout, and profit for a single order."""
import argparse

def main() -> None:
    p = argparse.ArgumentParser(description="Estimate Whatnot US seller payout")
    p.add_argument("--price", type=float, required=True, help="Item sale price (USD)")
    p.add_argument("--buyer-shipping", type=float, default=0.0, help="Buyer-paid shipping (USD)")
    p.add_argument("--tax", type=float, default=0.0, help="Buyer sales tax (USD)")
    p.add_argument("--cogs", type=float, default=0.0, help="Item cost of goods (USD)")
    p.add_argument("--commission-rate", type=float, default=0.08, help="Commission rate (default 0.08)")
    p.add_argument("--processing-rate", type=float, default=0.029, help="Processing rate (default 0.029)")
    p.add_argument("--fixed-fee", type=float, default=0.30, help="Fixed processing fee (default 0.30)")
    p.add_argument("--seller-shipping", type=float, default=0.0, help="Seller-paid shipping adjustment (USD)")
    args = p.parse_args()

    commission = round(args.price * args.commission_rate, 2)
    processing_base = args.price + args.buyer_shipping + args.tax
    processing = round(processing_base * args.processing_rate + args.fixed_fee, 2)
    net_payout = round(args.price - commission - processing - args.seller_shipping, 2)
    profit = round(net_payout - args.cogs, 2)

    print(f"Sale Price:       ${args.price:.2f}")
    print(f"Commission:      -${commission:.2f}")
    print(f"Processing Fee:  -${processing:.2f} (on ${processing_base:.2f} gross)")
    print(f"Seller Shipping: -${args.seller_shipping:.2f}")
    print(f"Est. Net Payout:  ${net_payout:.2f}")
    print(f"Est. Net Profit:  ${profit:.2f} (after ${args.cogs:.2f} COGS)")

if __name__ == "__main__":
    main()
