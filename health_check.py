#!/usr/bin/env python3
import time
from datetime import datetime
from anthropic import Anthropic

client = Anthropic()
timestamp = datetime.utcnow().isoformat() + "Z"
start_time = time.time()

try:
    response = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=10,
        messages=[{"role": "user", "content": "ping"}],
    )
    elapsed = (time.time() - start_time) * 1000  # Convert to ms
    print(f"[{timestamp}] Health check: OK ({elapsed:.0f}ms)")
except Exception as e:
    elapsed = (time.time() - start_time) * 1000
    print(f"[{timestamp}] Health check: FAILED ({elapsed:.0f}ms)")
    print(f"Error: {str(e)}")
