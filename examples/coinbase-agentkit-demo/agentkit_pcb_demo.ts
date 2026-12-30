/**
 * Calligraphy EDA x Coinbase AgentKit (`x402ActionProvider`) Demo
 * ================================================================
 * Connects an AgentKit wallet to Calligraphy EDA's HTTP 402 (x402 v2, Base Mainnet USDC)
 * endpoints:
 *   - $0.50 USDC: POST /api/v1/x402/impedance  (2D coated-copper impedance & fab-corner screen)
 *   - $3.00 USDC: POST /api/v1/x402/route?tier=agent_micro (headless x402 API, 2L through-via <=60 pads, 0 DRC)
 *
 * Safe dry-run (reads live /.well-known/x402.json + PAYMENT-REQUIRED header, spends $0):
 *   npx tsx agentkit_pcb_demo.ts --probe-only
 */

const IMPEDANCE_URL = "https://calligraphyeda.com/api/v1/x402/impedance";
const ROUTE_URL = "https://calligraphyeda.com/api/v1/x402/route?tier=agent_micro";
const MANIFEST_URL = "https://calligraphyeda.com/.well-known/x402.json";

async function probeOnly(): Promise<void> {
  const manifestRes = await fetch(MANIFEST_URL);
  const manifest = await manifestRes.json();
  console.log("x402 Manifest:", JSON.stringify({
    x402Version: manifest.x402Version,
    network: manifest.network,
    payTo: manifest.payTo,
    eip3009_gasless: manifest.eip3009_gasless,
    pricing: manifest.x402_micro_pricing_usdc,
  }, null, 2));

  for (const url of [IMPEDANCE_URL, ROUTE_URL]) {
    const res = await fetch(url);
    const hdr = res.headers.get("payment-required");
    console.log(`\n${url} -> HTTP ${res.status}`);
    if (hdr) {
      const decoded = JSON.parse(Buffer.from(hdr, "base64").toString("utf8"));
      console.log("PAYMENT-REQUIRED:", JSON.stringify({
        x402Version: decoded.x402Version,
        accepts: decoded.accepts?.[0],
        bazaar_present: Boolean(decoded.extensions?.bazaar),
      }, null, 2));
    }
  }
}

async function runLiveAgentKit(): Promise<void> {
  const pk = (process.env.EVM_PRIVATE_KEY || "").trim() as `0x${string}`;
  if (!pk.startsWith("0x")) {
    throw new Error("Set EVM_PRIVATE_KEY=0x... with Base Mainnet USDC (or pass --probe-only for dry-run).");
  }
  const { AgentKit, ViemWalletProvider, x402ActionProvider } = await import("@coinbase/agentkit");
  const { createWalletClient, http } = await import("viem");
  const { privateKeyToAccount } = await import("viem/accounts");
  const { base } = await import("viem/chains");

  const account = privateKeyToAccount(pk);
  const client = createWalletClient({
    account,
    chain: base,
    transport: http(process.env.BASE_RPC_URL || "https://mainnet.base.org"),
  });
  const walletProvider = new ViemWalletProvider(client);
  const x402Provider = x402ActionProvider();
  await AgentKit.from({ walletProvider, actionProviders: [x402Provider] });

  const result = await x402Provider.makeHttpRequestWithX402(walletProvider, {
    url: IMPEDANCE_URL,
    method: "POST",
    body: {
      structure: "microstrip",
      w_bot_mm: 0.30,
      h_sub_mm: 0.18,
      er_sub: 4.2,
      t_um: 35.0,
      freq_ghz: 2.45,
      include_fab_corners: true,
    },
  });
  console.log("Settled x402 Response:\n", JSON.stringify(result, null, 2));
}

if (process.argv.includes("--probe-only")) {
  probeOnly().catch((e) => {
    console.error(e);
    process.exit(1);
  });
} else {
  runLiveAgentKit().catch((e) => {
    console.error(e);
    process.exit(1);
  });
}
