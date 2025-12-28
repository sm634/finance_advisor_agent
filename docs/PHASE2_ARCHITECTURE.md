# Phase 2: Core Infrastructure Architecture

## Overview

Phase 2 implements the foundational infrastructure for the Finance Advisor Agent system. This includes enhanced LLM management, multi-agent orchestration with LangGraph, state management, and storage capabilities.

## Components Overview

### 1. LLM Manager (`agent/models/llm_manager.py`)

**Purpose**: Enhanced wrapper around Ollama with LangChain integration

**Key Features**:
- Backward compatible with original `LocalLLM` class
- LangChain integration for advanced workflows
- Support for both direct Ollama calls and LangChain chains
- Streaming capabilities
- Configuration management via YAML files

**Design Decisions**:
- **Dual Interface**: Maintains `generate()` for backward compatibility while adding `invoke()` for LangChain
- **Configuration-Driven**: Uses YAML files for model settings, making it easy to switch models
- **Flexible Integration**: Can be used standalone or as part of LangChain/LangGraph workflows

**Key Methods**:
```python
# Backward compatible generation
response = llm_manager.generate("What is 2+2?")

# LangChain integration
response = llm_manager.invoke("What is 2+2?")

# Create chains for complex workflows
chain = llm_manager.create_chain("Answer: {question}")

# Get LLM for LangGraph integration
llm = llm_manager.get_llm()
```

**Dependencies**:
- `ollama`: Direct Ollama client
- `langchain-community`: LangChain Ollama wrapper
- `pyyaml`: Configuration loading

**Future Enhancements**:
- Support for multiple LLM providers (OpenAI, Anthropic, etc.)
- Token counting and cost tracking
- Response caching
- Fine-tuning support

---

### 2. State Management (`agent/core/state.py`)

**Purpose**: Define and manage state for LangGraph workflows

**Key Features**:
- Type-safe state definitions using TypedDict
- Support for multiple state types (main, service-specific)
- Helper functions for state manipulation
- Operator-based list accumulation for messages and transactions

**Design Decisions**:
- **TypedDict over Pydantic**: Lighter weight, better LangGraph integration
- **Annotated Lists**: Uses `operator.add` for automatic list appending in LangGraph
- **Hierarchical States**: Main `AgentState` with service-specific sub-states
- **Immutable Updates**: State update functions return new state (functional approach)

**State Structure**:
```python
AgentState:
  - messages: List[Message]           # Conversation history
  - current_query: str                # Current user query
  - user_id: Optional[str]            # User identifier
  - session_id: str                   # Session identifier
  - transactions: List[Transaction]   # Financial transactions
  - uploaded_files: List[str]         # Uploaded file paths
  - current_service: Optional[str]    # Active service
  - analysis_results: Dict[str, Any]  # Analysis outputs
  - next_agent: Optional[str]         # Workflow routing
  - requires_user_input: bool         # User interaction flag
  - error: Optional[str]              # Error messages
  - created_at: str                   # Creation timestamp
  - updated_at: str                   # Last update timestamp
```

**Helper Functions**:
- `create_initial_state()`: Initialize new conversation
- `add_message()`: Add message to conversation
- `update_service()`: Set active service
- `set_error()` / `clear_error()`: Error management

**Future Enhancements**:
- State persistence to database
- State versioning for rollback
- State compression for long conversations
- State validation and sanitization

---

### 3. Base Agent (`agent/core/base_agent.py`)

**Purpose**: Abstract base class for all agents with common functionality

**Key Features**:
- Abstract `process()` method for agent implementations
- Common LLM calling with error handling
- State manipulation helpers
- Backward compatible `invoke()` method

**Design Decisions**:
- **Abstract Base Class**: Enforces consistent interface across agents
- **Composition over Inheritance**: Agents compose LLMManager rather than inherit
- **Async-First**: All processing is async for better concurrency
- **Error Handling**: Centralized error handling in base class

**Agent Types**:

1. **BaseAgent** (Abstract):
   - Must implement `process(state) -> state`
   - Provides common utilities

