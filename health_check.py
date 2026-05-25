#!/usr/bin/env python3
import sys
import time
from datetime import datetime
from anthropic import Anthropic

def health_check():
    try:
        start_time = time.time()
        timestamp = datetime.now().isoformat()

        client = Anthropic()
        message = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[
                {"role": "user", "content": "ping"}
            ]
        )

        response_time = time.time() - start_time
        status = "OK"
        output = f"[{timestamp}] Health check: {status} (response time: {response_time:.2f}s)"

    except Exception as e:
        timestamp = datetime.now().isoformat()
        status = "FAILED"
        output = f"[{timestamp}] Health check: {status} - {str(e)}"

    print(output)
    return output

if __name__ == "__main__":
    health_check()
