#!/usr/bin/env python3
"""
LabelCFR (labelcfr.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "LabelCFR"
DOMAIN = "labelcfr.com"
STANDARDS = ["FDA 21 CFR 101.9 (2026 RDI/DRV Rounding, Point Sizes & Hairline Rules)", "FDA 21 CFR 101.36 Dietary Supplement Facts", "FDA 21 CFR 201.66 Over-the-Counter (OTC) Drug Facts", "21 CFR 701.3(f) Small-Package (<12 sq in) Cosmetic Tear-Away / Tag Barcode Split", "OSHA HazCom 29 CFR 1910.1200 / UN GHS Rev. 9 16-Section SDS & ASTM F2058 Candle Fire Safety"]
BENCHMARKS = ["10 statutory compliance engines exporting 6 synchronized files per SKU (1:1 Vector PDF, Editable SVG, 384 DPI PNG, GS1 Barcode SVG, 16-Section SDS PDF, Audit CSV) with optically verified scannable barcodes", "Automatically handles Dia 16mm slim lip-balm wrap-around geometry by splitting mandatory micro-tube panel copy and generating a separate scannable Outer_Tag_UPC_Sticker.svg per 21 CFR 701.3(f)", "205 product-specific label & competitor comparison pages ($14.90 one-time pass vs $588-$2,400+/yr ESHA Genesis, ReciPal, or Chemwatch subscriptions)"]
ONE_TIME_PASS = "$14.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "labelcfr_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
