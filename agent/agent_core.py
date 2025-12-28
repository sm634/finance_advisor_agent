import asyncio
import httpx  # for MCP server calls via HTTP
from model_runner import LocalLLM
from typing import Any

MCP_SERVER_URL = "http://localhost:8000"

class Agent:
    def __init__(self, llm: LocalLLM):
        self.llm = llm

    async def call_tool(self, tool_name: str, arguments: dict) -> Any:
        """Call the MCP server to execute a tool."""
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{MCP_SERVER_URL}/tool/{tool_name}",
                json=arguments,
            )
            resp.raise_for_status()
            return resp.json()

    async def process(self, user_input: str) -> str:
        """Main agent logic: decide whether to call tools, then respond."""
        # Simplest: pass to LLM for response
        prompt = f"User: {user_input}\nAssistant:"
        # Optionally decide if tool call is needed; here we skip tool logic
        output = self.llm.generate(prompt)
        return output

    def run_sync(self):
        loop = asyncio.get_event_loop()
        try:
            while True:
                user = input("You: ")
                if user.lower() in ("exit","quit"):
                    break
                out = loop.run_until_complete(self.process(user))
                print("Assistant:", out)
        finally:
            loop.close()

if __name__ == "__main__":
    llm = LocalLLM(model_config_name="config/granite4:tiny-h.yaml")
    agent = Agent(llm)
    agent.run_sync()
