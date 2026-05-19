#!/usr/bin/env python3
"""
Anthropic API health check script.
Sends a minimal 'ping' message and logs the result with timestamp.
"""

import os
import sys
from datetime import datetime
from time import time

from anthropic import Anthropic


def health_check() -> None:
    """
    Perform a health check on the Anthropic API.
    Logs timestamp, status (ok/fail), and response time.
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] Health check: FAILED - Missing ANTHROPIC_API_KEY")
        sys.exit(1)

    client = Anthropic(api_key=api_key)

    start_time = time()
    try:
        response = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[{"role": "user", "content": "ping"}],
        )
        elapsed_ms = (time() - start_time) * 1000
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] Health check: OK ({elapsed_ms:.1f}ms)")
    except Exception as e:
        elapsed_ms = (time() - start_time) * 1000
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] Health check: FAILED ({elapsed_ms:.1f}ms) - {type(e).__name__}: {e}")
        sys.exit(1)


if __name__ == "__main__":
    health_check()