2. **SimpleAgent** (Concrete):
   - Basic query-response agent
   - Backward compatible with original `Agent` class
   - Good for testing and simple use cases

3. **ToolCallingAgent** (Concrete):
   - Supports external tool calls
   - Can register and invoke tools
   - Decides when to use tools vs direct response

**Usage Example**:
```python
# Create custom agent
class MyAgent(BaseAgent):
    async def process(self, state: AgentState) -> AgentState:
        query = state["current_query"]
        response = await self._call_llm(f"Answer: {query}")
        return self._add_response(state, response)

# Use simple agent
agent = SimpleAgent(llm_manager)
response = await agent.invoke("Hello!")
```

**Future Enhancements**:
- Agent memory and context management
- Agent-to-agent communication
- Agent performance monitoring
- Agent capability discovery

---

### 4. Router Agent (`agent/core/router.py`)

**Purpose**: Route user queries to appropriate services using LangGraph

**Key Features**:
- LLM-based routing decisions
- Service descriptions for intelligent routing
- Conditional workflow edges
- Placeholder service nodes for future implementation

**Design Decisions**:
- **LLM-Based Routing**: Uses LLM to understand intent and route appropriately
- **Prompt Separation**: Routing prompts stored in `agent/prompts/router_prompts.py`
- **Graceful Degradation**: Defaults to spending_tracker if routing unclear
- **Extensible**: Easy to add new services

**Routing Logic**:
1. User query received
2. LLM analyzes query against service descriptions
3. Service name extracted and validated
4. State updated with routing decision
5. Workflow continues to selected service

**Service Descriptions**:
- **spending_tracker**: Transaction analysis, categorization, visualizations
- **whatif_analyzer**: Scenario modeling, projections, comparisons
- **financial_planner**: Recommendations, optimization, cost-cutting

**Workflow Structure**:
```
Entry → Router → [Conditional Edge] → Service → End
                      ↓
        spending_tracker / whatif_analyzer / financial_planner
```

**Future Enhancements**:
- Multi-service routing (query spans multiple services)
- Routing confidence scores
- User preference learning
- Routing analytics and optimization

---

### 5. Workflow Builder (`agent/core/workflow.py`)

**Purpose**: Utilities for creating and managing LangGraph workflows

**Key Features**:
- Fluent builder interface for workflows
- Pre-built workflow templates (simple, sequential)
- Workflow execution helpers
- Workflow visualization support

**Design Decisions**:
- **Builder Pattern**: Fluent interface for readable workflow construction
- **Template Functions**: Common patterns as reusable functions
- **Separation of Concerns**: Workflow structure separate from node logic
- **Visualization Support**: Can generate Mermaid diagrams

**Usage Examples**:
```python
# Using builder
workflow = (WorkflowBuilder()
    .add_node("process", process_func)
    .set_entry("process")
    .add_edge("process", END)
    .build())

# Using templates
workflow = create_simple_workflow(llm_manager, process_func)

workflow = create_sequential_workflow(llm_manager, {
    "step1": func1,
    "step2": func2,
    "step3": func3
})
```

**Future Enhancements**:
- Parallel execution support
- Sub-workflow composition
- Workflow persistence and replay
- Dynamic workflow modification

---

### 6. Vector Store (`agent/storage/vector_store.py`)

**Purpose**: ChromaDB wrapper for RAG (Retrieval-Augmented Generation)

**Key Features**:
- Document storage and retrieval
- Semantic search with embeddings
- Metadata filtering
- Knowledge base loading from markdown files

**Design Decisions**:
- **ChromaDB**: Lightweight, embeddable vector database
- **Persistent Storage**: Data persists across restarts
- **Metadata Support**: Rich metadata for filtering and organization
- **Markdown-First**: Knowledge base in human-readable markdown

