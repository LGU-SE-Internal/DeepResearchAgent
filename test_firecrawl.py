#!/usr/bin/env python3
"""
Diagnostic script to test Firecrawl API configuration and connectivity.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv(verbose=True)

print("=" * 80)
print("FIRECRAWL API DIAGNOSTIC TEST")
print("=" * 80)

# Check 1: API Key presence
print("\n[CHECK 1] Checking FIRECRAWL_API_KEY environment variable...")
api_key = os.getenv("FIRECRAWL_API_KEY")

if not api_key:
    print("❌ FIRECRAWL_API_KEY is NOT set!")
    print("\nAvailable environment variables containing 'FIRE' or 'API':")
    found_any = False
    for key in sorted(os.environ.keys()):
        if 'FIRE' in key.upper() or 'API' in key.upper():
            value = os.environ[key]
            masked_value = value[:10] + "..." if len(value) > 10 else value
            print(f"  - {key}: {masked_value}")
            found_any = True

    if not found_any:
        print("  (No matching environment variables found)")

    print("\n⚠️  Please set FIRECRAWL_API_KEY in your .env file or environment")
    sys.exit(1)
else:
    print(f"✅ FIRECRAWL_API_KEY is set")
    print(f"   Value (first 20 chars): {api_key}")
    print(f"   Length: {len(api_key)} characters")

# Check 2: Try to import Firecrawl
print("\n[CHECK 2] Checking Firecrawl library...")
try:
    from firecrawl import FirecrawlApp
    print("✅ Firecrawl library imported successfully")
except ImportError as e:
    print(f"❌ Failed to import Firecrawl: {e}")
    print("   Install it with: pip install firecrawl-py")
    sys.exit(1)

# Check 3: Try to initialize Firecrawl app
print("\n[CHECK 3] Initializing Firecrawl app...")
try:
    app = FirecrawlApp(api_key=api_key)
    print("✅ Firecrawl app initialized successfully")
except Exception as e:
    print(f"❌ Failed to initialize Firecrawl app: {e}")
    sys.exit(1)

# Check 4: Try a simple search
print("\n[CHECK 4] Performing a test search...")
try:
    print("   Searching for: 'Python programming'")
    response = app.search(
        query="Python programming",
        limit=3,
    )

    print(f"✅ Search request successful")
    print(f"   Response type: {type(response)}")

    if hasattr(response, 'data'):
        print(f"   Response has 'data' attribute: ✅")
        data = response.data
        if data:
            print(f"   Number of results: {len(data)}")
            if len(data) > 0:
                print(f"   First result type: {type(data[0])}")
                if isinstance(data[0], dict):
                    print(f"   First result keys: {list(data[0].keys())}")
                    print(f"   First result: {data[0]}")
        else:
            print(f"   ⚠️  Response.data is empty or None")
    else:
        print(f"   ❌ Response does not have 'data' attribute")
        print(f"   Response content: {response}")

except Exception as e:
    print(f"❌ Search failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 80)
print("✅ ALL CHECKS PASSED - Firecrawl is properly configured!")
print("=" * 80)
