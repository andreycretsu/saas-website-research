"""Recompute the headline figures in README.md from the CSV files. Python 3, no dependencies."""
import csv
from pathlib import Path
from statistics import median

HERE = Path(__file__).parent
DATA = HERE / "data" if (HERE / "data").is_dir() else HERE  # Zenodo keeps all files in one folder


def rows(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def show(label, part, whole):
    print(f"  {label}: {part} of {whole} ({100 * part / whole:.1f}%)")


sites = [r for r in rows("saas-after-hours-2026.csv") if r["in_analysis"] == "yes"]
n = len(sites)
can_try = lambda r: r["self_serve_cta"] == "yes" or r["interactive_demo"]
instant = lambda r: can_try(r) or r["scheduler"] or r["ai_agent"] or r["video"]
print("After-hours options, 13 November 2026")
show("'Book a demo' or 'talk to sales' button", sum(r["demo_cta"] == "yes" for r in sites), n)
show("Self-serve sign-up or trial", sum(r["self_serve_cta"] == "yes" for r in sites), n)
show("No way to try the product", sum(not can_try(r) for r in sites), n)
show("'Book a demo' button and no self-serve sign-up", sum(r["demo_cta"] == "yes" and r["self_serve_cta"] != "yes" for r in sites), n)
show("Nothing a visitor can do immediately", sum(not instant(r) for r in sites), n)
show("Live chat widget", sum(bool(r["live_chat"]) for r in sites), n)
show("Interactive demo tool", sum(bool(r["interactive_demo"]) for r in sites), n)
show("AI agent", sum(bool(r["ai_agent"]) for r in sites), n)

pages = [r for r in rows("saas-pricing-pages-2026.csv") if r["pricing_page_read"] == "yes"]
n = len(pages)
print("Pricing pages, 14 November 2026")
for col, label in [
    ("shows_price", "Shows at least one price"),
    ("contact_sales", "Offers contact sales"),
    ("enterprise_tier", "Mentions an enterprise tier"),
    ("free_plan", "Free plan"),
    ("usage_based", "Charges by usage"),
    ("per_seat", "Charges per seat"),
]:
    show(label, sum(r[col] == "yes" for r in pages), n)
trials = [r["trial_days"] for r in pages if r["trial_days"]]
show("States a trial length", len(trials), n)
show("14 days, of those stating a length", trials.count("14"), len(trials))
print("  Median stated annual discount:", median(float(r["annual_discount_pct"]) for r in pages if r["annual_discount_pct"]), "%")

flows = [r for r in rows("saas-signup-flows-2026.csv") if r["destination"] != "did not load"]
forms = [r for r in flows if r["destination"] == "sign-up form"]
print("Sign-up flows, 14 November 2026")
show("Start button led to a sign-up form", len(forms), len(flows))
# Peakflo was corrected to a sign-up form on 28 December 2026, but its fields were not read in November
forms = [r for r in forms if r["first_screen_fields"]]
n = len(forms)
show("Start button led to a demo or sales form", sum(r["destination"] == "demo or sales form" for r in flows), len(flows))
print("  Median fields on the first screen:", median(int(r["first_screen_fields"]) for r in forms))
show("Google sign-in", sum(r["google"] == "yes" for r in forms), n)
show("Microsoft sign-in", sum(r["microsoft"] == "yes" for r in forms), n)
show("SSO or SAML", sum(r["sso_saml"] == "yes" for r in forms), n)

print("Onboarding and demo tools, November 2026 (companies found using a tool, not a random sample)")
for r in rows("saas-onboarding-demo-tools-2026.csv")[:6]:
    print(f"  {r['tool']} ({r['category']}): {r['companies']} of 1,125 ({r['share_of_all_companies_pct']}%)")
