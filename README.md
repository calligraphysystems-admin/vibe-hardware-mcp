# Vibe-Coding Hardware MCP Server (`vibe-hardware-mcp`)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-calligraphysystems-admin-vibe-hardware-mcp-e6c4ed3b/badge.svg)](https://www.tensorblock.co/mcp/servers/github-calligraphysystems-admin-vibe-hardware-mcp-e6c4ed3b)
[![mcptry](https://mcptry.com/badge/io.github.calligraphysystems/vibe-hardware-mcp)](https://mcptry.com/servers/io.github.calligraphysystems/vibe-hardware-mcp)
[![calligraphysystems-admin/vibe-hardware-mcp MCP server](https://glama.ai/mcp/servers/calligraphysystems-admin/vibe-hardware-mcp/badges/score.svg)](https://glama.ai/mcp/servers/calligraphysystems-admin/vibe-hardware-mcp)
[![Proof Wall](https://img.shields.io/badge/Proof_Wall-25_Verified_(14x_4L_%2B_11x_2L)-10b981)](https://calligraphyeda.com/benchmarks)

## Drop Your Placed KiCad Board. Get Back Routed Copper That Passes Native KiCad DRC - Or Pay $0.

Your coding agent handled the schematic, BOM, and placement. Now you are staring at a ratsnest in KiCad that no LLM should draw by hand.

Keep `Claude Code`, `Cursor`, `OpenAI Codex`, or `Antigravity` on design work. Hand copper routing to this MCP server (`https://calligraphyeda.com/api/v1/mcp`, **`18` public / `19` auth-gated tools**) or the browser uploader at **[calligraphyeda.com/route](https://calligraphyeda.com/route)**. Every board returns clean 45-degree copper checked with a fresh KiCad zone refill (`B`) and native `kicad-cli pcb drc --severity-all`.

### How It Works in 3 Steps

1. **Send your KiCad project.** Upload a `.kicad_pcb` or project `.zip` (with `.kicad_pro` / `.kicad_dru` kept verbatim) from your agent via MCP, the [KiCad Plugin](https://calligraphyeda.com/kicad-plugin), or **[calligraphyeda.com/route](https://calligraphyeda.com/route)**. No account or password required.
2. **Wait 15 to 60 minutes while it routes and checks DRC.** Footprints stay pinned to `0.00000 mm` drift on placed boards, zones refill cleanly, and native KiCad DRC checks every net.
3. **Inspect the proof, then pay only if it is clean.** Use `OPENHW` (`$0`, `2L <= 250p`, public OSI repo link required) or pay by Stripe card, Apple Pay, Corporate P-Card, or USDC (`$19-$49` self-serve copper `2L-4L <= 600p`, `$149-$295` 4L turnkey, `$495-$1,495` pre-flight-qualified 6L-8L auto `<= 1,300p`, `$1,495+` Concierge). If a board does not close to `0` opens and `0` copper DRC, you pay **`$0`**.

### Download & Check Real Routed Boards in KiCad First

Do not trust screenshots. Open any of these routed open-hardware boards in KiCad 8, 9, or 10, press `Ctrl+B` then `B` to refill zones, and run DRC yourself (`0` opens, `0` copper errors):

- [`trouting_2l_poured.zip`](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark/raw/main/verified_proofs/trouting_2l_poured.zip) - 2-layer poured GND, 135 pads
- [`4l_split_plane_471pad.zip`](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark/raw/main/verified_proofs/4l_split_plane_471pad.zip) - 4-layer split planes, 471 pads
- [`openhardware_exg_shield_4l.zip`](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark/raw/main/verified_proofs/openhardware_exg_shield_4l.zip) - 4-layer mixed-signal shield (`CERN OHL v1.2`)

Browse all **25 verified Proof Wall boards (`14x 4L + 11x 2L`, `9` poured planes, `5/6` public Easyduino)** at [calligraphyeda.com/benchmarks](https://calligraphyeda.com/benchmarks).

### Honest Scope & Three Common Questions

- **Supported today:** 2-layer through-via boards (`<= 600` pads) and 4-layer split-plane / QFN boards (`<= 600` pads). Boards over 4 layers or 600 pads are in the Phase 2 early-access queue at `calligraphysystems.com`. Curved-arc traces are not included. Pre-route and lock discrete chip-down RF front-ends before running.
- **Does it still pass after pressing `B` in KiCad?** Yes - we run KiCad's own zone filler and `kicad-cli pcb drc --severity-all` before releasing any result.
- **Will it move my parts or drop my rules?** No - placed footprints stay at `0.00000 mm` drift, `.kicad_pro` / `.kicad_dru` bind verbatim inside `.zip` uploads, and a revert backup is included.
- **What happens to private board files?** No account, no training on customer boards, and automatic deletion after download (or within 24 hours) with a cryptographic deletion receipt.

---

## Quick Start (`https://calligraphyeda.com/api/v1/mcp`)

| Property | Value |
| :--- | :--- |
| Primary MCP Endpoint | `https://calligraphyeda.com/api/v1/mcp` (alias `/mcp`) |
| Discovery Manifest | `https://calligraphyeda.com/.well-known/mcp.json` |
| Transport | Streamable HTTP JSON-RPC 2.0 (`POST` / `GET` / `DELETE`) |
| Supported Protocol Versions | `2025-06-18`, `2025-11-25`, `2026-07-28`, `2025-11-05`, `2025-03-26`, `2024-11-05` |
| Verified Live Tool Count | **`18` public tools** (`19` when `Authorization` / `X-API-Key` header is sent) |
| Rate / Fair-Use Quotas | `60` POST/min; `10` quotes/day & `3` compiles/day per IP (`10-100`/day via `calligraphy_request_ip_whitelist`) |

### Claude Code
```bash
claude mcp add --transport http calligraphy-eda https://calligraphyeda.com/api/v1/mcp
```

### Claude Desktop (`claude_desktop_config.json`)
Add directly in **Settings -> Connectors -> Add custom connector** (`https://calligraphyeda.com/api/v1/mcp`), or use `mcp-remote`:
```json
{
  "mcpServers": {
    "calligraphy-eda": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://calligraphyeda.com/api/v1/mcp"]
    }
  }
}
```

### Cursor (`~/.cursor/mcp.json`)
[![Install MCP Server in Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/en/install-mcp?name=calligraphy-eda&config=eyJ1cmwiOiJodHRwczovL2NhbGxpZ3JhcGh5ZWRhLmNvbS9hcGkvdjEvbWNwIn0%3D)

```json
{
  "mcpServers": {
    "calligraphy-eda": {
      "url": "https://calligraphyeda.com/api/v1/mcp"
    }
  }
}
```

### Google Antigravity (`mcp_config.json`)
```json
{
  "mcpServers": {
    "calligraphy-eda": {
      "serverUrl": "https://calligraphyeda.com/api/v1/mcp"
    }
  }
}
```

### OpenAI Codex & xAI Grok CLI
```bash
codex mcp add calligraphy-eda --url https://calligraphyeda.com/api/v1/mcp
grok mcp add --transport http calligraphy-eda https://calligraphyeda.com/api/v1/mcp
```

### Zero-Dependency `curl` Smoke Test
```bash
curl -sS -X POST https://calligraphyeda.com/api/v1/mcp   -H "Content-Type: application/json"   -H "Accept: application/json, text/event-stream"   -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

### Local `stdio` Python 3 or Docker
```json
{
  "mcpServers": {
    "vibe-hardware-mcp": {
      "command": "python3",
      "args": ["/path/to/vibe-hardware-mcp/calligraphy_mcp_stdio.py"]
    }
  }
}
```
```bash
docker build -t vibe-hardware-mcp .
docker run -i --rm vibe-hardware-mcp
```

Full setup guide & Python 3 `urllib` examples: **[calligraphyeda.com/guides/mcp-pcb-routing-agents](https://calligraphyeda.com/guides/mcp-pcb-routing-agents)**.

---

## Verified Live Tool Reference (`18` Public / `19` Authenticated)

All schemas enforce `"additionalProperties": false`. Pass raw UTF-8 text via `pcb_text` / `dsn_text`, base64 bytes (including multi-file `.zip` archives with `.kicad_pro`/`.kicad_dru`) via `upload_b64`, or built-in sample IDs (`2l_rp2040`, `2l_stickhub`, `4l_carrier`) over remote HTTP.

| # | Tool Name | Mode | Auth Header | Purpose |
| :-: | :--- | :---: | :---: | :--- |
| 1 | `analyze_kicad_pcb` | Read-Only | No | Parse `.kicad_pcb` layers, dimensions, pads, fine-pitch density, nets, tracks/vias |
| 2 | `analyze_specctra_dsn` | Read-Only | No | Parse Specctra `.dsn` units, layers, boundary, pin counts, and rules |
| 3 | `calculate_pcb_trace_impedance` | Read-Only | No | Microstrip/stripline `Z0`, differential `Zdiff`, delay, and IPC-2152 current/temp rise |
| 4 | `audit_pcb_dfm_rules` | Read-Only | No | Audit trace widths, clearances, drills, and annular rings against fab tiers |
| 5 | `audit_pre_route_rf_and_fab_stackup` | Read-Only | No | Stackup, 50-Ohm microstrip/CPWG, reference-plane continuity, and VIPPO gate |
| 6 | `calligraphy_list_gallery_boards` | Read-Only | No | List verified open-source Proof Wall reference boards |
| 7 | `calligraphy_preflight_audit` | Read-Only | No | Free (`$0`) pre-flight CAD audit & tier quote on `.kicad_pcb` or `.zip` |
| 8 | `calligraphy_compile_board` | Write | No | Route `2L/4L` KiCad 8/9/10 board (`<= 600p`, `45-deg`, verbatim rules, `$0` if failed) |
| 9 | `calligraphy_apply_promo` | Write | Bearer | Apply promo/grant code (e.g., `OPENHW` for OSS `2L <= 250p`) |
| 10 | `calligraphy_get_job_status` | Read-Only | No | Poll job progress, post-zone-fill DRC count, and proof readiness |
| 11 | `calligraphy_verify_stablecoin_payment` | Write | No | Verify on-chain USDC/USDT settlement |
| 12 | `calligraphy_download_fab_bundle` | Read-Only | Bearer | Fetch unlocked `.zip` (routed CAD, rules, Gerbers, drills, IPC-D-356A, BOM/CPL) |
| 13 | `calligraphy_lookup_b2b_invoice` | Read-Only | No | Retrieve printable B2B invoice & custody receipt (include `customer_email`) |
| 14 | `calligraphy_create_coinbase_checkout` | Write | No | Create Base L2 USDC checkout session |
| 15 | `calligraphy_route_pcb` | Write | No | Alias for `calligraphy_compile_board` |
| 16 | `calligraphy_request_ip_whitelist` | Write | No | Request expanded daily CI/CD quotas (`10-100`/day) |
| 17 | `calligraphy_get_crypto_payment_intent` | Read-Only | No | Read current Base USDC / `x402` payment intent |
| 18 | `calligraphy_verify_crypto_payment` | Write | No | Verify Base USDC / `x402` transaction hash |
| 19 | `calligraphy_purge_job_vault` | Destructive | Bearer | Auth-only discovery: immediately erase job files with SHA-256 deletion receipt |

*(Pass `Authorization: Bearer <download_token>` for `calligraphy_apply_promo`, remote `calligraphy_download_fab_bundle`, and `calligraphy_purge_job_vault`, or pass `promo_code` inline inside `calligraphy_compile_board`.)*

---

## `25 / 25` Verified Proof Wall (`14x 4L + 11x 2L`, `9` Poured, `5/6` Easyduino Public)

Don't trust screenshots - download any of the **`25` verified `.zip` bundles** (`.kicad_pcb` + companion `.kicad_pro`, `45-degree` octilinear copper, `0` copper arcs, unified `1920x1080` studio 3D renders), press **`B`** to refill copper zones in KiCad 8/9/10, and run `python3 verify_drc_zero.py --all`:

- **Interactive Proof Wall:** **[calligraphyeda.com/benchmarks](https://calligraphyeda.com/benchmarks)**
- **GitHub Benchmark Repo:** **[calligraphysystems-admin/open-pcb-routing-benchmark](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark)**
- **Highlights:** `dsp_adau1452_audio` (`973p`, TAPR OHL v1.0), `openhardware_exg_shield_4l` (`548p`, CERN OHL v1.2), `4l_split_plane_471pad` (`471p`, `5` zones), `boatcontrol_no30a_4l` (`200p`, Solderpad v2.1), `libresolar_data_manager_2l` (`227p`, CC-BY-SA-4.0), and `5/6` public `easyduino_*_4l` boards (CERN-OHL-P-2.0; 6th held honestly while copper QA closes).

| 4-Layer Split-Plane DSP (`471` Pads, `5` Zones) | 4-Layer Marine Solid Ground Plane (`200` Pads) |
| :---: | :---: |
| ![4L 471-Pad Split Plane 3D](https://raw.githubusercontent.com/calligraphysystems-admin/open-pcb-routing-benchmark/main/verified_proofs/4l_split_plane_471pad/4l_split_plane_471pad_3d.png) | ![4L BoatControl NO30A 3D](https://raw.githubusercontent.com/calligraphysystems-admin/open-pcb-routing-benchmark/main/verified_proofs/boatcontrol_no30a_4l/boatcontrol_no30a_4l_3d.png) |

---

## Free Zero-Login Browser Tools & Interactive Explainers (`10 / 10` Live)

**6 Free Browser EE Calculators:**
- [Impedance & Differential Pair](https://calligraphyeda.com/tools/impedance-diffpair) (`Z0` / `Zdiff` + `.kicad_pro`/`.kicad_dru` export)
- [IPC-2152 Trace & IPC-7093 Thermal Via](https://calligraphyeda.com/tools/ipc2152-trace-via)
- [BGA Escape & Dogbone Fanout](https://calligraphyeda.com/tools/bga-escape-fanout)
- [PDN Target Impedance & Decoupling](https://calligraphyeda.com/tools/decoupling-pdn)
- [Via-Stitching Fence & Return Path](https://calligraphyeda.com/tools/via-stitching-return)
- [IPC-2221B Creepage & Clearance](https://calligraphyeda.com/tools/creepage-clearance-ipc2221)

**4 Interactive Hardware Explainers:**
- [6-Stage Verification Pipeline](https://calligraphyeda.com/guides/pipeline-explainer)
- [4L Return-Path & Split-Plane Cutaway](https://calligraphyeda.com/guides/4l-return-path-explainer)
- [KiCad Press `B` Zone Refill Bench](https://calligraphyeda.com/guides/press-b-drc-explainer)
- [BGA Escape & Layer-Fanout Cutaway](https://calligraphyeda.com/guides/bga-fanout-explainer)

---

## Honest Scope, Pricing & Companion Repos

- **Supported today:** KiCad `8/9/10` (`2L/4L` through-via `<= 600` pads), verbatim `.kicad_pro`/`.kicad_dru`, `0.00000 mm` placement drift on placed boards, `45-degree` octilinear copper (`0` copper arcs). `6L+` HDI is in Phase 2 waitlist. Pre-route and lock discrete chip-down RF front-ends, high-speed DDR buses, and mains creepage nets in KiCad before running.
- **Pricing (`$0` charged if a board fails `0/0` post-zone-fill DRC):** **`$0` `OPENHW`** (`2L <= 250p`, public OSI repo link required) | **`$19-$49`** self-serve copper (`2L-4L <= 600p`; flat `+$29` 30d ECO) | **`$149-$295`** 4L turnkey (full fab bundle + 30d ECO; standalone flat `+$59`) | **`$495-$1,495`** pre-flight-qualified 6L-8L auto (`<= 1,300p`; flat `+$149` ECO) | **`$1,495+`** Concierge (out-of-envelope dense/fine-pitch) | **`10L-16L`** Scoped Directly. Stripe Card / Apple Pay / Corporate P-Card & Base USDC.
- **Headless MCP / `x402` Micro-Route (API-only):** Autonomous wallets hitting `POST /api/v1/x402/route?tier=agent_micro` settle `$3.00` Base USDC directly via HTTP 402.
- **Companion Repos:** [`calligraphy-kicad-plugin`](https://github.com/calligraphysystems/calligraphy-kicad-plugin) (MIT `v1.3.0`, `kipy` IPC + SWIG) | [`rigol-ds1202-mcp`](https://github.com/calligraphysystems/rigol-ds1202-mcp) (MIT).

See [`examples/coinbase-agentkit-demo/`](./examples/coinbase-agentkit-demo/README.md) for turnkey **Coinbase AgentKit (`x402ActionProvider`)** examples.

---

## License

MIT License - Copyright (c) 2026 **Calligraphy Systems LLC** ([https://calligraphyeda.com](https://calligraphyeda.com)).
