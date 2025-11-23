from agent.model_runner import LocalLLM
from agent.prompts.granite4_tiny_h_templates import test_prompt

llm = LocalLLM("granite4:tiny-h")
response = llm.generate(test_prompt)
print("Response from LLM:")
print(response)
breakpoint()
