#!/usr/bin/env python3

import os
import sys
import time
from datetime import datetime
from anthropic import Anthropic

def health_check():
    """Verify Anthropic API is reachable with a minimal ping message."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print(f"[{datetime.now().isoformat()}] Health check: FAILED - No API key")
        return False

    try:
        client = Anthropic(api_key=api_key)

        start_time = time.time()
        timestamp = datetime.now().isoformat()

        # Send minimal message
        response = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[{"role": "user", "content": "ping"}]
        )

        elapsed_time = time.time() - start_time

        # Log result
        print(f"[{timestamp}] Health check: OK (response_time={elapsed_time:.3f}s)")
        return True

    except Exception as e:
        timestamp = datetime.now().isoformat()
        print(f"[{timestamp}] Health check: FAILED - {str(e)}")
        return False

if __name__ == "__main__":
    success = health_check()
    sys.exit(0 if success else 1)
