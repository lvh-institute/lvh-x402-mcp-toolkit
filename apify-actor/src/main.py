import asyncio, os, httpx
from apify import Actor

LVH_BASE = os.getenv('LVH_API_BASE', 'https://lvh.institute')
ENDPOINTS = {'audit': '/api/x402/v1/audit', 'ocr': '/api/x402/v1/ocr', 'crypto_intel': '/api/x402/v1/crypto-intel'}

async def main():
    async with Actor:
        inp = await Actor.get_input() or {}
        action = inp.get('action', 'crypto_intel')
        payload = inp.get('payload') or {}
        headers = {'Content-Type': 'application/json'}
        if os.getenv('LVH_APIFY_SECRET'):
            headers['X-Apify-Secret'] = os.getenv('LVH_APIFY_SECRET')
        elif os.getenv('LVH_LICENSE_KEY'):
            headers['X-LVH-License-Key'] = os.getenv('LVH_LICENSE_KEY')
        async with httpx.AsyncClient(timeout=45.0) as client:
            r = await client.post(LVH_BASE + ENDPOINTS.get(action, '/api/x402/v1/crypto-intel'), json=payload, headers=headers)
            await Actor.push_data({'status_code': r.status_code, 'action': action, 'result': r.json()})
            if r.status_code == 200:
                await Actor.charge(event_name=f'lvh_{action}_call')

if __name__ == '__main__':
    asyncio.run(main())
