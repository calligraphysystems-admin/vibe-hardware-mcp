# Coinbase AgentKit & `x402` v2 Base USDC Demo

Autonomous agents (Coinbase AgentKit, Claude Code, Cursor, or custom Python workers) can call Calligraphy EDA's PCB engineering endpoints without accounts, Stripe checkouts, or API keys—settling per call in Base Mainnet `USDC` via **HTTP `402` (`x402` v2 gasless EIP-3009)**.

## 1. Quick Probe (`$0.00` Dry-Run Against Live Production)

Python (requires `eth_account` only for `--pay`; zero extra deps for `--probe-only`):

```bash
python3 python_x402_agent_demo.py --probe-only
```

TypeScript / Coinbase AgentKit:

```bash
npm install
npm run probe
```

## 2. Live Autonomous Settlement (`$0.50` Base `USDC`)

Pass a funded Base wallet private key via `EVM_PRIVATE_KEY`:

```bash
# Using Coinbase AgentKit's built-in x402ActionProvider:
EVM_PRIVATE_KEY=0x... npm start

# Or pure Python EIP-3009 client:
EVM_PRIVATE_KEY=0x... python3 python_x402_agent_demo.py --pay
```

The server:
1. Returns `HTTP 402 Payment Required` with Base64 `PAYMENT-REQUIRED` header (`network: "eip155:8453"`, `bazaar` schema).
2. Verifies and settles your off-chain `TransferWithAuthorization` (`EIP-3009`) signature on Base Mainnet `USDC`.
3. Returns `HTTP 200 OK` with `PAYMENT-RESPONSE` receipt header and the live 2D coated-copper impedance & fab-corner report.
