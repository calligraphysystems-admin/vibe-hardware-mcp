# Vibe-Coding Hardware MCP Server (`vibe-hardware-mcp`)

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-calligraphysystems-admin-vibe-hardware-mcp-e6c4ed3b/badge.svg)](https://www.tensorblock.co/mcp/servers/github-calligraphysystems-admin-vibe-hardware-mcp-e6c4ed3b)

[![mcptry](https://mcptry.com/badge/io.github.calligraphysystems/vibe-hardware-mcp)](https://mcptry.com/servers/io.github.calligraphysystems/vibe-hardware-mcp)
[![calligraphysystems-admin/vibe-hardware-mcp MCP server](https://glama.ai/mcp/servers/calligraphysystems-admin/vibe-hardware-mcp/badges/score.svg)](https://glama.ai/mcp/servers/calligraphysystems-admin/vibe-hardware-mcp)

> **Deterministic 0-DRC Copper Co-Processor & Model Context Protocol (`MCP`) Server for `GPT-6.3 Astra`, `Claude Code`, `Cursor`, `Backplane`, and `KiCad 8/9/10`.** Keep frontier LLMs on schematic capture, BOM selection, and placement — offload copper routing to Calligraphy MCP (`https://calligraphyeda.com/mcp`) / `x402` Base USDC (`$3` 2L / `$9` 4L / `$29` Dense 4L / `$0 OPENHW`) instead of burning `$10–$150+` and hours of LLM tokens pushing traces.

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

### 2. Deterministic Physical Co-Processor Tools (`KiCad 8/9/10`, Altium `.PcbDoc`, Specctra `.dsn`, IPC-2581)
Let your coding agent design schematics and placement, then invoke Calligraphy (`https://calligraphyeda.com/mcp` or `calligraphy_mcp_stdio.py`) for native `45°` octilinear routing, post-zone-fill KiCad DRC closure (`0` opens / `0` copper errors / `0` SMD via-in-pad), 3D nodal IR-drop (`G·V = I`), and turnkey JLCPCB/PCBWay Gerber `.ZIP` output (`calligraphy_preflight_audit`, `calligraphy_compile_board`, `calligraphy_get_job_status`, `calligraphy_download_fab_bundle`, `calligraphy_route_pcb`).

| Tier | Scope | Price | Rail |
| :--- | :--- | :---: | :--- |
| **`OPENHW`** | Public OSS `2L <= 250` pads | **`$0`** | Zero wallet |
| **Impedance Screen** | 2D coated-copper cross-section (`/api/v1/x402/impedance`) | **`$0.50`** | Base USDC / `x402` |
| **`route_2l_micro`** | `2L <= 250` pads → `0` opens / `0` KiCad DRC | **`$3.00`** | Base USDC / `x402` |
| **`route_4l_micro`** | `4L <= 300` pads or Dense `2L <= 600` pads | **`$9.00`** | Base USDC / `x402` |
| **`route_4l_dense`** | `4L 301–600` pads + 3D Nodal IR-Drop | **`$29.00`** | Base USDC / `x402` |
| **`turnkey_2l` / `turnkey_4l`** | Routed CAD + Gerbers/BOM/CPL + 30-Day ECO | **`$49 / $149`** | Base USDC / Studio |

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
*(Or in **Grok Bot / `grok.com/connectors`**: click **New Connector** → **Custom** → paste `https://calligraphyeda.com/api/v1/mcp`.)*

---

## Verified KiCad 9 Post-Zone-Fill Proof (`0` Unconnected • `0` Copper DRC • `0` SMD Via-in-Pad)

Every example below is routed in crisp `45°` octilinear copper and verified **after** a fresh `ZONE_FILLER` pass with native KiCad 9 DRC (`0` unconnected items, `0` copper DRC violations, `0` SMD via-in-pad, `0` copper blobs):

| 4-Layer Split Analog/Digital Ground & Power Planes (`471` Pads, `83×57 mm`) | 4-Layer 24-Pin QFN Escape & Unbroken `In1.Cu` GND / `In2.Cu` `+3V3` Planes |
| :---: | :---: |
| ![4-Layer 471-Pad Split-Plane DSP Copper Grid](assets/dec10_dsp_4l_471pad_split_planes_0drc.png) | ![4-Layer QFN Unbroken Solid Planes Copper Grid](assets/dec10_qfn_4l_unbroken_planes_0drc.png) |

| 2-Layer Open-Hardware Rover Controller (`110` Pads, `0` DRC, `0` Via-in-Pad) | 2-Layer Poured-GND IoT Desk Clock (`151` Pads, `0` DRC, `0` Via-in-Pad) |
| :---: | :---: |
| ![2-Layer Mars Rover Controller 3D Hero](assets/dec10_mars_rover_2l_3d_hero.png) | ![2-Layer Desk Clock Controller 3D Hero](assets/dec10_desk_clock_2l_3d_hero.png) |

---

## Visual Proof: `55 / 55` Verified Open-Source Benchmark Sweep (`20 / 20` `PCBench Tier T` + `13 / 13` `Tier D` + `22 / 22` Multi-ECAD at `100.0%` Completion & `0` Native KiCad 9 DRC)

![20/20 PCBench Tier T & 55/55 Total 0-DRC Benchmark Sweep](assets/tier_t_20_of_20_0drc_sweep_card.png)

> **Full 20-Board `PCBench Tier T` & 13-Board `Tier D` Scoreboard:** [github.com/calligraphysystems/open-pcb-routing-benchmark](https://github.com/calligraphysystems/open-pcb-routing-benchmark)

| Benchmark Board | 350-DPI Routed Copper Proof (`0` DRC) | 3D Raytraced Assembly Render |
| :--- | :---: | :---: |
| **`Karabas-Nano` (2-Layer, `738` Pads, `928` Connections)**<br>`100.0%` Completion • `0` Unconnected • `0` KiCad DRC | ![Karabas-Nano 2L Copper Proof](assets/karabas_nano_2layer_738pads_0drc_copper.png) | ![Karabas-Nano 2L 3D Render](assets/karabas_nano_2layer_738pads_0drc_3d.png) |
| **`Decelerator4030` (`908` Pads, `487` Connections, Off-Axis `45°` `LQFP-100`)**<br>`100.0%` Completion • `0` Unconnected • `0` KiCad DRC | ![Decelerator4030 Copper Proof](assets/decelerator4030_908pads_0drc_copper.png) | ![Decelerator4030 3D Render](assets/decelerator4030_908pads_0drc_3d.png) |
| **`Teensy MCU Breakout` (High-Density Through-Hole + SMD)**<br>`100.0%` Completion • `0` Unconnected • `0` KiCad DRC | ![Teensy MCU Breakout Copper Proof](assets/teensy_mcu_breakout_0drc_copper.png) | ![Teensy MCU Breakout 3D Render](assets/teensy_mcu_breakout_0drc_3d.png) |

---

## Autonomous Base `USDC` Payments (`x402` v2 + Coinbase AgentKit)

Machine agents can verify stackup impedance and dispatch `2L` breakout routes autonomously with **zero API keys** over HTTP `402` (`x402` v2 gasless EIP-3009 on Base Mainnet `eip155:8453`):

- **`$0.50 USDC`** — `POST https://calligraphyeda.com/api/v1/x402/impedance` (2D coated-copper cross-section impedance & fab-corner screen)
- **`$3.00 USDC`** — `POST https://calligraphyeda.com/api/v1/x402/route?tier=route_2l_micro` (`2L` through-via routing `<= 250` pads, `0` opens / `0` native KiCad DRC)
- **`$9.00 USDC`** — `POST https://calligraphyeda.com/api/v1/x402/route?tier=route_4l_micro` (`4L <= 300` pads or dense `2L <= 600` pads, unbroken planes, `0` opens / `0` DRC)
- **`$29.00 USDC`** — `POST https://calligraphyeda.com/api/v1/x402/route?tier=route_4l_dense` (Dense `4L 301–600` pads + 3D Nodal IR-Drop sign-off)
- **`$0` `OPENHW` Open-Hardware Grant (`<= 250` pads, zero wallet)** — *"Stump the Router"*: open a GitHub issue with a placed `2L–4L` open-hardware KiCad board that stalled Freerouting or your coding agent, and we will return a `0`-open / `0` native KiCad DRC copper proof.

See [`examples/coinbase-agentkit-demo/`](./examples/coinbase-agentkit-demo/README.md) for turnkey **Coinbase AgentKit (`x402ActionProvider`)** and standalone Python `EIP-3009` examples.

---

## License

MIT License — Copyright (c) 2026 **Calligraphy Systems LLC** ([https://calligraphyeda.com](https://calligraphyeda.com)).
