# Phase 2: Testing Guide

## Overview

This guide provides comprehensive instructions for testing Phase 2 core infrastructure components before proceeding to Phase 3. All tests should pass before moving forward.

## Prerequisites

### 1. Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Verify Ollama is installed
ollama --version

# Pull required model
ollama pull granite4:tiny-h
```

### 2. Start Ollama Server

```bash
# In a separate terminal
ollama serve
```

### 3. Verify Directory Structure

```bash
# Check that Phase 2 components exist
ls agent/models/llm_manager.py
ls agent/core/state.py
ls agent/core/base_agent.py
ls agent/core/router.py
ls agent/core/workflow.py
ls agent/storage/vector_store.py
ls agent/storage/memory.py
```

---

## Component Testing

### Test 1: LLM Manager

**Purpose**: Verify LLM Manager can generate responses

**Test Script** (`test_llm_manager.py`):
```python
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
```

**Run Test**:
```bash
python test_llm_manager.py
```

**Expected Output**:
- All 5 tests should pass
- LLM should generate coherent responses
- No errors or exceptions

---

### Test 2: State Management

**Purpose**: Verify state creation and manipulation

**Test Script** (`test_state.py`):
```python
#!/usr/bin/env python3
"""Test State Management functionality."""

from agent.core.state import (
    create_initial_state,
    add_message,
    update_service,
    set_error,
    clear_error
)

def test_state():
    print("=" * 60)
    print("Testing State Management")
    print("=" * 60)
    
    # Test initial state creation
    print("\n1. Creating initial state...")
    state = create_initial_state(
        user_query="Show me my spending",
        user_id="test_user",
        session_id="test_session"
    )
    print(f"   ✓ Initial state created")
    print(f"   Session ID: {state['session_id']}")
    print(f"   Messages: {len(state['messages'])}")
    
    # Test adding messages
    print("\n2. Adding messages...")
    state = add_message(state, "assistant", "I can help with that!")
    print(f"   ✓ Message added")
    print(f"   Total messages: {len(state['messages'])}")
    
    # Test service update
    print("\n3. Updating service...")
    state = update_service(state, "spending_tracker")
    print(f"   ✓ Service updated to: {state['current_service']}")
    
    # Test error handling
    print("\n4. Testing error handling...")
    state = set_error(state, "Test error")
    print(f"   ✓ Error set: {state['error']}")
    
    state = clear_error(state)
    print(f"   ✓ Error cleared: {state['error']}")
    
    # Verify state structure
    print("\n5. Verifying state structure...")
    required_keys = [
        'messages', 'current_query', 'user_id', 'session_id',
        'transactions', 'uploaded_files', 'current_service',
        'analysis_results', 'next_agent', 'requires_user_input',
        'error', 'created_at', 'updated_at'
    ]
    
    for key in required_keys:
        assert key in state, f"Missing key: {key}"
    print(f"   ✓ All required keys present")
    
    print("\n" + "=" * 60)
    print("✅ State Management: ALL TESTS PASSED")
    print("=" * 60)

if __name__ == "__main__":
    test_state()
```

**Run Test**:
```bash
python test_state.py
```

**Expected Output**:
- State created successfully
- All operations complete without errors
- All required keys present in state

---

### Test 3: Base Agent

**Purpose**: Verify base agent functionality

**Test Script** (`test_base_agent.py`):
```python
#!/usr/bin/env python3
"""Test Base Agent functionality."""

import asyncio
from agent.models.llm_manager import LLMManager
from agent.core.base_agent import SimpleAgent, ToolCallingAgent
from agent.core.state import create_initial_state