**Key Operations**:
```python
# Initialize
vector_store = VectorStore(
    persist_directory="data/chroma_db",
    collection_name="financial_knowledge"
)

# Add documents
vector_store.add_documents(
    documents=["Emergency fund guide...", "Budget tips..."],
    metadatas=[{"category": "savings"}, {"category": "budgeting"}],
    ids=["doc1", "doc2"]
)

# Query
results = vector_store.query(
    query_text="How to save money?",
    n_results=5
)

# Load knowledge base
count = vector_store.load_knowledge_base("data/knowledge_base")
```

**Use Cases**:
- Financial advice retrieval
- Similar transaction lookup
- Historical pattern matching
- Personalized recommendations

**Future Enhancements**:
- Multiple collection support
- Embedding model selection
- Hybrid search (keyword + semantic)
- Document chunking strategies

---

### 7. Conversation Memory (`agent/storage/memory.py`)

**Purpose**: Manage conversation history and context

**Key Features**:
- Session-based memory management
- Automatic persistence to disk
- Context window management
- Multi-session support via MemoryManager

**Design Decisions**:
- **Session-Based**: Each conversation has unique session ID
- **Automatic Persistence**: Saves to JSON for durability
- **Size Limits**: Configurable max messages to prevent memory bloat
- **Manager Pattern**: MemoryManager handles multiple sessions

**Key Operations**:
```python
# Single session
memory = ConversationMemory(session_id="user123")
memory.add_message("user", "Hello!")
memory.add_message("assistant", "Hi there!")
context = memory.get_context(n_messages=10)
memory.save()

# Multiple sessions
manager = MemoryManager()
session = manager.get_or_create_session("user123")
session.add_message("user", "What's my spending?")
manager.save_all()
```

**Use Cases**:
- Conversation continuity
- Context for LLM prompts
- User preference learning
- Conversation analytics

**Future Enhancements**:
- Semantic memory (important facts extraction)
- Memory summarization for long conversations
- Cross-session memory (user profile)
- Memory search and retrieval

---

## Component Interactions

### Typical Request Flow

```
1. User Query
   ↓
2. Create Initial State (state.py)
   ↓
3. Load Conversation Memory (memory.py)
   ↓
4. Router Agent Processes (router.py)
   ↓
5. LLM Manager Generates Response (llm_manager.py)
   ↓
6. Update State with Routing Decision (state.py)
   ↓
7. Workflow Routes to Service (workflow.py)
   ↓
8. Service Processes (placeholder in Phase 2)
   ↓
9. Save Conversation Memory (memory.py)
   ↓
10. Return Final State
```

### Data Flow

```
User Input
    ↓
AgentState (state.py)
    ↓
RouterAgent (router.py) ← LLMManager (llm_manager.py)
    ↓
Workflow (workflow.py)
    ↓
Service Agents (Phase 3+)
    ↓
VectorStore (vector_store.py) ← Knowledge Base
    ↓
ConversationMemory (memory.py)
    ↓
Response to User
```

---

## Design Patterns Used

### 1. **Builder Pattern**
- `WorkflowBuilder`: Fluent interface for workflow construction
- Separates construction from representation

### 2. **Strategy Pattern**
- Different agent types (SimpleAgent, ToolCallingAgent)
- Interchangeable processing strategies

### 3. **Template Method Pattern**
- `BaseAgent.process()`: Abstract method implemented by subclasses
- Common functionality in base class

### 4. **Facade Pattern**
- `LLMManager`: Simplifies Ollama + LangChain complexity
- `VectorStore`: Simplifies ChromaDB operations

### 5. **Manager Pattern**
- `MemoryManager`: Manages multiple conversation sessions
- Centralized session lifecycle management

---

## Technology Stack

### Core Libraries

| Library | Version | Purpose |
|---------|---------|---------|
| `ollama` | >=0.1.0 | Local LLM runtime |
| `langchain` | >=0.1.0 | LLM orchestration |
| `langchain-community` | >=0.0.20 | Community integrations |
| `langgraph` | >=0.0.20 | Multi-agent workflows |
| `chromadb` | >=0.4.0 | Vector database |
| `pyyaml` | >=6.0 | Configuration files |

### Why These Choices?

