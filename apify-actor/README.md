# LVH Omni AI: Smart Contract Audit, Invoice OCR & Crypto Intel

Production Apify Actor powered by **LVH Institute** (`https://lvh.institute/hub`).

## Actions & Pay-Per-Event Pricing
| Action | Event Name | Price | Description |
| --- | --- | --- | --- |
| `audit` | `lvh_audit_call` | `$1.50` | Static + Slither smart contract pre-audit (Solidity, Rust, Python) |
| `ocr` | `lvh_ocr_call` | `$0.05` | Structured document & invoice OCR-to-JSON and table extraction |
| `crypto_intel` | `lvh_crypto_intel_call` | `$0.10` | Live Top-500 crypto market snapshots, anomalies, signals & open Web3 bounties |

## Sample Inputs

### 1. Crypto & Open Bounty Intel (`crypto_intel`)
```json
{
  "action": "crypto_intel",
  "payload": { "symbol": "BTC", "include_bounties": true, "limit": 5 }
}
```

### 2. Smart Contract Pre-Audit (`audit`)
```json
{
  "action": "audit",
  "payload": {
    "tech_stack": "solidity",
    "code_text": "pragma solidity ^0.8.20; contract Demo { address owner; function withdraw() public { require(tx.origin == owner); payable(msg.sender).transfer(address(this).balance); } }"
  }
}
```

### 3. Document OCR / Parsing (`ocr`)
```json
{
  "action": "ocr",
  "payload": {
    "mode": "doc_invoice",
    "text_input": "Invoice #1042\nVendor: LVH Lab\nTotal: $450.00"
  }
}
```

Links:
- Live Hub: https://lvh.institute/hub
- MCP Server & Toolkit: https://github.com/lvh-institute/lvh-x402-mcp-toolkit
