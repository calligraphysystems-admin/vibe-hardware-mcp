# Vibe-Coding Hardware MCP Server (`vibe-hardware-mcp`)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-calligraphysystems-admin-vibe-hardware-mcp-e6c4ed3b/badge.svg)](https://www.tensorblock.co/mcp/servers/github-calligraphysystems-admin-vibe-hardware-mcp-e6c4ed3b)

[![mcptry](https://mcptry.com/badge/io.github.calligraphysystems/vibe-hardware-mcp)](https://mcptry.com/servers/io.github.calligraphysystems/vibe-hardware-mcp)
[![calligraphysystems-admin/vibe-hardware-mcp MCP server](https://glama.ai/mcp/servers/calligraphysystems-admin/vibe-hardware-mcp/badges/score.svg)](https://glama.ai/mcp/servers/calligraphysystems-admin/vibe-hardware-mcp)

> **0-DRC KiCad 8/9/10 Routing & Local DFM MCP Server for `Claude Code`, `Cursor`, `OpenAI Codex`, and `Antigravity`.** Keep coding agents on schematic capture, BOM selection, and placement - offload KiCad 8/9/10 copper routing to Calligraphy MCP (`https://calligraphyeda.com/api/v1/mcp`) with **`$0 OPENHW`** (`2L <= 250` pads), **Stripe Credit Card / Apple Pay**, or **`x402` Base USDC** (`$0` charged unless `0` opens and `0` native KiCad copper DRC).

---

## Run Your First `$0 OPENHW` Board Directly From Your Coding Agent

1. **Add the remote MCP endpoint (zero install):**
   ```bash
   claude mcp add --transport http calligraphy-eda https://calligraphyeda.com/api/v1/mcp
   ```
   *(Cursor, Codex, Antigravity, and Grok setup snippets are in Quick Start below.)*
2. **Paste this prompt while your placed KiCad project is open:**
   ```text
   Run calligraphy_preflight_audit on my placed .kicad_pcb (with its companion .kicad_pro).
   If eligible for OPENHW (open-source 2L <= 250 pads), run calligraphy_route_pcb with
   promo_code="OPENHW" and confirm 0 unconnected items and 0 native KiCad copper DRC
   errors after pressing B (fresh zone refill).
   ```

### Plain-English Trust & Guarantee
- **Preserves your exact rules:** Companion `.kicad_pro` and `.kicad_dru` files bind verbatim (or select `jlcpcb_4l_fine` / `jlcpcb_2l_std` / `kicad_default`) and return inside the delivery bundle (`routed.kicad_pro` beside `routed.kicad_pcb`).
- **Verified `0/0` after pressing `B`:** Clean `45-degree` octilinear copper checked with native `kicad-cli pcb drc --severity-all` after a fresh zone refill.
- **`$0` charged if it does not close:** If a board fails to reach `0` opens and `0` copper DRC errors, you pay `$0`.
- **Safe rollback & IP privacy:** Private designs are purged after delivery (your IP stays untouched). Prefer a KiCad GUI workflow with `File -> Revert` backups? Install **[calligraphy-kicad-plugin](https://github.com/calligraphysystems/calligraphy-kicad-plugin)**.

### Current Honest Scope & Limits
- **Supported today:** KiCad `8/9/10`, `2L` and `4L` through-via boards (`<= 600` pads), clean `45-degree` octilinear copper.
- **Verified real-world benchmark rates:** `5/6` on real-world 4L `Easyduino` boards, `19/20` (`20/20` baseline) on `PCBench Tier T`, and `3/15` on extreme `Tier D` torture fixtures.
- **Pre-route & lock sensitive copper:** Pre-route and lock discrete chip-down RF front-ends and high-voltage creepage nets in KiCad before running.
- **Browser preview (no agent needed):** Drop a `.kicad_pcb` or project `.zip` at **[https://calligraphyeda.com](https://calligraphyeda.com)** to inspect routed copper before paying via Stripe Card / Apple Pay / Corporate P-Card or Base USDC (`x402`).

---

## Architecture & Included MCP Tools (`calligraphy_mcp_stdio.py`)

This repository contains the complete, zero-dependency Python 3 MCP server implementation in [`calligraphy_mcp_stdio.py`](./calligraphy_mcp_stdio.py) (containerized via [`Dockerfile`](./Dockerfile)):

### 1. Local Offline PCB Analysis, Impedance & DFM Tools (100% Local Execution)
| Tool Name | Execution | Description |
| :--- | :---: | :--- |
| **`analyze_kicad_pcb`** | **Local Python** | Parses `.kicad_pcb` S-expression files locally to extract copper layer stackup (`F.Cu`, `B.Cu`, `In1.Cu`..), board outline dimensions (`Edge.Cuts` in `mm`), footprint count, SMD/THT pad counts, fine-pitch (`<= 0.50 mm`) pad density, netlist count, and routed track/arc/via statistics. |
| **`analyze_specctra_dsn`** | **Local Python** | Parses Specctra `.dsn` autorouter files locally to extract units, resolution, signal/power layers, board boundary dimensions, component pin count, net connectivity, and design rule clearances/widths. |
| **`calculate_pcb_trace_impedance`** | **Local Python** | Closed-form IPC-2141A / Hammerstad-Jensen microstrip & stripline characteristic impedance ($Z_0$), edge-coupled differential pair impedance ($Z_{\text{diff}}$), propagation delay (`ps/mm`), and IPC-2152 DC current capacity / temperature-rise solver. |
| **`audit_pcb_dfm_rules`** | **Local Python** | Audits `.kicad_pcb` and `.dsn` trace widths, clearances, via drill diameters, and annular rings locally against `standard_2l`, `standard_4l`, and `fine_hdi` fabrication limits (JLCPCB / PCBWay). |
| **`calligraphy_list_gallery_boards`** | **Local Python** | Returns the built-in catalog of 13 verified open-source reference PCBs (`100.0%` routed completion, `0` native KiCad copper DRC violations). |

### 2. KiCad 8/9/10 `0`-DRC Routing & Turnkey Bundle Tools (`KiCad 8/9/10`)
Let your coding agent handle schematics and placement, then invoke Calligraphy (`https://calligraphyeda.com/api/v1/mcp` or `calligraphy_mcp_stdio.py`) for clean `45-degree` octilinear routing, verbatim `.kicad_pro` / `.kicad_dru` rule binding (or `fab_rule_profile`: `jlcpcb_4l_fine` / `jlcpcb_2l_std`), post-zone-fill KiCad DRC closure (`0` opens / `0` copper errors / `0` SMD via-in-pad), and turnkey JLCPCB/PCBWay Gerber `.ZIP` output (`calligraphy_preflight_audit`, `calligraphy_compile_board`, `calligraphy_get_job_status`, `calligraphy_download_fab_bundle`, `calligraphy_route_pcb`).

| Tier | Scope | Price | Payment Rail |
| :--- | :--- | :---: | :--- |
| **`OPENHW`** | Open-source `2L <= 250` pads | **`$0`** | Zero wallet / No card |
| **Impedance Screen** | 2D coated-copper cross-section (`/api/v1/x402/impedance`) | **`$0.50`** | Base USDC / `x402` |
| **`route_2l_micro`** | `2L <= 250` pads -> `0` opens / `0` KiCad DRC | **`$3.00`** | Stripe Card / Apple Pay / Base USDC |
| **`route_4l_micro`** | Validated `4L <= 300` pads or Dense `2L <= 600` pads | **`$9.00`** | Stripe Card / Apple Pay / Base USDC |
| **`route_4l_dense`** | Validated `4L 301-600` pads + 3D Nodal IR-Drop | **`$29.00`** | Stripe Card / Apple Pay / Base USDC |
| **`turnkey_2l` / `turnkey_4l`** | Routed CAD + Gerbers/BOM/CPL + 30-Day ECO | **`$49 / $149`** | Stripe Card / Apple Pay / Base USDC |

---

## Quick Start (Local `stdio` & Docker)

### Option 1: Run Locally via Python 3 (`stdio` Transport)
No external pip packages are required (uses Python 3.10+ standard library):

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

### Option 2: Run via Docker (`Dockerfile`)
```bash
docker build -t vibe-hardware-mcp .
docker run -i --rm vibe-hardware-mcp
```

### Option 3: Remote Streamable-HTTP Endpoint (Claude Code, Cursor, Codex & Google Antigravity)

**Claude Code:**
```bash
claude mcp add --transport http calligraphy-eda https://calligraphyeda.com/api/v1/mcp
```

**OpenAI Codex:**
```bash
codex mcp add calligraphy-eda --url https://calligraphyeda.com/api/v1/mcp
```

**Cursor (`~/.cursor/mcp.json` or 1-Click Install):**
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

**Google Antigravity (`mcp_config.json`):**
```json
{
  "mcpServers": {
    "calligraphy-eda": {
      "serverUrl": "https://calligraphyeda.com/api/v1/mcp"
    }
  }
}
```

**xAI Grok Bot / Grok CLI (`grok.com/connectors` or `grok mcp`):**
```bash
grok mcp add --transport http calligraphy-eda https://calligraphyeda.com/api/v1/mcp
```
*(Or in **Grok Bot / `grok.com/connectors`**: click **New Connector** -> **Custom** -> paste `https://calligraphyeda.com/api/v1/mcp`.)*

---

## Don't Trust Screenshots: Download & Verify 12 Real Routed KiCad Boards

Download any of our **12 verified 4-Gate proof bundles** (`6` 4-layer + `6` 2-layer, `.kicad_pcb` + exact `.kicad_pro`, clean `45-degree` octilinear copper), press **`B`** to refill all copper zones in KiCad 8/9/10, and run `kicad-cli pcb drc --severity-all` yourself (`0` opens, `0` copper DRC errors):

| Proof Bundle | Spec | Download |
| :--- | :--- | :--- |
| **`pocketbone_4l_sbc`** | `4L`, `611` pads (`0` opens / `0` Cu DRC) | [Download `.zip`](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark/raw/main/verified_proofs/pocketbone_4l_sbc.zip) |
| **`4l_split_plane_471pad`** | `4L`, `471` pads, `5` zones (`0` opens / `0` Cu DRC) | [Download `.zip`](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark/raw/main/verified_proofs/4l_split_plane_471pad.zip) |
| **`easyduino_atmega_4l`** | `4L`, `186` pads, `9` zones (`0` opens / `0` Cu DRC) | [Download `.zip`](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark/raw/main/verified_proofs/easyduino_atmega_4l.zip) |
| **`trouting_2l_poured`** | `2L`, `135` pads, `1` zone (`0` opens / `0` Cu DRC) | [Download `.zip`](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark/raw/main/verified_proofs/trouting_2l_poured.zip) |

Browse all 12 boards with Copper/3D toggles at **[calligraphyeda.com/benchmarks](https://calligraphyeda.com/benchmarks)** or clone and run `python3 verify_drc_zero.py --all` in **[open-pcb-routing-benchmark](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark)**.

---

## Verified KiCad 9 Post-Zone-Fill Proof (`0` Unconnected | `0` Copper DRC | `0` SMD Via-in-Pad)

Every example below is routed in crisp `45-degree` octilinear copper and verified **after** pressing `B` (fresh zone refill) with native KiCad 9 DRC (`0` unconnected items, `0` copper DRC violations, `0` SMD via-in-pad, `0` copper blobs):

| 4-Layer Split Analog/Digital Ground & Power Planes (`471` Pads, `83×57 mm`) | 4-Layer 24-Pin QFN Escape & Unbroken `In1.Cu` GND / `In2.Cu` `+3V3` Planes |
| :---: | :---: |
| ![4-Layer 471-Pad Split-Plane DSP Copper Grid](assets/dec10_dsp_4l_471pad_split_planes_0drc.png) | ![4-Layer QFN Unbroken Solid Planes Copper Grid](assets/dec10_qfn_4l_unbroken_planes_0drc.png) |

| 2-Layer Open-Hardware Rover Controller (`110` Pads, `0` DRC, `0` Via-in-Pad) | 2-Layer Poured-GND IoT Desk Clock (`151` Pads, `0` DRC, `0` Via-in-Pad) |
| :---: | :---: |
| ![2-Layer Mars Rover Controller 3D Hero](assets/dec10_mars_rover_2l_3d_hero.png) | ![2-Layer Desk Clock Controller 3D Hero](assets/dec10_desk_clock_2l_3d_hero.png) |

---

## Reference Benchmark Archive (`open-pcb-routing-benchmark`)

![20/20 PCBench Tier T Reference Suite](assets/tier_t_20_of_20_0drc_sweep_card.png)

> **12-Board Interactive Proof Wall:** [calligraphyeda.com/benchmarks](https://calligraphyeda.com/benchmarks) | **GitHub Repo:** [github.com/calligraphysystems-admin/open-pcb-routing-benchmark](https://github.com/calligraphysystems-admin/open-pcb-routing-benchmark)
> **Current Verified Closure Scope:** `5/6` on real-world 4L `Easyduino`, `19/20` (`20/20` baseline) on `PCBench Tier T`, `3/15` on extreme `Tier D` torture fixtures.

| Benchmark Board | 350-DPI Routed Copper Proof (`0` DRC) | 3D Raytraced Assembly Render |
| :--- | :---: | :---: |
| **`Karabas-Nano` (2-Layer, `738` Pads, `928` Connections)**<br>`100.0%` Completion • `0` Unconnected • `0` KiCad DRC | ![Karabas-Nano 2L Copper Proof](assets/karabas_nano_2layer_738pads_0drc_copper.png) | ![Karabas-Nano 2L 3D Render](assets/karabas_nano_2layer_738pads_0drc_3d.png) |
| **`Decelerator4030` (`908` Pads, `487` Connections, Off-Axis `45°` `LQFP-100`)**<br>`100.0%` Completion • `0` Unconnected • `0` KiCad DRC | ![Decelerator4030 Copper Proof](assets/decelerator4030_908pads_0drc_copper.png) | ![Decelerator4030 3D Render](assets/decelerator4030_908pads_0drc_3d.png) |
| **`Teensy MCU Breakout` (High-Density Through-Hole + SMD)**<br>`100.0%` Completion • `0` Unconnected • `0` KiCad DRC | ![Teensy MCU Breakout Copper Proof](assets/teensy_mcu_breakout_0drc_copper.png) | ![Teensy MCU Breakout 3D Render](assets/teensy_mcu_breakout_0drc_3d.png) |

---

## Payment & Autonomous Agent Support (`Stripe` + `OPENHW` + Base `USDC` `x402`)

- **Humans (`Stripe Card / Apple Pay` or `$0 OPENHW`):** Route qualifying `2L <= 250p` open-hardware boards for **`$0`** using code **`OPENHW`** at **[https://calligraphyeda.com](https://calligraphyeda.com)**, or pay only upon verified `0/0` post-zone-fill DRC (`$0` charged if a board does not close cleanly).
- **Machine Agents (`x402` v2 gasless EIP-3009 on Base Mainnet `eip155:8453`):**
  - **`$0.50 USDC`** - `POST https://calligraphyeda.com/api/v1/x402/impedance` (2D coated-copper cross-section impedance & fab-corner screen)
  - **`$3.00 USDC`** - `POST https://calligraphyeda.com/api/v1/x402/route?tier=route_2l_micro` (`2L` through-via routing `<= 250` pads, `0` opens / `0` native KiCad DRC)
  - **`$9.00 USDC`** - `POST https://calligraphyeda.com/api/v1/x402/route?tier=route_4l_micro` (Validated `4L <= 300` pads or dense `2L <= 600` pads, unbroken planes, `0` opens / `0` DRC)
  - **`$29.00 USDC`** - `POST https://calligraphyeda.com/api/v1/x402/route?tier=route_4l_dense` (Validated `4L 301-600` pads + 3D Nodal IR-Drop sign-off)

See [`examples/coinbase-agentkit-demo/`](./examples/coinbase-agentkit-demo/README.md) for turnkey **Coinbase AgentKit (`x402ActionProvider`)** and standalone Python `EIP-3009` examples.

---

## License

MIT License - Copyright (c) 2026 **Calligraphy Systems LLC** ([https://calligraphyeda.com](https://calligraphyeda.com)).
