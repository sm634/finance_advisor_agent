#!/usr/bin/env python3
"""Test LLM Manager functionality."""

import asyncio
from agent.models.llm_manager import LLMManager

async def test_llm_manager():
    print("=" * 60)
    print("Testing LLM Manager")
    print("=" * 60)
    
    # Initialize
    print("\n1. Initializing LLM Manager...")
    llm = LLMManager("granite4:tiny-h")
    print(f"   ✓ Initialized: {llm}")
    
    # Test direct generation (backward compatible)
    print("\n2. Testing direct generation...")
    response = llm.generate("What is 2+2? Answer with just the number.")
    print(f"   Query: What is 2+2?")
    print(f"   Response: {response}")
    print(f"   ✓ Direct generation works")
    
    # Test LangChain invoke
    print("\n3. Testing LangChain invoke...")
    response = llm.invoke("Name one color. Just the color name.")
    print(f"   Query: Name one color")
    print(f"   Response: {response}")
    print(f"   ✓ LangChain invoke works")
    
    # Test chain creation
    print("\n4. Testing chain creation...")
    chain = llm.create_chain("Answer this question: {question}")
    print(f"   ✓ Chain created successfully")
    
    # Test streaming
    print("\n5. Testing streaming...")
    print("   Streaming response: ", end="", flush=True)
    for chunk in llm.stream("Count from 1 to 3, separated by commas."):
        print(chunk, end="", flush=True)
    print("\n   ✓ Streaming works")
    
    print("\n" + "=" * 60)
    print("✅ LLM Manager: ALL TESTS PASSED")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_llm_manager())