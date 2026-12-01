#!/usr/bin/env python3
"""Add the Safeguarding policy (corrected version from Mani Khiroya, 1 December 2026).

Run from the site folder after unzipping kiauk-safeguarding.zip into it:

    python3 scripts/add-safeguarding.py

The page (safeguarding-policy.html) is the trustees' text. The only change is that the two trustees' personal
mobile numbers in the key contacts table are replaced by "number is in the outreach kit"; the public numbers stay.
This script adds the page to the policies page and the sitemap, and links it (and the Code of Conduct, Appendix D)
from the Volunteer policy. It stops with an error if it has already been run.
"""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
def read(n): return (root / n).read_text()
def write(n, s): (root / n).write_text(s)
def swap(s, old, new, label):
    if s.count(old) != 1:
        sys.exit(f"Could not apply '{label}': expected one match, found {s.count(old)}. Has this already been run?")
    return s.replace(old, new)

if not (root / "safeguarding-policy.html").exists():
    sys.exit("safeguarding-policy.html is missing. Unzip kiauk-safeguarding.zip into the site folder first.")
page = read("safeguarding-policy.html")
if "07768" in page or "07956" in page:
    sys.exit("The page still contains a personal phone number. Stop.")
if "safeguarding-policy.html" in read("sitemap.xml"):
    sys.exit("Already run: the sitemap already lists the safeguarding policy.")

write("policies.html", swap(read("policies.html"), "    <h2>Raising a concern</h2>\n    <ul>\n",
  '    <h2>Raising a concern</h2>\n    <ul>\n'
  '      <li><a href="/safeguarding-policy.html">Safeguarding adults and children policy</a>: how we keep people safe and what to do if you are worried.</li>\n',
  "policies page"))
write("sitemap.xml", swap(read("sitemap.xml"), "</urlset>",
  "  <url>\n    <loc>https://kiauk.org/safeguarding-policy.html</loc>\n  </url>\n</urlset>", "sitemap"))
write("volunteer-policy.html", swap(read("volunteer-policy.html"),
  "It should be read with our Safeguarding Policy, Code of Conduct, ",
  'It should be read with our <a href="/safeguarding-policy.html">Safeguarding Policy</a>, '
  '<a href="/safeguarding-policy.html#appendix-d-volunteer-code-of-conduct-and-safeguarding-declaration">Code of Conduct</a>, ',
  "volunteer policy links"))
print("Done. Check the pages locally, then commit and push.")
