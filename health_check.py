#!/usr/bin/env python3
import time
from datetime import datetime
from anthropic import Anthropic

client = Anthropic()

timestamp = datetime.now().isoformat()
start_time = time.time()

try:
    response = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=10,
        messages=[
            {"role": "user", "content": "ping"}
        ]
    )
    response_time = time.time() - start_time
    print(f"[{timestamp}] Health check: OK (response time: {response_time:.2f}s)")
except Exception as e:
    print(f"[{timestamp}] Health check: FAILED")
    print(f"Error: {e}")
