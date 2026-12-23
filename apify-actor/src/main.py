import asyncio
import os
import httpx
from apify import Actor

LVH_BASE = os.getenv("LVH_API_BASE", "https://lvh.institute").rstrip("/")
ENDPOINTS = {
    "audit": "/api/x402/v1/audit",
    "ocr": "/api/x402/v1/ocr",
    "crypto_intel": "/api/x402/v1/crypto-intel",
}


async def main():
    async with Actor:
        inp = await Actor.get_input() or {}
        action = str(inp.get("action") or "crypto_intel").strip()
        if action not in ENDPOINTS:
            action = "crypto_intel"
        payload = inp.get("payload") or {}
        headers = {"Content-Type": "application/json"}
        if os.getenv("LVH_APIFY_SECRET"):
            headers["X-Apify-Secret"] = os.environ["LVH_APIFY_SECRET"]
        elif os.getenv("LVH_LICENSE_KEY"):
            headers["X-LVH-License-Key"] = os.environ["LVH_LICENSE_KEY"]
        url = LVH_BASE + ENDPOINTS[action]
        async with httpx.AsyncClient(timeout=60.0) as client:
            r = await client.post(url, json=payload, headers=headers)
            try:
                body = r.json()
            except Exception:
                body = {"raw_text": r.text[:4000]}
            await Actor.push_data({
                "status_code": r.status_code,
                "action": action,
                "result": body,
            })
            if r.status_code == 200:
                try:
                    await Actor.charge(event_name=f"lvh_{action}_call")
                except Exception as exc:
                    Actor.log.info(f"Charge skipped (not monetized or dry run): {exc}")


if __name__ == "__main__":
    asyncio.run(main())
