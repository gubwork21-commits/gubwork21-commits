"""First-year economics of a hypothetical test bench license. Python 3.9+.

python3 bench_model.py
python3 bench_model.py --price 18000 --vendor-rate 150 --delivery-hours 24
python3 bench_model.py --target-arr 10000000 --benches-per-site 5

All amounts are illustrative US dollars. No customer or employer data.
See second-bench.md for the business assumptions and decision criteria.
"""

import argparse
import math
from fractions import Fraction


def economics(price, customer_rate, vendor_rate, direct_cost, margin, delivery_hours):
    """Return buyer break-even hours, vendor hour budget and first-year margin."""
    inputs = (price, customer_rate, vendor_rate, direct_cost, margin, delivery_hours)
    if not all(math.isfinite(v) for v in inputs):
        raise ValueError("All inputs must be finite numbers.")
    if min(price, customer_rate, vendor_rate) <= 0:
        raise ValueError("Price and hourly rates must be positive.")
    if direct_cost < 0 or delivery_hours < 0 or not 0 <= margin <= 100:
        raise ValueError("Use nonnegative costs and hours, and a margin from 0 to 100.")
    customer_hours = price / customer_rate
    vendor_hours = (price * (100 - margin) / 100 - direct_cost) / vendor_rate
    gross_margin = 100 * (1 - (direct_cost + delivery_hours * vendor_rate) / price)
    return customer_hours, vendor_hours, gross_margin


def scale(price, target_arr, benches_per_site):
    """Compare unit counts at the same nominal license price per bench or per site."""
    if not all(math.isfinite(v) and v > 0 for v in (price, target_arr)):
        raise ValueError("Price and target ARR must be finite and positive.")
    if not isinstance(benches_per_site, int) or benches_per_site <= 0:
        raise ValueError("Benches per site must be a positive integer.")
    licenses = math.ceil(Fraction(str(target_arr)) / Fraction(str(price)))
    return licenses, (licenses + benches_per_site - 1) // benches_per_site


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name, default, help_text in [
        ("price", 12000, "Annual license in USD"),
        ("customer-rate", 100, "Value of a buyer hour saved in USD"),
        ("vendor-rate", 100, "Vendor cost per delivery hour in USD"),
        ("direct-cost", 1000, "Other direct costs per bench in year one in USD"),
        ("margin", 70, "Target gross margin in percent"),
        ("delivery-hours", 26, "Installation and support hours per bench"),
        ("target-arr", 100000000, "Illustrative annual recurring revenue hurdle in USD"),
    ]:
        parser.add_argument("--" + name, default=default, type=float, help=help_text)
    parser.add_argument("--benches-per-site", default=10, type=int)
    args = parser.parse_args()
    try:
        costs = (args.price, args.customer_rate, args.vendor_rate, args.direct_cost, args.margin)
        buyer, vendor, actual = economics(*costs, args.delivery_hours)
        units, sites = scale(args.price, args.target_arr, args.benches_per_site)
    except (ValueError, OverflowError) as exc:
        parser.error(str(exc))
    print(f"Customer break-even: {buyer:.1f} net hours saved in year one")
    if vendor < 0:
        print("Other direct costs alone exceed the target margin budget.")
    else:
        print(f"Vendor delivery budget: {vendor:.1f} hours for year one")
    print(f"Gross margin at {args.delivery_hours:g} hours: {actual:.1f}%")
    print(f"Margin lost per extra 8 hours: {800 * args.vendor_rate / args.price:.1f} pp")
    for hours in [12, 26, 40]:
        direct = args.direct_cost + args.vendor_rate * hours
        margin = economics(*costs, hours)[2]
        print(f"{hours} hours | USD {direct:,.2f} direct cost | {margin:.1f}% gross margin")
    print(f"ARR hurdle: USD {args.target_arr:,.2f}")
    print(f"Per bench: {units:,} licenses minimum, {sites:,} sites at {args.benches_per_site} benches/site")
    print(f"Flat site license at the same price: {units:,} sites minimum")


if __name__ == "__main__":
    main()
