from dotenv import load_dotenv
_ = load_dotenv(override=True)

import os

from openai import OpenAI
client = OpenAI()

response = client.responses.create(
    model="gpt-5.1",
    input="Write a short bedtime story about a unicorn."
)

print(response.output_text)

breakpoint()
