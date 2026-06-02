#!/usr/bin/env python3
"""
Anthropic API Health Check Script
Tests API connectivity with a minimal request and logs timestamp, status, and response time.
"""

import os
import sys
import time
from datetime import datetime

import anthropic


def health_check():
    """Perform a health check on the Anthropic API."""
    timestamp = datetime.now().isoformat()
    start_time = time.time()

    try:
        client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

        # Minimal API call with "ping" message
        response = client.messages.create(
            model="claude-opus-4-8",
            max_tokens=10,
            messages=[{"role": "user", "content": "ping"}],
        )

        response_time = time.time() - start_time

        # Check for successful response
        if response and response.content:
            status = "OK"
            output = f"[{timestamp}] Health check: {status} (response time: {response_time:.2f}s)"
        else:
            status = "FAILED"
            output = f"[{timestamp}] Health check: {status} (empty response)"

    except anthropic.APIError as e:
        response_time = time.time() - start_time
        status = "FAILED"
        output = f"[{timestamp}] Health check: {status} (API error: {e.status_code})"
    except Exception as e:
        response_time = time.time() - start_time
        status = "FAILED"
        output = f"[{timestamp}] Health check: {status} (error: {str(e)})"

    print(output)
    return status == "OK"


if __name__ == "__main__":
    success = health_check()
    sys.exit(0 if success else 1)
