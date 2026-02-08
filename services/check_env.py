"""
Environment Check Script
======================
A standalone script to validate the application environment and API keys.
Can be run manually to verify connectivity before starting the server.

Usage:
    python services/check_env.py
"""

import asyncio
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.validator import validate_api_keys

if __name__ == "__main__":
    print("Running API Key Validation...")
    is_valid = asyncio.run(validate_api_keys())
    if is_valid:
        print("\n✅ All keys are valid!")
        sys.exit(0)
    else:
        print("\n❌ Validation failed. Check the logs above for details.")
        sys.exit(1)
