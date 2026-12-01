#!/usr/bin/env python3
"""Policy update of 1 December 2026 (trustee-approved final versions from Mani Khiroya).

Run from the site folder after unzipping kiauk-policies-dec1.zip into it:

    python3 scripts/add-policies-dec1.py

It updates the date lines on the five live policy pages, corrects the data protection trustee's name
(Harbeer Danga), tidies a doubled email link on the complaints and whistleblowing pages, adds the Volunteer
policy and the Privacy notice for volunteers and trustees (already unzipped as volunteer-policy.html and
volunteer-trustee-privacy.html) to the policies page, and adds both pages to the sitemap.
The donate page, donation terms wording, privacy policy wording and complaints/whistleblowing wording are unchanged.
It stops with an error if it has already been run.
"""
import pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
def read(n): return (root / n).read_text()
def write(n, s): (root / n).write_text(s)
def swap(s, old, new, label, count=1):
    if s.count(old) != count:
        sys.exit(f"Could not apply '{label}': expected {count} match(es), found {s.count(old)}. Has this already been run?")
    return s.replace(old, new)

NEW = ("volunteer-policy.html", "volunteer-trustee-privacy.html")
for n in NEW:
    if not (root / n).exists():
        sys.exit(f"{n} is missing. Unzip kiauk-policies-dec1.zip into the site folder first.")
if "volunteer-policy.html" in read("sitemap.xml"):
    sys.exit("Already run: the sitemap already lists the volunteer policy.")

D, R = "1 December 2026", "1 December 2027"

write("complaints.html", swap(read("complaints.html"),
  "Approved by the Board of trustees: 28/11/26 Next review: 28/11/27", f"Approved by the Board of trustees: {D} Next review: {R}", "complaints date"))
write("whistleblowing.html", swap(read("whistleblowing.html"),
  "Approved by the Board of trustees: 28/11/26 Next review: 28/11/27", f"Approved by the Board of trustees: {D} Next review: {R}", "whistleblowing date"))
write("terms.html", swap(read("terms.html"),
  "Last updated: 28/11/26</p>", f"Last updated: {D} Next review: {R}</p>", "terms date"))
write("privacy.html", swap(read("privacy.html"),
  "Last updated: 28/11/26 by the Board of Trustees", f"Last updated by the Board of Trustees: {D} Next review: {R}", "privacy date"))
s = read("people-we-support-privacy.html")
s = swap(s, "updated on: 28/11/26</p>", f"updated on: {D} Next review: {R}</p>", "people-we-support date")
s = swap(s, "Herbie Danga", "Harbeer Danga", "data protection trustee name")
write("people-we-support-privacy.html", s)

# doubled email links (link inside a link) on two pages
dbl = '<a href="mailto:contact@kiauk.org"><u><a href="mailto:contact@kiauk.org">contact@kiauk.org</a></u></a>'
one = '<a href="mailto:contact@kiauk.org">contact@kiauk.org</a>'
write("complaints.html", swap(read("complaints.html"), dbl, one, "complaints email links", 3))
write("whistleblowing.html", swap(read("whistleblowing.html"), dbl, one, "whistleblowing email links", 2))

# policies page
s = read("policies.html")
s = swap(s, "    <h2>Raising a concern</h2>",
 '    <h2>Volunteers and trustees</h2>\n    <ul>\n'
 '      <li><a href="/volunteer-policy.html">Volunteer policy</a>: how we recruit, support and value volunteers, and what we ask of them.</li>\n'
 '      <li><a href="/volunteer-trustee-privacy.html">Privacy notice for volunteers and trustees</a>: what we keep, why, and your rights.</li>\n'
 '    </ul>\n    <h2>Raising a concern</h2>', "policies page section")
write("policies.html", s)

# sitemap
m = read("sitemap.xml")
urls = "".join(f"  <url>\n    <loc>https://kiauk.org/{n}</loc>\n  </url>\n" for n in NEW)
write("sitemap.xml", swap(m, "</urlset>", urls + "</urlset>", "sitemap"))
print("Done. Check the pages locally, then commit and push.")
