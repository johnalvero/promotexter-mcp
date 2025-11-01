#!/usr/bin/env python3
"""Test script to verify Promotexter API connection"""

import asyncio
import httpx
import os

async def test_balance():
    """Test balance inquiry endpoint"""
    api_key = os.getenv("PROMOTEXTER_API_KEY", "test_key")
    api_secret = os.getenv("PROMOTEXTER_API_SECRET", "test_secret")

    print(f"Testing with API Key: {api_key[:10]}...")
    print(f"Testing with API Secret: {api_secret[:10]}...")

    try:
        async with httpx.AsyncClient() as client:
            url = "https://api.promotexter.com/api/account/balance"
            params = {
                "apiKey": api_key,
                "apiSecret": api_secret
            }

            print(f"\nCalling: {url}")
            print(f"Params: apiKey={api_key[:10]}..., apiSecret={api_secret[:10]}...\n")

            response = await client.get(url, params=params, timeout=30.0)

            print(f"Status Code: {response.status_code}")
            print(f"Response Headers: {dict(response.headers)}")
            print(f"Response Body: {response.text}")

            if response.status_code == 200:
                data = response.json()
                print(f"\n✅ Success!")
                print(f"Available Balance: {data.get('availableBalance', 'N/A')}")
                print(f"Account Balance: {data.get('accountBalance', 'N/A')}")
                print(f"Credit Limit: {data.get('creditLimit', 'N/A')}")
                print(f"Withheld: {data.get('withheld', 'N/A')}")
            else:
                print(f"\n❌ Error: HTTP {response.status_code}")

    except Exception as e:
        print(f"\n❌ Exception: {e}")

if __name__ == "__main__":
    asyncio.run(test_balance())