**Ollama**:
- ✅ 100% local processing (privacy)
- ✅ Easy model management
- ✅ Good performance on consumer hardware
- ✅ Active development

**LangChain/LangGraph**:
- ✅ Industry standard for LLM apps
- ✅ Rich ecosystem of integrations
- ✅ State management built-in
- ✅ Excellent for multi-agent systems

**ChromaDB**:
- ✅ Lightweight and embeddable
- ✅ No separate server needed
- ✅ Good Python integration
- ✅ Persistent storage

---

## Configuration Management

### Model Configuration (`agent/config/models/*.yaml`)

```yaml
model: "granite4:tiny-h"
temperature: 0.7
top_p: 0.9
top_k: 40
num_predict: 512
```

### Prompt Configuration (`agent/prompts/*.py`)

Prompts are stored as Python modules for:
- Version control
- Easy modification
- Type safety
- Reusability

Example:
```python
# agent/prompts/router_prompts.py
ROUTING_PROMPT = """You are a routing agent...
{services_description}
User query: "{user_query}"
Service:"""

def get_routing_prompt(user_query: str) -> str:
    return ROUTING_PROMPT.format(user_query=user_query)
```

---

## Error Handling Strategy

### Levels of Error Handling

1. **Component Level**: Each component handles its own errors
   ```python
   try:
       result = self.llm.generate(prompt)
   except Exception as e:
       raise RuntimeError(f"Generation failed: {str(e)}")
   ```

2. **Agent Level**: Agents catch and log errors, update state
   ```python
   try:
       state = await self.process(state)
   except Exception as e:
       state = set_error(state, str(e))
   ```

3. **Workflow Level**: Workflow handles terminal errors
   ```python
   if state.get("error"):
       return "end"  # Terminate workflow
   ```

### Error State Management

Errors are stored in state for:
- User feedback
- Debugging
- Analytics
- Recovery attempts

---

## Testing Strategy

See [PHASE2_TESTING.md](PHASE2_TESTING.md) for detailed testing guidelines.

---

## Performance Considerations

### LLM Manager
- **Caching**: Consider caching frequent queries
- **Batching**: Batch multiple requests when possible
- **Streaming**: Use streaming for long responses

### Vector Store
- **Indexing**: ChromaDB handles indexing automatically
- **Batch Operations**: Use batch add/query for efficiency
- **Collection Size**: Monitor collection size, consider archiving

### Memory
- **Size Limits**: Enforce max_messages to prevent bloat
- **Persistence**: Save periodically, not on every message
- **Cleanup**: Implement session cleanup for old conversations

---

## Security Considerations

### Data Privacy
- ✅ All processing is local (no data sent to cloud)
- ✅ Conversation data stored locally
- ✅ No telemetry by default

### Input Validation
- ⚠️ Validate user inputs before processing
- ⚠️ Sanitize file uploads
- ⚠️ Limit query length

### Access Control
- 🔄 To be implemented in future phases
- Session-based access
- User authentication

---

## Future Roadmap

### Phase 3: Service 1 - Spending Tracker
- Implement data ingestion agent
- Implement categorization agent
- Implement analysis agent
- Implement visualization agent

### Phase 4: Service 2 - What-If Analyzer
- Implement scenario modeling
- Implement financial projections
- Implement comparison engine

### Phase 5: Service 3 - Financial Planner
- Implement RAG-based insights
- Implement recommendation engine
- Implement optimization algorithms

### Phase 6+: Enhancements
- Web UI integration
- Real-time collaboration
- Advanced analytics
- Mobile app

---

## Conclusion

Phase 2 establishes a solid foundation for the Finance Advisor Agent with:
- ✅ Enhanced LLM management with LangChain
- ✅ Multi-agent orchestration with LangGraph
- ✅ Robust state management
- ✅ Vector storage for RAG
- ✅ Conversation memory
- ✅ Extensible architecture

The system is now ready for service implementation in subsequent phases.

---

**Document Version**: 1.0  
**Last Updated**: 2025-12-28  
**Status**: Phase 2 Complete