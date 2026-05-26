#!/usr/bin/env python3
"""Anthropic API health check utility"""

import time
from datetime import datetime
from anthropic import Anthropic

def health_check():
    try:
        client = Anthropic()

        # Record start time
        start_time = time.time()
        timestamp = datetime.now().isoformat()

        # Make minimal API call
        response = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[
                {"role": "user", "content": "ping"}
            ]
        )

        # Record end time and calculate response time
        response_time = time.time() - start_time

        # Output result
        print(f"[{timestamp}] Health check: OK (response time: {response_time:.3f}s)")
        print(f"Response: {response.content[0].text}")

        return True

    except Exception as e:
        timestamp = datetime.now().isoformat()
        print(f"[{timestamp}] Health check: FAILED")
        print(f"Error: {str(e)}")
        return False

if __name__ == "__main__":
    health_check()