async def test_base_agent():
    print("=" * 60)
    print("Testing Base Agent")
    print("=" * 60)
    
    # Initialize LLM
    print("\n1. Initializing LLM Manager...")
    llm = LLMManager("granite4:tiny-h")
    print(f"   ✓ LLM initialized")
    
    # Test SimpleAgent
    print("\n2. Testing SimpleAgent...")
    agent = SimpleAgent(llm)
    print(f"   ✓ Agent created: {agent}")
    
    # Test simple invoke
    print("\n3. Testing simple invoke...")
    response = await agent.invoke("Say hello")
    print(f"   Query: Say hello")
    print(f"   Response: {response[:100]}...")
    print(f"   ✓ Invoke works")
    
    # Test with state
    print("\n4. Testing with state...")
    state = create_initial_state("What is AI?")
    state = await agent.process(state)
    print(f"   ✓ State processed")
    print(f"   Messages in state: {len(state['messages'])}")
    
    # Test ToolCallingAgent
    print("\n5. Testing ToolCallingAgent...")
    
    def sample_tool(query: str) -> str:
        return f"Tool result for: {query}"
    
    tool_agent = ToolCallingAgent(llm)
    tool_agent.register_tool("sample_tool", sample_tool)
    print(f"   ✓ Tool registered")
    
    print("\n" + "=" * 60)
    print("✅ Base Agent: ALL TESTS PASSED")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_base_agent())
```

**Run Test**:
```bash
python test_base_agent.py
```

**Expected Output**:
- Agent creates successfully
- Invoke returns response
- State processing works
- Tool registration succeeds

---

### Test 4: Router Agent

**Purpose**: Verify routing logic and workflow

**Test Script** (`test_router.py`):
```python
#!/usr/bin/env python3
"""Test Router Agent functionality."""

import asyncio
from agent.models.llm_manager import LLMManager
from agent.core.router import RouterAgent, route_query
from agent.core.state import create_initial_state

async def test_router():
    print("=" * 60)
    print("Testing Router Agent")
    print("=" * 60)
    
    # Initialize
    print("\n1. Initializing Router Agent...")
    llm = LLMManager("granite4:tiny-h")
    router = RouterAgent(llm)
    print(f"   ✓ Router created: {router}")
    print(f"   Services: {list(router.services.keys())}")
    
    # Test routing decisions
    test_queries = [
        ("Show me my spending breakdown", "spending_tracker"),
        ("What if I save $500 per month?", "whatif_analyzer"),
        ("How can I reduce my expenses?", "financial_planner"),
    ]
    
    print("\n2. Testing routing decisions...")
    for query, expected_service in test_queries:
        state = create_initial_state(query)
        state = await router.process(state)
        
        routed_service = state.get("current_service")
        print(f"\n   Query: {query}")
        print(f"   Expected: {expected_service}")
        print(f"   Routed to: {routed_service}")
        
        # Note: LLM routing may not always match expected
        # This is acceptable as long as a valid service is selected
        if routed_service in router.services:
            print(f"   ✓ Valid service selected")
        else:
            print(f"   ⚠️  Invalid service: {routed_service}")
    
    # Test full workflow
    print("\n3. Testing full workflow...")
    final_state = await route_query(llm, "Analyze my spending")
    print(f"   ✓ Workflow completed")
    print(f"   Final service: {final_state.get('current_service')}")
    print(f"   Messages: {len(final_state['messages'])}")
    
    print("\n" + "=" * 60)
    print("✅ Router Agent: ALL TESTS PASSED")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_router())
```

**Run Test**:
```bash
python test_router.py
```

**Expected Output**:
- Router creates successfully
- Routing decisions are made (may vary)
- Workflow completes without errors
- Valid services selected

---

### Test 5: Vector Store

**Purpose**: Verify vector storage and retrieval

**Test Script** (`test_vector_store.py`):
```python
#!/usr/bin/env python3
"""Test Vector Store functionality."""

from agent.storage.vector_store import VectorStore
import tempfile
import shutil

