#!/usr/bin/env python3
"""Add PayPal to the payment line on the donate page.

Run this ONLY when PayPal appears as an option on Stripe's secure payment page (the charity's
PayPal Business account must be linked and PayPal switched on in Stripe's payment methods):

    python3 scripts/enable-paypal.py

Then commit and push. It stops with an error if it has already been run.
"""
import pathlib, sys
f = pathlib.Path(__file__).resolve().parent.parent / "donate.html"
s = f.read_text()
old = "by card, Apple Pay or Google Pay."
new = "by card, Apple Pay, PayPal or Google Pay."
if s.count(old) != 1:
    sys.exit("Could not find the payment line exactly once. Has PayPal already been added?")
f.write_text(s.replace(old, new))
print("PayPal added to the donate page. Check it locally, then commit and push.")
