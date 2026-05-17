#!/usr/bin/env python3
import anthropic
import time
from datetime import datetime

def health_check():
    timestamp = datetime.now().isoformat()
    start_time = time.time()

    try:
        client = anthropic.Anthropic()
        message = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[
                {"role": "user", "content": "ping"}
            ]
        )

        response_time = time.time() - start_time
        status = "OK"
        output = f"[{timestamp}] Health check: {status} (response time: {response_time:.3f}s)"

    except Exception as e:
        response_time = time.time() - start_time
        status = "FAILED"
        output = f"[{timestamp}] Health check: {status} ({str(e)})"

    print(output)
    return status == "OK"

if __name__ == "__main__":
    health_check()