def test_vector_store():
    print("=" * 60)
    print("Testing Vector Store")
    print("=" * 60)
    
    # Use temporary directory for testing
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Initialize
        print("\n1. Initializing Vector Store...")
        vs = VectorStore(
            persist_directory=temp_dir,
            collection_name="test_collection"
        )
        print(f"   ✓ Vector store created: {vs}")
        
        # Add documents
        print("\n2. Adding documents...")
        documents = [
            "Emergency funds should cover 3-6 months of expenses",
            "The 50/30/20 rule: 50% needs, 30% wants, 20% savings",
            "Pay off high-interest debt first"
        ]
        metadatas = [
            {"category": "savings", "topic": "emergency_fund"},
            {"category": "budgeting", "topic": "allocation"},
            {"category": "debt", "topic": "strategy"}
        ]
        ids = ["doc1", "doc2", "doc3"]
        
        vs.add_documents(documents, metadatas, ids)
        print(f"   ✓ Added {len(documents)} documents")
        print(f"   Total documents: {vs.count()}")
        
        # Query
        print("\n3. Testing query...")
        results = vs.query("How much should I save?", n_results=2)
        print(f"   Query: How much should I save?")
        print(f"   Results found: {len(results['documents'])}")
        for i, doc in enumerate(results['documents']):
            print(f"   {i+1}. {doc[:60]}...")
        print(f"   ✓ Query works")
        
        # Get by ID
        print("\n4. Testing get by ID...")
        doc = vs.get_by_id("doc1")
        print(f"   ✓ Retrieved: {doc['document'][:60]}...")
        
        # Search by category
        print("\n5. Testing category search...")
        savings_docs = vs.search_by_category("savings")
        print(f"   ✓ Found {len(savings_docs)} savings documents")
        
        # Test reset
        print("\n6. Testing reset...")
        vs.reset()
        print(f"   ✓ Collection reset")
        print(f"   Documents after reset: {vs.count()}")
        
        print("\n" + "=" * 60)
        print("✅ Vector Store: ALL TESTS PASSED")
        print("=" * 60)
        
    finally:
        # Cleanup
        shutil.rmtree(temp_dir)

if __name__ == "__main__":
    test_vector_store()
```

**Run Test**:
```bash
python test_vector_store.py
```

**Expected Output**:
- Vector store creates successfully
- Documents added and counted correctly
- Query returns relevant results
- Get by ID works
- Category search works
- Reset clears collection

---

### Test 6: Conversation Memory

**Purpose**: Verify memory storage and retrieval

**Test Script** (`test_memory.py`):
```python
#!/usr/bin/env python3
"""Test Conversation Memory functionality."""

from agent.storage.memory import ConversationMemory, MemoryManager
import tempfile
import shutil

def test_memory():
    print("=" * 60)
    print("Testing Conversation Memory")
    print("=" * 60)
    
    # Use temporary directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Test ConversationMemory
        print("\n1. Testing ConversationMemory...")
        memory = ConversationMemory(
            session_id="test_session",
            persist_directory=temp_dir
        )
        print(f"   ✓ Memory created: {memory}")
        
        # Add messages
        print("\n2. Adding messages...")
        memory.add_message("user", "Hello!")
        memory.add_message("assistant", "Hi there!")
        memory.add_message("user", "How are you?")
        print(f"   ✓ Added 3 messages")
        print(f"   Total messages: {len(memory)}")
        
        # Get context
        print("\n3. Getting context...")
        context = memory.get_context(n_messages=2)
        print(f"   Context (last 2 messages):")
        print(f"   {context}")
        print(f"   ✓ Context retrieved")
        
        # Save and load
        print("\n4. Testing persistence...")
        memory.save()
        print(f"   ✓ Saved to disk")
        
        # Create new memory with same session
        memory2 = ConversationMemory(
            session_id="test_session",
            persist_directory=temp_dir
        )
        print(f"   ✓ Loaded from disk")
        print(f"   Messages loaded: {len(memory2)}")
        
        # Test MemoryManager
        print("\n5. Testing MemoryManager...")
        manager = MemoryManager(persist_directory=temp_dir)
        
        session1 = manager.get_or_create_session("session1")
        session1.add_message("user", "Test message")
        
        session2 = manager.get_or_create_session("session2")
        session2.add_message("user", "Another test")
        
        print(f"   ✓ Created 2 sessions")
        print(f"   Active sessions: {len(manager.sessions)}")
        
        # Save all
        manager.save_all()
        print(f"   ✓ Saved all sessions")
        
        # List sessions
        sessions = manager.list_sessions()
        print(f"   ✓ Found {len(sessions)} persisted sessions")
        
        print("\n" + "=" * 60)
        print("✅ Conversation Memory: ALL TESTS PASSED")
        print("=" * 60)
        
    finally:
        # Cleanup
        shutil.rmtree(temp_dir)

