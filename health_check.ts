import Anthropic from "@anthropic-ai/sdk";

async function healthCheck(): Promise<void> {
  const client = new Anthropic();
  const timestamp = new Date().toISOString();
  const startTime = Date.now();

  try {
    const response = await client.messages.create({
      model: "claude-opus-4-7",
      max_tokens: 10,
      messages: [{ role: "user", content: "ping" }],
    });

    const responseTime = Date.now() - startTime;
    console.log(`[${timestamp}] Health check: OK (${responseTime}ms)`);
  } catch (error) {
    const responseTime = Date.now() - startTime;
    const message = error instanceof Error ? error.message : String(error);
    console.log(`[${timestamp}] Health check: FAILED (${responseTime}ms)`);
    console.error(`Error: ${message}`);
  }
}

healthCheck();
