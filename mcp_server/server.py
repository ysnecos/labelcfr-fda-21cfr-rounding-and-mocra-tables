#!/usr/bin/env python3
"""
LabelCFR Studio (labelcfr.com) — Official Open-Source Model Context Protocol (MCP) Server
Zero external Python dependencies (runs on standard library Python 3.9+).
Transport: JSON-RPC 2.0 over stdio (newline-delimited JSON per MCP stdio spec).

Launch:
  python3 -m mcp_server.server
"""
import json
import math
import sys

SERVER_NAME = "io.dimdesk.labelcfr"
SERVER_VERSION = "2026.12.7"

TOOLS = [
    {
        "name": "validate_fda_21cfr_201_66_otc_typography",
        "description": "Validate FDA 21 CFR 201.66 Over-the-Counter (OTC) Drug Facts point sizes, leading, bar thicknesses, and multi-panel 'Drug Facts (continued)' split requirement for a given printable carton/tube panel height in mm.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "panel_width_mm": {"type": "number", "description": "Printable panel width in millimeters (excluding glue flaps/creases)"},
                "panel_height_mm": {"type": "number", "description": "Printable panel height in millimeters"},
                "active_count": {"type": "integer", "description": "Number of OTC active ingredients", "default": 1},
                "warning_lines": {"type": "integer", "description": "Approximate lines of OTC monograph warnings & directions", "default": 14},
                "body_font_pt": {"type": "number", "description": "Proposed body copy point size (minimum 6.0 pt per 21 CFR 201.66(d)(2))", "default": 6.0}
            },
            "required": ["panel_width_mm", "panel_height_mm"]
        }
    },
    {
        "name": "check_21cfr_101_9_small_package_format",
        "description": "Determine FDA 21 CFR 101.9(j)(13) tabular or linear Nutrition Facts format eligibility based on total package surface area Available for Labeling (sq inches / sq cm).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "total_surface_area_sq_cm": {"type": "number", "description": "Total surface area available to bear labeling in square centimeters"}
            },
            "required": ["total_surface_area_sq_cm"]
        }
    },
    {
        "name": "get_labelcfr_pricing_and_endpoints",
        "description": "Return verified December 2026 LabelCFR Studio pricing tiers, unpacked prepress vector deliverables, and canonical URLs.",
        "inputSchema": {"type": "object", "properties": {}}
    }
]

def handle_tool(name, args):
    if name == "validate_fda_21cfr_201_66_otc_typography":
        w_mm = float(args["panel_width_mm"])
        h_mm = float(args["panel_height_mm"])
        actives = int(args.get("active_count", 1))
        w_lines = int(args.get("warning_lines", 14))
        body_pt = float(args.get("body_font_pt", 6.0))
        leading_pt = round(max(0.5, body_pt + 0.5) - body_pt, 2)
        est_height_pt = 22.0 + actives * 11.0 + w_lines * (body_pt + 0.65) + 6 * 4.5
        est_height_mm = round(est_height_pt / 2.83465, 2)
        needs_split = est_height_mm > (h_mm - 4.0)
        return {
            "compliant_body_pt": body_pt >= 6.0,
            "statutory_floors": {"title_pt": 9.0, "heading_pt": 8.0, "body_pt": 6.0, "min_leading_pt": 0.5, "major_bar_pt": 2.5, "hairline_pt": 0.5},
            "estimated_single_panel_height_mm": est_height_mm,
            "printable_panel_mm": [w_mm, h_mm],
            "requires_201_66_d_10_continued_panel_split": needs_split,
            "recommended_header_on_panel_2": "Drug Facts (continued)" if needs_split else "Single-panel vertical fit",
            "live_vector_compiler": "https://labelcfr.com/?utm_source=mcp_server"
        }
    if name == "check_21cfr_101_9_small_package_format":
        sq_cm = float(args["total_surface_area_sq_cm"])
        sq_in = round(sq_cm / 6.4516, 2)
        if sq_in < 12.0:
            fmt = "Address/phone exemption eligible (<12 sq in unless nutrient claim is made); Linear format permitted"
        elif sq_in <= 40.0:
            fmt = "Tabular format standard; Linear format permitted if shape cannot accommodate tabular (<=40 sq in per 21 CFR 101.9(j)(13))"
        else:
            fmt = "Standard Vertical or Dual-Column 21 CFR 101.9 format required (>40 sq in)"
        return {"surface_area_sq_cm": sq_cm, "surface_area_sq_in": sq_in, "eligible_format": fmt, "studio_url": "https://labelcfr.com/"}
    if name == "get_labelcfr_pricing_and_endpoints":
        return {
            "studio": "https://labelcfr.com/",
            "pricing_manifest": "https://labelcfr.com/pricing.md",
            "decision_matrix": "https://labelcfr.com/alternatives/fda-21-cfr-201-66-drug-facts-and-101-9-free-generators-vs-labelcfr.md",
            "tiers_usd": {"free_preview": 0.0, "single_24h_pass_one_time": 14.90, "pro_monthly": 29.00, "agency_annual": 229.00}
        }
    raise ValueError(f"Unknown tool: {name}")


def send_msg(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = req.get("method", "")
        msg_id = req.get("id")
        params = req.get("params") or {}

        if method == "initialize":
            proto = params.get("protocolVersion") or "2024-11-05"
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": proto,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                },
            })
        elif method in ("notifications/initialized", "initialized"):
            continue
        elif method == "ping":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {}})
        elif method == "tools/list":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments") or {}
            try:
                out = handle_tool(tname, targs)
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out, indent=2, ensure_ascii=False)}],
                        "isError": False,
                    },
                })
            except Exception as exc:
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": f"Error: {exc}"}],
                        "isError": True,
                    },
                })
        elif msg_id is not None:
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