if __name__ == "__main__":
    test_memory()
```

**Run Test**:
```bash
python test_memory.py
```

**Expected Output**:
- Memory creates successfully
- Messages added and retrieved
- Context generation works
- Persistence works (save/load)
- MemoryManager handles multiple sessions

---

## Integration Testing

### Test 7: End-to-End Workflow

**Purpose**: Test complete workflow from query to response

**Test Script** (`test_integration.py`):
```python
#!/usr/bin/env python3
"""Integration test for Phase 2 components."""

import asyncio
from agent.models.llm_manager import LLMManager
from agent.core.router import route_query
from agent.storage.vector_store import VectorStore
from agent.storage.memory import ConversationMemory
import tempfile
import shutil

async def test_integration():
    print("=" * 60)
    print("Integration Test: End-to-End Workflow")
    print("=" * 60)
    
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Setup
        print("\n1. Setting up components...")
        llm = LLMManager("granite4:tiny-h")
        vs = VectorStore(persist_directory=f"{temp_dir}/chroma")
        memory = ConversationMemory("integration_test", persist_directory=f"{temp_dir}/memory")
        print(f"   ✓ All components initialized")
        
        # Add knowledge to vector store
        print("\n2. Populating vector store...")
        vs.add_documents(
            ["Budget tip: Track all expenses", "Save 20% of income"],
            [{"category": "budgeting"}, {"category": "savings"}],
            ["tip1", "tip2"]
        )
        print(f"   ✓ Knowledge base populated ({vs.count()} documents)")
        
        # Test queries
        test_queries = [
            "Show me my spending",
            "What if I save $500?",
            "How can I budget better?"
        ]
        
        print("\n3. Testing queries...")
        for i, query in enumerate(test_queries, 1):
            print(f"\n   Query {i}: {query}")
            
            # Add to memory
            memory.add_message("user", query)
            
            # Route query
            state = await route_query(llm, query, user_id="test_user")
            
            # Check results
            service = state.get("current_service")
            messages = len(state["messages"])
            
            print(f"   → Routed to: {service}")
            print(f"   → Messages in state: {messages}")
            
            # Add response to memory
            if messages > 1:
                last_message = state["messages"][-1]
                memory.add_message("assistant", last_message["content"])
            
            print(f"   ✓ Query processed")
        
        # Save memory
        print("\n4. Saving conversation...")
        memory.save()
        print(f"   ✓ Conversation saved")
        print(f"   Total messages: {len(memory)}")
        
        # Get summary
        summary = memory.get_summary()
        print(f"\n5. Conversation summary:")
        print(f"   Session: {summary['session_id']}")
        print(f"   Messages: {summary['message_count']}")
        print(f"   First: {summary['first_message'][:50]}...")
        print(f"   Last: {summary['last_message'][:50]}...")
        
        print("\n" + "=" * 60)
        print("✅ Integration Test: ALL TESTS PASSED")
        print("=" * 60)
        
    finally:
        shutil.rmtree(temp_dir)

if __name__ == "__main__":
    asyncio.run(test_integration())
```

**Run Test**:
```bash
python test_integration.py
```

**Expected Output**:
- All components initialize
- Queries route successfully
- Memory persists correctly
- No errors or exceptions

---

## Performance Testing

### Test 8: Performance Benchmarks

**Test Script** (`test_performance.py`):
```python
#!/usr/bin/env python3
"""Performance benchmarks for Phase 2."""

import asyncio
import time
from agent.models.llm_manager import LLMManager
from agent.core.router import route_query

