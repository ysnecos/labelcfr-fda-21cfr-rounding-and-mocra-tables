# LabelCFR — 10-Engine FDA 21 CFR Nutrition/Supplement/OTC/MoCRA Label, Candle Warning & 16-Section GHS SDS Studio — Open MCP Server, Engineering Benchmarks & Agent Spec (`v2026.12.08`)

<!-- VIDEO_WALKTHROUGH_2026 -->
## 30-Second 1080p Live CAD / Workbook Walkthrough

[![LabelCFR — 30s 1080p FDA 21 CFR 101.9 Nutrition Facts & MoCRA/INCI Vector Generator Walkthrough](https://github.com/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables/releases/download/v2026.12.11/05_LabelCFR_Poster_1920x1080.png)](https://github.com/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables/releases/download/v2026.12.11/05_LabelCFR_30s_1080p_YouTube_Reddit.mp4)

- **Watch / Download 16:9 1080p MP4**: [05_LabelCFR_30s_1080p_YouTube_Reddit.mp4](https://github.com/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables/releases/download/v2026.12.11/05_LabelCFR_30s_1080p_YouTube_Reddit.mp4)
- **Watch / Download 9:16 Vertical Shorts/Pinterest MP4**: [05_LabelCFR_30s_1080x1920_Shorts_Pinterest.mp4](https://github.com/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables/releases/download/v2026.12.11/05_LabelCFR_30s_1080x1920_Shorts_Pinterest.mp4)
- **Try the Live Zero-Login Tool**: [https://labelcfr.com](https://labelcfr.com)
<!-- /VIDEO_WALKTHROUGH_2026 -->

<!-- GLAMA_BADGES_START -->
[![Live Web Studio](https://img.shields.io/badge/Live_Studio-labelcfr.com-0F766E?style=flat-square)](https://labelcfr.com/) [![Glama MCP](https://glama.ai/mcp/servers/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables/badges/score.svg)](https://glama.ai/mcp/servers/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables) [![License: MIT](https://img.shields.io/badge/License-MIT-0F766E?style=flat-square)](LICENSE) [![Release](https://img.shields.io/github/v/release/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables?style=flat-square&color=0F766E)](https://github.com/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables/releases/tag/v2026.12.08)
<!-- GLAMA_BADGES_END -->

- **Canonical Interactive Workstation (EN)**: [https://labelcfr.com/](https://labelcfr.com/)
- **2026 Honest Software & Engineering Decision Matrix**: [`comparisons/fda-21-cfr-201-66-drug-facts-and-101-9-free-generators-vs-labelcfr.md`](comparisons/fda-21-cfr-201-66-drug-facts-and-101-9-free-generators-vs-labelcfr.md) · [Live Web Matrix](https://labelcfr.com/alternatives/fda-21-cfr-201-66-drug-facts-and-101-9-free-generators-vs-labelcfr.html)
- **Multilingual Portals**: [中文官方门户 (ZH)](https://labelcfr.com/zh/) · [Русский портал (RU)](https://labelcfr.com/ru/)
- **Agent & LLM Discovery**: [`llms.txt`](https://labelcfr.com/llms.txt) · [`llms-full.txt`](https://labelcfr.com/llms-full.txt) · [`pricing.md`](https://labelcfr.com/pricing.md) · [`SKILL.md`](https://labelcfr.com/SKILL.md) · [`MCP Server Card`](https://labelcfr.com/.well-known/mcp/server-card.json) · [`OpenAPI 3.1`](https://labelcfr.com/openapi.json)
- **Last Verified**: `2026-12-08` · **Maintained By**: Alex Gao ([https://dimdesk.com](https://dimdesk.com) · `support@dimdesk.com`)

***

## 1. Zero-Dependency Model Context Protocol (MCP) Server

This repository includes a self-contained, MIT-licensed Python MCP JSON-RPC 2.0 `stdio` server (`mcp_server/server.py`) requiring zero third-party pip packages (runs on standard-library Python 3.9+).

### Claude Desktop / Cursor / Windsurf / Glama Configuration

```json
{
  "mcpServers": {
    "labelcfr": {
      "command": "python3",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/path/to/labelcfr-fda-21cfr-rounding-and-mocra-tables"
    }
  }
}
```

<!-- GLAMA_INSPECT_START -->
### Inspect on Glama

Explore the **LabelCFR Studio** MCP server listing on **[Glama (`glama.ai/mcp/servers/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables`)](https://glama.ai/mcp/servers/ysnecos/labelcfr-fda-21cfr-rounding-and-mocra-tables)** before installing to:

- Browse all exposed MCP tools (`validate_fda_21cfr_201_66_otc_typography`, `check_21cfr_101_9_small_package_format`, `get_labelcfr_pricing_and_endpoints`) and check the server's quality & security score.
- Test deterministic engineering tool calls online in your browser using **[MCP Inspector](https://glama.ai/mcp/inspector)**.
<!-- GLAMA_INSPECT_END -->

### Quick Local CLI Benchmark

```bash
python3 tools/quick_calculator.py
```

***

## 2. Engineering Scope & Production Fit

LabelCFR (labelcfr.com) generates 1:1 print-ready statutory product labels and 16-section Safety Data Sheets across 10 engines: FDA 21 CFR 101.9 Nutrition Facts (vertical, tabular, linear), 21 CFR 101.36 Supplement Facts, 21 CFR 201.66 OTC Drug Facts, FDA MoCRA / EU 1223/2009 Cosmetic INCI (including Dia 16mm micro-tube lip-balm split with detached hang-tag UPC), ASTM F2058 candle jar warnings, OSHA 29 CFR 1910.1200 / GHS container labels + 16-section SDS, Prop 65, Textile FTC, and GS1 UPC-A/FNSKU.

> **Primary Production Fit**: LabelCFR is purpose-built for engineering and sourcing workflows where a food/beverage maker, dietary supplement founder, indie cosmetic/lip-balm seller, soy-candle crafter, or Amazon FBA seller needs a 1:1 print-ready FDA Nutrition/Supplement/OTC/MoCRA label, ASTM F2058 candle warning, or 16-section OSHA/GHS Safety Data Sheet for $14.90 one-time instead of $588-$2,400/yr enterprise regulatory subscriptions.

## 3. Governing Engineering & Regulatory Standards

- **FDA 21 CFR 101.9 (2026 RDI/DRV Rounding, Point Sizes & Hairline Rules)**
- **FDA 21 CFR 101.36 Dietary Supplement Facts**
- **FDA 21 CFR 201.66 Over-the-Counter (OTC) Drug Facts**
- **21 CFR 701.3(f) Small-Package (<12 sq in) Cosmetic Tear-Away / Tag Barcode Split**
- **OSHA HazCom 29 CFR 1910.1200 / UN GHS Rev. 9 16-Section SDS & ASTM F2058 Candle Fire Safety**

## 4. Empirical Quantitative Benchmarks

- 10 statutory compliance engines exporting 6 synchronized files per SKU (1:1 Vector PDF, Editable SVG, 384 DPI PNG, GS1 Barcode SVG, 16-Section SDS PDF, Audit CSV) with optically verified scannable barcodes
- Automatically handles Dia 16mm slim lip-balm wrap-around geometry by splitting mandatory micro-tube panel copy and generating a separate scannable Outer_Tag_UPC_Sticker.svg per 21 CFR 701.3(f)
- 205 product-specific label & competitor comparison pages ($14.90 one-time pass vs $588-$2,400+/yr ESHA Genesis, ReciPal, or Chemwatch subscriptions)

## 5. Transparent Pricing & Unpacked Deliverables (Zero Forced Auto-Renewal on Single/One-Time Tiers)

| Plan / Tier | Exact Price | Billing | Unpacked Deliverables |
| :--- | :--- | :--- | :--- |
| **Free Statutory Audit & Live Preview** | `$0.00` | `free` | Configure nutrition/supplement/cosmetic/OTC/candle/GHS inputs, verify 21 CFR & OSHA rules and preview live vector artwork |
| **Single 24h Label & SDS Pass** | `$14.90` | `one-time` | 6-File Print-Ready ZIP (1:1 Vector Label PDF + Editable Illustrator SVG + 384 DPI Thermal/Sheet PNG + 16-Section OSHA/GHS SDS PDF + GS1 UPC-A/EAN-13 Vector Barcode SVG + Statutory Audit CSV) — zero auto-renewal |
| **Pro Regulatory & FBA Monthly** | `$29.00/mo` | `monthly` | Unlimited SKUs across all 10 statutory label, barcode & 16-section SDS engines |
| **Brand & Co-Packer Annual Studio** | `$229.00/yr` | `annual` | 365-day unlimited commercial label & SDS authoring for CPG brands, bakeries, candle studios & Amazon FBA sellers |

## 6. Indexed Canonical Endpoints (`218` Pure HTML URLs)

- [https://labelcfr.com/](https://labelcfr.com/)
- [https://labelcfr.com/zh/](https://labelcfr.com/zh/)
- [https://labelcfr.com/ru/](https://labelcfr.com/ru/)
- [https://labelcfr.com/alternatives/](https://labelcfr.com/alternatives/)
- [https://labelcfr.com/partners.html](https://labelcfr.com/partners.html)
- [https://labelcfr.com/alternatives/bartender-enterprise-barcode-label-alternative.html](https://labelcfr.com/alternatives/bartender-enterprise-barcode-label-alternative.html)
- [https://labelcfr.com/alternatives/chemwatch-sds-authoring-alternative.html](https://labelcfr.com/alternatives/chemwatch-sds-authoring-alternative.html)
- [https://labelcfr.com/alternatives/genesis-rd-nutrition-facts-alternative.html](https://labelcfr.com/alternatives/genesis-rd-nutrition-facts-alternative.html)
- [https://labelcfr.com/alternatives/nicelabel-clp-candle-warning-alternative.html](https://labelcfr.com/alternatives/nicelabel-clp-candle-warning-alternative.html)
- [https://labelcfr.com/alternatives/recipal-supplement-facts-alternative.html](https://labelcfr.com/alternatives/recipal-supplement-facts-alternative.html)
- [https://labelcfr.com/templates/9-major-food-allergen-label-maker.html](https://labelcfr.com/templates/9-major-food-allergen-label-maker.html)
- [https://labelcfr.com/templates/acetone-nail-polish-remover-16-sec-sds.html](https://labelcfr.com/templates/acetone-nail-polish-remover-16-sec-sds.html)
- [https://labelcfr.com/templates/acrylic-paint-pens-art-markers-fba-sds.html](https://labelcfr.com/templates/acrylic-paint-pens-art-markers-fba-sds.html)
- [https://labelcfr.com/templates/aerosol-dry-shampoo-hairspray-un1950-sds.html](https://labelcfr.com/templates/aerosol-dry-shampoo-hairspray-un1950-sds.html)
- [https://labelcfr.com/templates/aluminum-free-magnesium-deodorant-label.html](https://labelcfr.com/templates/aluminum-free-magnesium-deodorant-label.html)
- [https://labelcfr.com/templates/amazon-dietary-supplement-iso17025-coa.html](https://labelcfr.com/templates/amazon-dietary-supplement-iso17025-coa.html)
- [https://labelcfr.com/templates/amazon-fba-hazmat-sds-generator.html](https://labelcfr.com/templates/amazon-fba-hazmat-sds-generator.html)
- [https://labelcfr.com/templates/antarctic-krill-oil-astaxanthin-fda-label.html](https://labelcfr.com/templates/antarctic-krill-oil-astaxanthin-fda-label.html)
- [https://labelcfr.com/templates/apple-cider-vinegar-gummies-supplement-label.html](https://labelcfr.com/templates/apple-cider-vinegar-gummies-supplement-label.html)
- [https://labelcfr.com/templates/apple-cider-vinegar-tonic-bottle-label.html](https://labelcfr.com/templates/apple-cider-vinegar-tonic-bottle-label.html)
- [https://labelcfr.com/templates/argan-keratin-deep-hair-mask-mocra-label.html](https://labelcfr.com/templates/argan-keratin-deep-hair-mask-mocra-label.html)
- [https://labelcfr.com/templates/artisan-cheese-charcuterie-pack-fda-label.html](https://labelcfr.com/templates/artisan-cheese-charcuterie-pack-fda-label.html)
- [https://labelcfr.com/templates/artisan-sourdough-bakery-nutrition-label.html](https://labelcfr.com/templates/artisan-sourdough-bakery-nutrition-label.html)
- [https://labelcfr.com/templates/ashwagandha-ksm66-capsule-supplement-label.html](https://labelcfr.com/templates/ashwagandha-ksm66-capsule-supplement-label.html)
- [https://labelcfr.com/templates/avocado-guacamole-single-cup-tabular-label.html](https://labelcfr.com/templates/avocado-guacamole-single-cup-tabular-label.html)
- [https://labelcfr.com/templates/bakery-cottage-food-label-generator.html](https://labelcfr.com/templates/bakery-cottage-food-label-generator.html)
- [https://labelcfr.com/templates/bakuchiol-squalane-face-oil-inci-label.html](https://labelcfr.com/templates/bakuchiol-squalane-face-oil-inci-label.html)
- [https://labelcfr.com/templates/barista-oat-milk-carton-nutrition-label.html](https://labelcfr.com/templates/barista-oat-milk-carton-nutrition-label.html)
- [https://labelcfr.com/templates/bbq-dry-rub-spice-jar-nutrition-label.html](https://labelcfr.com/templates/bbq-dry-rub-spice-jar-nutrition-label.html)
- [https://labelcfr.com/templates/bcaa-eaa-recovery-amino-powder-label.html](https://labelcfr.com/templates/bcaa-eaa-recovery-amino-powder-label.html)
- [https://labelcfr.com/templates/beef-jerky-usda-fda-nutrition-label.html](https://labelcfr.com/templates/beef-jerky-usda-fda-nutrition-label.html)
- [https://labelcfr.com/templates/beeswax-leather-conditioner-balm-fba-sds.html](https://labelcfr.com/templates/beeswax-leather-conditioner-balm-fba-sds.html)
- [https://labelcfr.com/templates/benzoyl-peroxide-5-acne-spot-gel-drug-facts.html](https://labelcfr.com/templates/benzoyl-peroxide-5-acne-spot-gel-drug-facts.html)
- [https://labelcfr.com/templates/berberine-hcl-1200mg-supplement-label.html](https://labelcfr.com/templates/berberine-hcl-1200mg-supplement-label.html)
- [https://labelcfr.com/templates/berry-lip-sleeping-mask-pot-mocra-label.html](https://labelcfr.com/templates/berry-lip-sleeping-mask-pot-mocra-label.html)
- [https://labelcfr.com/templates/beverage-energy-drink-fda-label.html](https://labelcfr.com/templates/beverage-energy-drink-fda-label.html)
- [https://labelcfr.com/templates/biotin-hair-skin-nails-gummies-label.html](https://labelcfr.com/templates/biotin-hair-skin-nails-gummies-label.html)
- [https://labelcfr.com/templates/boba-bubble-milk-tea-kit-nutrition-label.html](https://labelcfr.com/templates/boba-bubble-milk-tea-kit-nutrition-label.html)
- [https://labelcfr.com/templates/bone-broth-carton-nutrition-label.html](https://labelcfr.com/templates/bone-broth-carton-nutrition-label.html)
- [https://labelcfr.com/templates/botanical-powder-ftir-identity-batch-coa.html](https://labelcfr.com/templates/botanical-powder-ftir-identity-batch-coa.html)
- [https://labelcfr.com/templates/bovine-colostrum-powder-canister-label.html](https://labelcfr.com/templates/bovine-colostrum-powder-canister-label.html)
- [https://labelcfr.com/templates/cedarwood-jojoba-beard-oil-mocra-label.html](https://labelcfr.com/templates/cedarwood-jojoba-beard-oil-mocra-label.html)
- [https://labelcfr.com/templates/ceramic-car-coating-detail-spray-fba-sds.html](https://labelcfr.com/templates/ceramic-car-coating-detail-spray-fba-sds.html)
- [https://labelcfr.com/templates/ceramide-skin-barrier-cream-mocra-label.html](https://labelcfr.com/templates/ceramide-skin-barrier-cream-mocra-label.html)
- [https://labelcfr.com/templates/certificate-of-analysis-coa-generator.html](https://labelcfr.com/templates/certificate-of-analysis-coa-generator.html)
- [https://labelcfr.com/templates/chemical-sunscreen-avobenzone-spf30-drug-facts.html](https://labelcfr.com/templates/chemical-sunscreen-avobenzone-spf30-drug-facts.html)
- [https://labelcfr.com/templates/chia-pudding-overnight-oats-cup-label.html](https://labelcfr.com/templates/chia-pudding-overnight-oats-cup-label.html)
- [https://labelcfr.com/templates/chocolate-candy-bar-nutrition-label.html](https://labelcfr.com/templates/chocolate-candy-bar-nutrition-label.html)
- [https://labelcfr.com/templates/citronella-outdoor-patio-candle-fba-sds.html](https://labelcfr.com/templates/citronella-outdoor-patio-candle-fba-sds.html)
- [https://labelcfr.com/templates/coconut-water-tetra-pak-nutrition-label.html](https://labelcfr.com/templates/coconut-water-tetra-pak-nutrition-label.html)
- [https://labelcfr.com/templates/coffee-tea-fda-exemption-nutrition-label.html](https://labelcfr.com/templates/coffee-tea-fda-exemption-nutrition-label.html)
- [https://labelcfr.com/templates/cold-brew-oat-latte-can-nutrition-label.html](https://labelcfr.com/templates/cold-brew-oat-latte-can-nutrition-label.html)
- [https://labelcfr.com/templates/collagen-peptides-amino-acid-profile-coa.html](https://labelcfr.com/templates/collagen-peptides-amino-acid-profile-coa.html)
- [https://labelcfr.com/templates/collagen-peptides-sachet-supplement-label.html](https://labelcfr.com/templates/collagen-peptides-sachet-supplement-label.html)
- [https://labelcfr.com/templates/colloidal-oatmeal-1-eczema-cream-drug-facts.html](https://labelcfr.com/templates/colloidal-oatmeal-1-eczema-cream-drug-facts.html)
- [https://labelcfr.com/templates/concentrated-laundry-detergent-pods-sds.html](https://labelcfr.com/templates/concentrated-laundry-detergent-pods-sds.html)
- [https://labelcfr.com/templates/coq10-ubiquinol-200mg-softgel-fda-label.html](https://labelcfr.com/templates/coq10-ubiquinol-200mg-softgel-fda-label.html)
- [https://labelcfr.com/templates/cordyceps-cs4-athletic-mushroom-fda-label.html](https://labelcfr.com/templates/cordyceps-cs4-athletic-mushroom-fda-label.html)
- [https://labelcfr.com/templates/cosmetic-iso-22716-microbial-coa.html](https://labelcfr.com/templates/cosmetic-iso-22716-microbial-coa.html)
- [https://labelcfr.com/templates/cosmetic-usp-61-62-microbial-batch-coa.html](https://labelcfr.com/templates/cosmetic-usp-61-62-microbial-batch-coa.html)
- [https://labelcfr.com/templates/craft-hot-sauce-bottle-tabular-label.html](https://labelcfr.com/templates/craft-hot-sauce-bottle-tabular-label.html)
- [https://labelcfr.com/templates/cranberry-d-mannose-womens-urinary-label.html](https://labelcfr.com/templates/cranberry-d-mannose-womens-urinary-label.html)
- [https://labelcfr.com/templates/creatine-gummies-supplement-facts-label.html](https://labelcfr.com/templates/creatine-gummies-supplement-facts-label.html)
- [https://labelcfr.com/templates/creatine-monohydrate-hplc-purity-coa.html](https://labelcfr.com/templates/creatine-monohydrate-hplc-purity-coa.html)
- [https://labelcfr.com/templates/creatine-monohydrate-powder-supplement-label.html](https://labelcfr.com/templates/creatine-monohydrate-powder-supplement-label.html)
- [https://labelcfr.com/templates/dark-chocolate-sea-salt-bar-dual-label.html](https://labelcfr.com/templates/dark-chocolate-sea-salt-bar-dual-label.html)
- [https://labelcfr.com/templates/dha-bronzing-self-tanning-mousse-label.html](https://labelcfr.com/templates/dha-bronzing-self-tanning-mousse-label.html)
- [https://labelcfr.com/templates/dietary-supplement-21-cfr-111-coa.html](https://labelcfr.com/templates/dietary-supplement-21-cfr-111-coa.html)
- [https://labelcfr.com/templates/digestive-enzymes-bromelain-papain-label.html](https://labelcfr.com/templates/digestive-enzymes-bromelain-papain-label.html)
- [https://labelcfr.com/templates/dual-column-nutrition-facts-maker.html](https://labelcfr.com/templates/dual-column-nutrition-facts-maker.html)
- [https://labelcfr.com/templates/eau-de-parfum-alcohol-fragrance-fba-sds.html](https://labelcfr.com/templates/eau-de-parfum-alcohol-fragrance-fba-sds.html)
- [https://labelcfr.com/templates/effervescent-electrolyte-vitamin-tablet-label.html](https://labelcfr.com/templates/effervescent-electrolyte-vitamin-tablet-label.html)
- [https://labelcfr.com/templates/elderberry-zinc-vitamin-c-syrup-fda-label.html](https://labelcfr.com/templates/elderberry-zinc-vitamin-c-syrup-fda-label.html)
- [https://labelcfr.com/templates/electrolyte-caffeine-running-salt-caps-label.html](https://labelcfr.com/templates/electrolyte-caffeine-running-salt-caps-label.html)
- [https://labelcfr.com/templates/electrolyte-hydration-stick-nutrition-label.html](https://labelcfr.com/templates/electrolyte-hydration-stick-nutrition-label.html)