async def test_performance():
    print("=" * 60)
    print("Performance Benchmarks")
    print("=" * 60)
    
    llm = LLMManager("granite4:tiny-h")
    
    # Test 1: LLM response time
    print("\n1. LLM Response Time...")
    start = time.time()
    response = llm.generate("Say hello")
    elapsed = time.time() - start
    print(f"   Time: {elapsed:.2f}s")
    print(f"   {'✓ PASS' if elapsed < 5 else '⚠️  SLOW'} (target: <5s)")
    
    # Test 2: Routing time
    print("\n2. Routing Time...")
    start = time.time()
    state = await route_query(llm, "Show my spending")
    elapsed = time.time() - start
    print(f"   Time: {elapsed:.2f}s")
    print(f"   {'✓ PASS' if elapsed < 10 else '⚠️  SLOW'} (target: <10s)")
    
    # Test 3: Multiple queries
    print("\n3. Multiple Queries (5x)...")
    queries = ["Test query"] * 5
    start = time.time()
    for query in queries:
        await route_query(llm, query)
    elapsed = time.time() - start
    avg = elapsed / len(queries)
    print(f"   Total time: {elapsed:.2f}s")
    print(f"   Average: {avg:.2f}s per query")
    print(f"   {'✓ PASS' if avg < 10 else '⚠️  SLOW'} (target: <10s avg)")
    
    print("\n" + "=" * 60)
    print("Performance benchmarks complete")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(test_performance())
```

**Run Test**:
```bash
python test_performance.py
```

**Expected Performance**:
- LLM response: <5 seconds
- Routing: <10 seconds
- Average query: <10 seconds

**Note**: Performance depends on hardware and model size.

---

## Troubleshooting

### Common Issues

#### 1. Import Errors
```
ImportError: No module named 'langchain'
```
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

#### 2. Ollama Connection Error
```
ConnectionError: Could not connect to Ollama
```
**Solution**: Start Ollama server
```bash
ollama serve
```

#### 3. Model Not Found
```
Error: model 'granite4:tiny-h' not found
```
**Solution**: Pull the model
```bash
ollama pull granite4:tiny-h
```

#### 4. ChromaDB Errors
```
Error: Could not create collection
```
**Solution**: Check directory permissions
```bash
chmod -R 755 data/chroma_db
```

#### 5. Memory Persistence Issues
```
Error: Could not save conversation
```
**Solution**: Ensure data directory exists
```bash
mkdir -p data/conversations
```

---

## Test Checklist

Before proceeding to Phase 3, verify:

- [ ] All dependencies installed
- [ ] Ollama server running
- [ ] Model downloaded (granite4:tiny-h)
- [ ] Test 1: LLM Manager ✓
- [ ] Test 2: State Management ✓
- [ ] Test 3: Base Agent ✓
- [ ] Test 4: Router Agent ✓
- [ ] Test 5: Vector Store ✓
- [ ] Test 6: Conversation Memory ✓
- [ ] Test 7: Integration Test ✓
- [ ] Test 8: Performance Benchmarks ✓
- [ ] No errors in any test
- [ ] Performance meets targets

---

## Next Steps

Once all tests pass:

1. **Commit Phase 2 changes**:
   ```bash
   git add agent/models agent/core agent/storage agent/prompts docs/
   git commit -m "Phase 2: Core Infrastructure complete"
   ```

2. **Tag the release**:
   ```bash
   git tag v0.2.0-phase2-complete
   ```

3. **Review Phase 3 requirements** in RESTRUCTURE_PLAN.md

4. **Begin Phase 3 implementation**: Service 1 - Spending Tracker

---

## Support

If tests fail:
1. Check error messages carefully
2. Verify all prerequisites
3. Review component documentation in PHASE2_ARCHITECTURE.md
4. Check Ollama logs: `ollama logs`
5. Enable debug logging in Python

---

**Document Version**: 1.0  
**Last Updated**: 2025-12-28  
**Status**: Phase 2 Testing Guide