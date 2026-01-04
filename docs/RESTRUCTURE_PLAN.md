# Repository Restructure Plan

## Executive Summary

This document provides a detailed plan to restructure the `finance_advisor_agent` repository to accommodate the three-service architecture outlined in PLAN.md with a modern React + TypeScript frontend:

**Backend Services:**
1. **Service 1: Spending Tracker** - Track, breakdown, and categorize spending
2. **Service 2: What-If Analyzer** - Model financial scenarios and projections
3. **Service 3: Financial Planner** - Provide RAG-based insights and recommendations

**Frontend Application:**
- React + TypeScript web application
- Bank statement upload interface
- Interactive chat for financial queries
- Dynamic data visualization with filters
- Financial goals and planning interface

## Current State Analysis

### Existing Structure
```
finance_advisor_agent/
├── agent/
│   ├── __init__.py
│   ├── agent_core.py              # Basic agent with MCP integration
│   ├── model_runner.py            # LocalLLM class for Ollama
│   ├── mcp_server.py              # MCP server setup
│   ├── config/
│   │   ├── bank_
│   │   └── granite4:tiny-h.yaml
│   ├── prompts/
│   │   └── granite4_tiny_h_templates.py
│   ├── tests/
│   │   └── tests.py
│   └── tools/
│       ├── __init__.py
│       └── bank_statement_standardizer.py
├── cli/
├── tools/
├── playground.py
├── requirements.txt
├── environment.yml
├── README.md
└── PLAN.md
```

### Existing Components to Preserve
- ✅ [`LocalLLM`](agent/model_runner.py:5) - Ollama integration
- ✅ [`standardize_column_names`](agent/tools/bank_statement_standardizer.py:10) - Bank statement parsing
- ✅ [`categorize_transactions`](agent/tools/bank_statement_standardizer.py:105) - Transaction categorization
- ✅ [`Agent`](agent/agent_core.py:7) - Basic agent structure
- ✅ Model configuration system
- ✅ Prompt template system

## Target Structure

### New Directory Layout
```
finance_advisor_agent/
├── README.md
├── PLAN.md
├── RESTRUCTURE_PLAN.md           # This document
├── requirements.txt
├── environment.yml
├── setup.py                       # NEW: Package setup
├── .gitignore
├── .env.example                   # NEW: Environment variables template
│
├── agent/
│   ├── __init__.py
│   │
│   ├── core/                      # NEW: Core orchestration layer
│   │   ├── __init__.py
│   │   ├── router.py              # Main router agent (LangGraph)
│   │   ├── state.py               # LangGraph state definitions
│   │   ├── workflow.py            # Workflow builder
│   │   └── base_agent.py          # Base agent class
│   │
│   ├── services/                  # NEW: Three main services
│   │   ├── __init__.py
│   │   │
│   │   ├── spending_tracker/      # Service 1
│   │   │   ├── __init__.py
│   │   │   ├── service.py         # Service orchestrator
│   │   │   ├── data_ingestion.py  # Data Ingestion Agent
│   │   │   ├── categorization.py  # Categorization Agent (migrate from tools/)
│   │   │   ├── analysis.py        # Analysis Agent
│   │   │   └── visualization.py   # Visualization Agent
│   │   │
│   │   ├── whatif_analyzer/       # Service 2
│   │   │   ├── __init__.py
│   │   │   ├── service.py         # Service orchestrator
│   │   │   ├── scenario_modeling.py    # Scenario Modeling Agent
│   │   │   ├── projection.py      # Financial Projection Agent
│   │   │   └── comparison.py      # Comparison Agent
│   │   │
│   │   └── financial_planner/     # Service 3
│   │       ├── __init__.py
│   │       ├── service.py         # Service orchestrator
│   │       ├── insights.py        # Insights Agent (RAG)
│   │       ├── recommendations.py # Recommendation Agent
│   │       └── optimization.py    # Optimization Agent
│   │
│   ├── models/                    # NEW: LLM management (migrate from model_runner.py)
│   │   ├── __init__.py
│   │   ├── llm_manager.py         # Enhanced LocalLLM with LangChain
│   │   └── embeddings.py          # Embedding models for RAG
│   │
│   ├── storage/                   # NEW: Data persistence
│   │   ├── __init__.py
│   │   ├── vector_store.py        # ChromaDB wrapper
│   │   ├── memory.py              # Conversation memory
│   │   └── cache.py               # Result caching
│   │
│   ├── tools/                     # REFACTORED: Utility tools
│   │   ├── __init__.py
│   │   ├── bank_parsers.py        # Multi-bank support (migrate from bank_statement_standardizer.py)
│   │   ├── categorizer.py         # Enhanced categorization logic
│   │   ├── analyzer.py            # Financial analysis utilities
│   │   ├── chart_generator.py     # Plotly visualizations
│   │   ├── scenario_calculator.py # What-if calculations
│   │   └── rag_retriever.py       # RAG retrieval logic
│   │
│   ├── config/                    # ENHANCED: Configuration
│   │   ├── __init__.py
│   │   ├── settings.py            # NEW: Global settings
│   │   ├── models/                # Model configs
│   │   │   ├── __init__.py
│   │   │   └── granite4_tiny_h.yaml
│   │   ├── categories.yaml        # NEW: Transaction categories
│   │   └── scenarios.yaml         # NEW: Scenario templates
│   │
│   ├── prompts/                   # ENHANCED: Prompt templates
│   │   ├── __init__.py
│   │   ├── base.py                # NEW: Base prompt templates
│   │   ├── categorization.py      # Categorization prompts
│   │   ├── analysis.py            # Analysis prompts
│   │   ├── scenarios.py           # Scenario prompts
│   │   └── recommendations.py     # Recommendation prompts
│   │
│   └── tests/                     # ENHANCED: Test suite
│       ├── __init__.py
│       ├── conftest.py            # NEW: Pytest fixtures
│       ├── test_services/         # NEW: Service tests
│       │   ├── __init__.py
│       │   ├── test_spending_tracker.py
│       │   ├── test_whatif_analyzer.py
│       │   └── test_financial_planner.py
│       ├── test_agents/           # NEW: Agent tests
│       │   ├── __init__.py
│       │   └── test_router.py
│       ├── test_tools/            # NEW: Tool tests
│       │   ├── __init__.py
│       │   └── test_bank_parsers.py
│       └── test_integration/      # NEW: Integration tests
│           ├── __init__.py
│           └── test_end_to_end.py
│
├── data/                          # NEW: Data storage
│   ├── .gitkeep
│   ├── raw/                       # Raw bank statements
│   │   └── .gitkeep
│   ├── processed/                 # Processed data
│   │   └── .gitkeep
│   ├── knowledge_base/            # Financial advice docs
│   │   ├── budgeting/
│   │   │   ├── 50_30_20_rule.md
│   │   │   ├── zero_based_budgeting.md
│   │   │   └── envelope_method.md
│   │   ├── savings/
│   │   │   ├── emergency_fund.md
│   │   │   └── savings_strategies.md
│   │   ├── debt_management/
│   │   │   ├── avalanche_method.md
│   │   │   └── snowball_method.md
│   │   └── category_tips/
│   │       ├── groceries.md
│   │       ├── dining.md
│   │       ├── transport.md
│   │       └── utilities.md
│   ├── scenarios/                 # Saved scenarios
│   │   └── .gitkeep
│   └── chroma_db/                 # Vector database
│       └── .gitkeep
│
├── cli/                           # ENHANCED: Command-line interface
│   ├── __init__.py
│   ├── main.py                    # Main CLI entry point
│   └── commands/                  # NEW: CLI commands
│       ├── __init__.py
│       ├── spending.py            # Spending tracker commands
│       ├── scenarios.py           # What-if analyzer commands
│       └── planning.py            # Financial planner commands
│
├── api/                           # NEW: Optional REST API
│   ├── __init__.py
│   ├── main.py                    # FastAPI app
│   ├── dependencies.py            # API dependencies
│   └── routes/
│       ├── __init__.py
│       ├── spending.py
│       ├── scenarios.py
│       └── planning.py
│
├── notebooks/                     # NEW: Jupyter notebooks
│   ├── demo_spending_tracker.ipynb
│   ├── demo_whatif_analyzer.ipynb
│   ├── demo_financial_planner.ipynb
│   └── playground.ipynb           # Migrate from playground.py
│
├── scripts/                       # NEW: Utility scripts
│   ├── restructure.py             # Automated restructuring script
│   ├── migrate_code.py            # Code migration utilities
│   ├── setup_knowledge_base.py   # Initialize knowledge base
│   └── init_vector_db.py         # Initialize ChromaDB
│
└── docs/                          # NEW: Documentation
    ├── INSTALLATION.md
    ├── USAGE.md
    ├── API_REFERENCE.md
    ├── EXAMPLES.md
    └── ARCHITECTURE.md
```

## Migration Strategy

### Phase 1: Preparation (Day 1)
**Goal**: Set up new structure without breaking existing code

**Tasks**:
1. Create new directory structure
2. Add placeholder `__init__.py` files
3. Create migration scripts
4. Update `.gitignore`
5. Create backup branch

**Scripts to Create**:
- `scripts/restructure.py` - Automated directory creation
- `scripts/migrate_code.py` - Code migration utilities

### Phase 2: Core Infrastructure (Days 2-3)
**Goal**: Migrate and enhance core components

**Migration Map**:
```python
# Old → New
agent/model_runner.py → agent/models/llm_manager.py
agent/agent_core.py → agent/core/base_agent.py
agent/mcp_server.py → [Keep for now, integrate later]
```

**New Components**:
- `agent/core/router.py` - LangGraph router agent
- `agent/core/state.py` - State definitions
- `agent/core/workflow.py` - Workflow builder
- `agent/storage/vector_store.py` - ChromaDB integration
- `agent/storage/memory.py` - Conversation memory

### Phase 3: Service 1 - Spending Tracker (Days 4-5)
**Goal**: Migrate existing functionality to Service 1

**Migration Map**:
```python
# Old → New
agent/tools/bank_statement_standardizer.py:standardize_column_names 
  → agent/tools/bank_parsers.py:BankStatementParser

agent/tools/bank_statement_standardizer.py:categorize_transactions
  → agent/services/spending_tracker/categorization.py:CategorizationAgent
```

**New Components**:
- `agent/services/spending_tracker/service.py`
- `agent/services/spending_tracker/data_ingestion.py`
- `agent/services/spending_tracker/analysis.py`
- `agent/services/spending_tracker/visualization.py`
- `agent/tools/chart_generator.py`

### Phase 4: Service 2 - What-If Analyzer (Days 6-7)
**Goal**: Implement new what-if scenario functionality

**New Components**:
- `agent/services/whatif_analyzer/service.py`
- `agent/services/whatif_analyzer/scenario_modeling.py`
- `agent/services/whatif_analyzer/projection.py`
- `agent/services/whatif_analyzer/comparison.py`
- `agent/tools/scenario_calculator.py`

### Phase 5: Service 3 - Financial Planner (Days 8-9)
**Goal**: Implement RAG-based planning service

**New Components**:
- `agent/services/financial_planner/service.py`
- `agent/services/financial_planner/insights.py`
- `agent/services/financial_planner/recommendations.py`
- `agent/services/financial_planner/optimization.py`
- `agent/tools/rag_retriever.py`
- `data/knowledge_base/` - Financial advice documents

### Phase 6: Frontend Development - Core (Days 10-12)
**Goal**: Build React + TypeScript frontend foundation

**Tasks**:
1. Initialize frontend with Vite + React + TypeScript
2. Set up Tailwind CSS and component library
3. Create layout components (Header, Sidebar, Footer)
4. Implement routing with React Router
5. Set up state management (Zustand)
6. Configure API client and services
7. Create common components (Button, Card, Modal, Loading)

**Deliverables**:
- Working frontend development environment
- Basic layout and navigation
- API integration layer
- Reusable component library

### Phase 7: Frontend Development - Features (Days 13-15)
**Goal**: Implement core UI features

**Tasks**:
1. **Upload Page**: File upload with drag-and-drop
2. **Chat Page**: Real-time chat interface with WebSocket
3. **Analytics Page**: Charts and filter panel
4. **Goals Page**: Goal management interface
5. Implement all API service integrations
6. Add loading states and error handling

**Deliverables**:
- Functional upload interface
- Working chat with backend
- Interactive data visualizations
- Goal creation and tracking UI

### Phase 8: Frontend Development - Polish (Days 16-17)
**Goal**: Enhance UX and add advanced features

**Tasks**:
1. Add responsive design for mobile
2. Implement dark mode
3. Add animations and transitions
4. Optimize performance
5. Add accessibility features
6. Create user onboarding flow

**Deliverables**:
- Mobile-responsive UI
- Polished user experience
- Accessibility compliance
- Performance optimizations

### Phase 9: CLI & Testing (Days 18-19)
**Goal**: Create CLI and comprehensive tests

**Backend Testing**:
- `agent/tests/test_services/` - Service tests
- `agent/tests/test_integration/` - Integration tests
- API endpoint tests

**Frontend Testing**:
- Component unit tests
- Page integration tests
- E2E tests with Playwright

**CLI**:
- `cli/main.py` - Enhanced CLI
- `cli/commands/` - Command modules

**Deliverables**:
- >80% test coverage (backend)
- >70% test coverage (frontend)
- Working CLI interface
- E2E test suite

### Phase 10: Documentation & Deployment (Days 20-21)
**Goal**: Complete documentation and deployment setup

**Tasks**:
1. Write comprehensive documentation
2. Create demo notebooks
3. Update README.md
4. Create Docker Compose setup
5. Add deployment guides
6. Create video tutorials
7. Remove deprecated files
8. Final testing

**Deliverables**:
- Complete documentation
- Docker deployment ready
- Demo materials
- Production-ready application

## Frontend Architecture

### Technology Stack

**Core Framework:**
- **React 18+**: UI framework
- **TypeScript**: Type-safe development
- **Vite**: Fast build tool and dev server

**UI & Styling:**
- **Tailwind CSS**: Utility-first CSS framework
- **shadcn/ui**: High-quality React components
- **Recharts**: Chart library for data visualization
- **Lucide React**: Icon library

**State Management:**
- **Zustand**: Lightweight state management
- **React Query**: Server state management & caching

**Routing:**
- **React Router v6**: Client-side routing

**API Communication:**
- **Axios**: HTTP client
- **Socket.io-client**: WebSocket for real-time chat

**Form Handling:**
- **React Hook Form**: Form state management
- **Zod**: Schema validation

**Testing:**
- **Vitest**: Unit testing
- **React Testing Library**: Component testing
- **Playwright**: E2E testing

### Page Structure & Features

#### 1. Dashboard Page (`/`)
**Purpose**: Overview of financial health

**Components:**
- Summary cards (total spending, top category, budget status)
- Recent transactions list
- Quick action buttons
- Spending trend mini-chart

**Features:**
- Real-time data updates
- Quick navigation to other pages
- At-a-glance financial metrics

#### 2. Upload Page (`/upload`)
**Purpose**: Bank statement upload interface

**Components:**
- `FileUpload`: Drag-and-drop file upload
- `UploadProgress`: Upload progress indicator
- `FileList`: List of uploaded files with status
- Format detection indicator

**Features:**
- Multi-file upload support
- Supported formats: CSV, Excel, PDF
- Auto-detection of bank format
- Upload history
- File validation and error handling
- Progress tracking with percentage

**API Endpoints:**
- `POST /api/upload` - Upload bank statement
- `GET /api/upload/history` - Get upload history
- `DELETE /api/upload/{id}` - Delete uploaded file

#### 3. Chat Page (`/chat`)
**Purpose**: Conversational interface for financial queries

**Components:**
- `ChatInterface`: Main chat container
- `MessageList`: Scrollable message history
- `MessageInput`: Text input with send button
- `MessageBubble`: Individual message display
- Typing indicator
- Suggested questions

**Features:**
- Real-time chat with WebSocket
- Message history persistence
- Context-aware responses
- Quick action buttons (e.g., "Show spending breakdown")
- File attachment support
- Export chat history
- Voice input (optional)

**API Endpoints:**
- `WS /api/chat/ws` - WebSocket connection
- `POST /api/chat/message` - Send message
- `GET /api/chat/history` - Get chat history
- `GET /api/chat/suggestions` - Get suggested questions

#### 4. Analytics Page (`/analytics`)
**Purpose**: Interactive data visualization with filters

**Components:**
- `FilterPanel`: Comprehensive filtering options
  - `DateRangeFilter`: Date range selector
  - `CategoryFilter`: Multi-select category filter
  - `AmountRangeFilter`: Min/max amount slider
  - `MerchantFilter`: Merchant search/filter
- `SpendingPieChart`: Category breakdown
- `TrendLineChart`: Spending over time
- `CategoryBarChart`: Category comparison
- `HeatmapChart`: Spending patterns by day/time
- Data table with sorting and pagination

**Features:**
- Real-time chart updates based on filters
- Export charts as PNG/SVG
- Export filtered data as CSV
- Multiple chart types toggle
- Drill-down capabilities
- Comparison mode (e.g., month-over-month)
- Custom date ranges
- Save filter presets

**API Endpoints:**
- `GET /api/analytics/spending` - Get spending data
- `GET /api/analytics/categories` - Get category breakdown
- `GET /api/analytics/trends` - Get trend data
- `POST /api/analytics/export` - Export data

#### 5. Goals Page (`/goals`)
**Purpose**: Financial goal setting and planning

**Components:**
- `GoalList`: List of all goals
- `GoalCard`: Individual goal display with progress
- `GoalForm`: Create/edit goal form
- `GoalProgress`: Visual progress indicator
- Goal chat interface for refinement
- Milestone tracker

**Features:**
- Create multiple financial goals
- Goal types: Savings, Debt Payoff, Budget Target
- Progress tracking with visual indicators
- AI-powered goal refinement chat
- Milestone notifications
- Goal recommendations based on spending
- Timeline projections
- What-if scenario integration

**API Endpoints:**
- `GET /api/goals` - Get all goals
- `POST /api/goals` - Create new goal
- `PUT /api/goals/{id}` - Update goal
- `DELETE /api/goals/{id}` - Delete goal
- `POST /api/goals/{id}/chat` - Chat about specific goal
- `GET /api/goals/{id}/progress` - Get goal progress

#### 6. Scenarios Page (`/scenarios`)
**Purpose**: What-if scenario analysis

**Components:**
- Scenario builder form
- Scenario comparison table
- Projection charts
- Sensitivity analysis visualizations
- Scenario templates

**Features:**
- Create custom scenarios
- Compare multiple scenarios side-by-side
- Timeline projections
- Impact analysis
- Save and share scenarios
- Template library

**API Endpoints:**
- `GET /api/scenarios` - Get all scenarios
- `POST /api/scenarios` - Create scenario
- `POST /api/scenarios/compare` - Compare scenarios
- `GET /api/scenarios/templates` - Get templates

#### 7. Settings Page (`/settings`)
**Purpose**: User preferences and configuration

**Components:**
- Profile settings
- Category customization
- Budget configuration
- Notification preferences
- Data export/import
- Theme selection

### State Management Architecture

**Store Structure (Zustand):**

```typescript
// chatStore.ts
interface ChatState {
  messages: Message[];
  isTyping: boolean;
  addMessage: (message: Message) => void;
  setTyping: (isTyping: boolean) => void;
  clearMessages: () => void;
}

// dataStore.ts
interface DataState {
  transactions: Transaction[];
  categories: Category[];
  uploadedFiles: UploadedFile[];
  setTransactions: (transactions: Transaction[]) => void;
  addUploadedFile: (file: UploadedFile) => void;
}

// filterStore.ts
interface FilterState {
  dateRange: DateRange;
  selectedCategories: string[];
  amountRange: [number, number];
  setDateRange: (range: DateRange) => void;
  setCategories: (categories: string[]) => void;
  resetFilters: () => void;
}

// goalsStore.ts
interface GoalsState {
  goals: Goal[];
  activeGoal: Goal | null;
  addGoal: (goal: Goal) => void;
  updateGoal: (id: string, updates: Partial<Goal>) => void;
  deleteGoal: (id: string) => void;
  setActiveGoal: (goal: Goal | null) => void;
}
```

### TypeScript Type Definitions

```typescript
// types/transaction.ts
export interface Transaction {
  id: string;
  date: string;
  description: string;
  amount: number;
  currency: string;
  category: string;
  merchant?: string;
  account?: string;
  balance?: number;
  metadata?: Record<string, any>;
}

// types/chat.ts
export interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: string;
  attachments?: Attachment[];
}

export interface ChatSession {
  id: string;
  messages: Message[];
  createdAt: string;
  updatedAt: string;
}

// types/goal.ts
export interface Goal {
  id: string;
  name: string;
  type: 'savings' | 'debt' | 'budget';
  targetAmount: number;
  currentAmount: number;
  deadline: string;
  status: 'active' | 'completed' | 'paused';
  milestones: Milestone[];
  createdAt: string;
}

export interface Milestone {
  id: string;
  name: string;
  targetAmount: number;
  targetDate: string;
  completed: boolean;
}

// types/api.ts
export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
  message?: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  pageSize: number;
  hasMore: boolean;
}
```

### API Service Layer

```typescript
// services/api.ts
import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// services/uploadService.ts
export const uploadService = {
  uploadFile: async (file: File): Promise<UploadResponse> => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await apiClient.post('/api/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data;
  },
  
  getUploadHistory: async (): Promise<UploadedFile[]> => {
    const response = await apiClient.get('/api/upload/history');
    return response.data;
  },
};

// services/chatService.ts
export const chatService = {
  sendMessage: async (message: string): Promise<Message> => {
    const response = await apiClient.post('/api/chat/message', { message });
    return response.data;
  },
  
  getChatHistory: async (): Promise<ChatSession> => {
    const response = await apiClient.get('/api/chat/history');
    return response.data;
  },
};
```

### Custom React Hooks

```typescript
// hooks/useChat.ts
export const useChat = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isConnected, setIsConnected] = useState(false);
  const socketRef = useRef<Socket | null>(null);

  useEffect(() => {
    // WebSocket connection logic
    socketRef.current = io(WS_URL);
    
    socketRef.current.on('connect', () => setIsConnected(true));
    socketRef.current.on('message', (msg: Message) => {
      setMessages(prev => [...prev, msg]);
    });
    
    return () => {
      socketRef.current?.disconnect();
    };
  }, []);

  const sendMessage = useCallback((content: string) => {
    socketRef.current?.emit('message', { content });

## Backend API Enhancements

### FastAPI Application Structure

```python
# api/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import upload, chat, spending, scenarios, planning, health
from api.websocket import websocket_endpoint

app = FastAPI(
    title="Finance Advisor API",
    description="AI-powered personal finance advisor backend",
    version="1.0.0"
)

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api/health", tags=["health"])
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(spending.router, prefix="/api/spending", tags=["spending"])
app.include_router(scenarios.router, prefix="/api/scenarios", tags=["scenarios"])
app.include_router(planning.router, prefix="/api/planning", tags=["planning"])

# WebSocket endpoint
app.add_websocket_route("/api/chat/ws", websocket_endpoint)
```

### API Route Implementations

#### Upload Routes (`api/routes/upload.py`)
```python
from fastapi import APIRouter, UploadFile, File, HTTPException
from agent.services.spending_tracker.data_ingestion import DataIngestionAgent

router = APIRouter()

@router.post("/")
async def upload_bank_statement(file: UploadFile = File(...)):
    """Upload and process bank statement"""
    try:
        # Validate file type
        if not file.filename.endswith(('.csv', '.xlsx', '.pdf')):
            raise HTTPException(400, "Unsupported file format")
        
        # Process file
        agent = DataIngestionAgent()
        result = await agent.process_file(file)
        
        return {
            "success": True,
            "file_id": result.file_id,
            "transactions_count": result.transactions_count,
            "bank_format": result.detected_format
        }
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get("/history")
async def get_upload_history():
    """Get upload history"""
    # Implementation
    pass

@router.delete("/{file_id}")
async def delete_upload(file_id: str):
    """Delete uploaded file"""
    # Implementation
    pass
```

#### Chat Routes (`api/routes/chat.py`)
```python
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from agent.core.router import RouterAgent

router = APIRouter()

@router.post("/message")
async def send_message(message: str):
    """Send chat message (HTTP fallback)"""
    router_agent = RouterAgent()
    response = await router_agent.process(message)
    return {"response": response}

@router.get("/history")
async def get_chat_history(session_id: str = None):
    """Get chat history"""
    # Implementation
    pass

@router.get("/suggestions")
async def get_suggestions():
    """Get suggested questions"""
    return {
        "suggestions": [
            "Show me my spending breakdown for last month",
            "What are my top 5 spending categories?",
            "How much did I spend on dining out?",
            "Create a savings goal for $10,000"
        ]
    }
```

#### WebSocket Implementation (`api/websocket.py`)
```python
from fastapi import WebSocket, WebSocketDisconnect
from agent.core.router import RouterAgent
import json

class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

manager = ConnectionManager()

async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    router_agent = RouterAgent()
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            # Process with agent
            response = await router_agent.process(message_data["content"])
            
            # Send response
            await manager.send_message(
                json.dumps({
                    "role": "assistant",
                    "content": response,
                    "timestamp": datetime.now().isoformat()
                }),
                websocket
            )
    except WebSocketDisconnect:
        manager.disconnect(websocket)
```

#### Analytics Routes (`api/routes/spending.py`)
```python
from fastapi import APIRouter, Query
from datetime import datetime
from agent.services.spending_tracker.analysis import AnalysisAgent

router = APIRouter()

@router.get("/spending")
async def get_spending_data(
    start_date: datetime = Query(...),
    end_date: datetime = Query(...),
    categories: list[str] = Query(None)
):
    """Get spending data with filters"""
    agent = AnalysisAgent()
    data = await agent.get_spending_data(start_date, end_date, categories)
    return data

@router.get("/categories")
async def get_category_breakdown(
    start_date: datetime = Query(...),
    end_date: datetime = Query(...)
):
    """Get category breakdown"""
    agent = AnalysisAgent()
    breakdown = await agent.get_category_breakdown(start_date, end_date)
    return breakdown

@router.get("/trends")
async def get_trends(period: str = "monthly"):
    """Get spending trends"""
    agent = AnalysisAgent()
    trends = await agent.get_trends(period)
    return trends

@router.post("/export")
async def export_data(format: str = "csv"):
    """Export filtered data"""
    # Implementation
    pass
```

#### Goals Routes (`api/routes/planning.py`)
```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from agent.services.financial_planner.recommendations import RecommendationAgent

router = APIRouter()

class GoalCreate(BaseModel):
    name: str
    type: str
    target_amount: float
    deadline: str

@router.get("/goals")
async def get_goals():
    """Get all financial goals"""
    # Implementation
    pass

@router.post("/goals")
async def create_goal(goal: GoalCreate):
    """Create new financial goal"""
    # Implementation
    pass

@router.put("/goals/{goal_id}")
async def update_goal(goal_id: str, updates: dict):
    """Update goal"""
    # Implementation
    pass

@router.delete("/goals/{goal_id}")
async def delete_goal(goal_id: str):
    """Delete goal"""
    # Implementation
    pass

@router.post("/goals/{goal_id}/chat")
async def chat_about_goal(goal_id: str, message: str):
    """Chat about specific goal for refinement"""
    agent = RecommendationAgent()
    response = await agent.refine_goal(goal_id, message)
    return {"response": response}

@router.get("/goals/{goal_id}/progress")
async def get_goal_progress(goal_id: str):
    """Get goal progress"""
    # Implementation
    pass
```

  }, []);

  return { messages, isConnected, sendMessage };
};

// hooks/useFilters.ts
export const useFilters = () => {
  const { dateRange, selectedCategories, amountRange } = useFilterStore();
  
  const applyFilters = useCallback((transactions: Transaction[]) => {
    return transactions.filter(t => {
      const dateMatch = isWithinDateRange(t.date, dateRange);
      const categoryMatch = selectedCategories.length === 0 || 
                           selectedCategories.includes(t.category);
      const amountMatch = t.amount >= amountRange[0] && 
                         t.amount <= amountRange[1];
      return dateMatch && categoryMatch && amountMatch;
    });
  }, [dateRange, selectedCategories, amountRange]);

  return { applyFilters };
};
```

## Code Migration Details

### 1. LocalLLM → LLMManager

**Old Code** ([`agent/model_runner.py`](agent/model_runner.py:5)):
```python
class LocalLLM:
    def __init__(self, model_config_name: str):
        # Load YAML config
        # Initialize Ollama client
    
    def generate(self, prompt_template: str) -> str:
        # Generate text
```

**New Code** (`agent/models/llm_manager.py`):
```python
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate

class LLMManager:
    def __init__(self, model_config_name: str):
        # Load YAML config (preserve existing logic)
        # Initialize LangChain Ollama wrapper
        self.llm = Ollama(model=self.model_config["model"])
    
    def generate(self, prompt_template: str, **kwargs) -> str:
        # Enhanced generation with LangChain
        
    def get_chain(self, prompt_template: PromptTemplate):
        # Return LangChain chain for complex workflows
```

### 2. Bank Statement Standardizer → Bank Parsers

**Old Code** ([`agent/tools/bank_statement_standardizer.py`](agent/tools/bank_statement_standardizer.py:10)):
```python
def standardize_column_names(df: pd.DataFrame, use_llm: bool = False) -> pd.DataFrame:
    # Standardize columns
```

**New Code** (`agent/tools/bank_parsers.py`):
```python
class BankStatementParser:
    def __init__(self, llm_manager: LLMManager):
        self.llm = llm_manager
        self.bank_formats = self._load_bank_formats()
    
    def detect_format(self, df: pd.DataFrame) -> str:
        # Auto-detect bank format
    
    def standardize_columns(self, df: pd.DataFrame, bank_format: str = None) -> pd.DataFrame:
        # Enhanced standardization with auto-detection
        # Preserve existing logic, add multi-bank support
```

### 3. Agent → Base Agent + Router

**Old Code** ([`agent/agent_core.py`](agent/agent_core.py:7)):
```python
class Agent:
    def __init__(self, llm: LocalLLM):
        self.llm = llm
    
    async def process(self, user_input: str) -> str:
        # Simple processing
```

**New Code** (`agent/core/base_agent.py` + `agent/core/router.py`):
```python
# base_agent.py
class BaseAgent:
    def __init__(self, llm_manager: LLMManager):
        self.llm = llm_manager
    
    async def process(self, state: dict) -> dict:
        # Base processing logic

# router.py
from langgraph.graph import StateGraph

class RouterAgent(BaseAgent):
    def __init__(self, llm_manager: LLMManager):
        super().__init__(llm_manager)
        self.services = self._initialize_services()
        self.workflow = self._build_workflow()
    
    def route_request(self, user_input: str) -> str:
        # Determine which service to use
    
    async def process(self, user_input: str) -> str:
        # Route to appropriate service
```

## Configuration Updates

### New Files to Create

#### 1. `agent/config/settings.py`
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # LLM Settings
    default_model: str = "granite3-dense:2b"
    ollama_base_url: str = "http://localhost:11434"
    
    # Vector DB Settings
    chroma_persist_directory: str = "data/chroma_db"
    embedding_model: str = "nomic-embed-text"
    
    # Service Settings
    max_transactions_per_analysis: int = 10000
    default_currency: str = "USD"
    
    class Config:
        env_file = ".env"
```

#### 2. `agent/config/categories.yaml`
```yaml
categories:
  - name: "Groceries"
    keywords: ["supermarket", "grocery", "tesco", "sainsbury", "asda"]
    emoji: "🛒"
  
  - name: "Dining"
    keywords: ["restaurant", "cafe", "takeaway", "deliveroo", "uber eats"]
    emoji: "🍽️"
  
  - name: "Transport"
    keywords: ["uber", "taxi", "train", "bus", "petrol", "fuel"]
    emoji: "🚗"
  
  # ... more categories
```

#### 3. `agent/config/scenarios.yaml`
```yaml
scenario_templates:
  savings_goal:
    name: "Savings Goal"
    parameters:
      - target_amount
      - current_savings
      - monthly_contribution
      - annual_return
    
  debt_payoff:
    name: "Debt Payoff"
    parameters:
      - principal
      - annual_rate
      - monthly_payment
      - strategy  # avalanche or snowball
```

## Dependency Updates

### New Dependencies to Add

**requirements.txt additions**:
```txt
# Existing
pandas>=2.0.0
ollama>=0.1.0
pyyaml>=6.0


## Docker Configuration

### Docker Compose Setup

**`docker-compose.yml`:**
```yaml
version: '3.8'

services:
  backend:
    build:
      context: .
      dockerfile: Dockerfile.backend
    ports:
      - "8000:8000"
    environment:
      - OLLAMA_BASE_URL=http://ollama:11434
      - CHROMA_PERSIST_DIRECTORY=/app/data/chroma_db
    volumes:
      - ./data:/app/data
      - ./agent:/app/agent
    depends_on:
      - ollama
    networks:
      - finance-network

  frontend:
    build:
      context: ./frontend
      dockerfile: ../Dockerfile.frontend
    ports:
      - "5173:5173"
    environment:
      - VITE_API_BASE_URL=http://localhost:8000
    volumes:
      - ./frontend/src:/app/src
    depends_on:
      - backend
    networks:
      - finance-network

  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama-data:/root/.ollama
    networks:
      - finance-network

volumes:
  ollama-data:

networks:
  finance-network:
    driver: bridge
```

### Backend Dockerfile

**`Dockerfile.backend`:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY agent/ ./agent/
COPY api/ ./api/
COPY cli/ ./cli/
COPY data/ ./data/

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
```

### Frontend Dockerfile

**`Dockerfile.frontend`:**
```dockerfile
FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci

# Copy source code
COPY . .

# Expose port
EXPOSE 5173

# Run development server
CMD ["npm", "run", "dev", "--", "--host"]
```

### Environment Variables

**`.env.example`:**
```env
# Backend
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_MODEL=granite3-dense:2b
CHROMA_PERSIST_DIRECTORY=data/chroma_db
EMBEDDING_MODEL=nomic-embed-text
MAX_TRANSACTIONS_PER_ANALYSIS=10000
DEFAULT_CURRENCY=USD

# API
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:5173

# Frontend
VITE_API_BASE_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
```

**`frontend/.env.example`:**
```env
VITE_API_BASE_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
VITE_APP_NAME=Finance Advisor
VITE_MAX_FILE_SIZE=10485760
```

## Dependency Updates

### Backend Dependencies

**requirements.txt additions**:
```txt
# Existing
pandas>=2.0.0
ollama>=0.1.0
pyyaml>=6.0


# NEW: LangChain & LangGraph
langchain>=0.1.0
langchain-community>=0.0.20
langgraph>=0.0.20
langsmith>=0.0.77

# NEW: Vector DB
chromadb>=0.4.0

# NEW: Visualization
plotly>=5.18.0
kaleido>=0.2.1

# NEW: CLI
typer>=0.9.0
rich>=13.7.0

# NEW: API (optional)
fastapi>=0.109.0
uvicorn>=0.27.0
pydantic>=2.5.0
pydantic-settings>=2.1.0

# NEW: Testing

### Frontend Dependencies

**`frontend/package.json`:**
```json
{
  "name": "finance-advisor-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext ts,tsx --report-unused-disable-directives --max-warnings 0",
    "test": "vitest",
    "test:ui": "vitest --ui",
    "test:coverage": "vitest --coverage"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.21.0",
    "axios": "^1.6.0",
    "socket.io-client": "^4.6.0",
    "zustand": "^4.4.7",
    "@tanstack/react-query": "^5.17.0",
    "react-hook-form": "^7.49.0",
    "zod": "^3.22.4",
    "@hookform/resolvers": "^3.3.3",
    "recharts": "^2.10.0",
    "lucide-react": "^0.303.0",
    "date-fns": "^3.0.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.2.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.43",
    "@types/react-dom": "^18.2.17",
    "@typescript-eslint/eslint-plugin": "^6.14.0",
    "@typescript-eslint/parser": "^6.14.0",
    "@vitejs/plugin-react": "^4.2.1",
    "typescript": "^5.2.2",
    "vite": "^5.0.8",
    "vitest": "^1.1.0",
    "@vitest/ui": "^1.1.0",
    "@testing-library/react": "^14.1.2",
    "@testing-library/jest-dom": "^6.1.5",
    "@testing-library/user-event": "^14.5.1",
    "eslint": "^8.55.0",
    "eslint-plugin-react-hooks": "^4.6.0",
    "eslint-plugin-react-refresh": "^0.4.5",
    "autoprefixer": "^10.4.16",
    "postcss": "^8.4.32",
    "tailwindcss": "^3.4.0",
    "prettier": "^3.1.1"
  }
}
```

pytest>=7.4.0
pytest-asyncio>=0.21.0
pytest-cov>=4.1.0
```

## Testing Strategy

### Test Structure
```
agent/tests/
├── conftest.py                    # Shared fixtures
├── test_services/
│   ├── test_spending_tracker.py   # Service 1 tests
│   ├── test_whatif_analyzer.py    # Service 2 tests
│   └── test_financial_planner.py  # Service 3 tests
├── test_agents/
│   └── test_router.py             # Router agent tests
├── test_tools/
│   └── test_bank_parsers.py       # Tool tests
└── test_integration/
    └── test_end_to_end.py         # Full workflow tests
```

### Test Coverage Goals
- **Unit Tests**: >80% coverage for all modules
- **Integration Tests**: All three services end-to-end
- **Performance Tests**: Response time <3s for simple queries

## Implementation Scripts

### Script 1: `scripts/restructure.py`
**Purpose**: Automate directory creation

```python
#!/usr/bin/env python3
"""
Automated repository restructuring script.
Creates new directory structure while preserving existing code.
"""

import os
from pathlib import Path

def create_directory_structure():
    """Create new directory structure."""
    directories = [
        # Core
        "agent/core",
        "agent/services/spending_tracker",
        "agent/services/whatif_analyzer",
        "agent/services/financial_planner",
        "agent/models",
        "agent/storage",
        
        # Config
        "agent/config/models",
        
        # Tests
        "agent/tests/test_services",
        "agent/tests/test_agents",
        "agent/tests/test_tools",
        "agent/tests/test_integration",
        
        # Data
        "data/raw",
        "data/processed",
        "data/knowledge_base/budgeting",
        "data/knowledge_base/savings",
        "data/knowledge_base/debt_management",
        "data/knowledge_base/category_tips",
        "data/scenarios",
        "data/chroma_db",
        
        # CLI
        "cli/commands",
        
        # API
        "api/routes",
        
        # Notebooks
        "notebooks",
        
        # Scripts
        "scripts",
        
        # Docs
        "docs",
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        # Create __init__.py for Python packages
        if directory.startswith("agent") or directory.startswith("cli") or directory.startswith("api"):
            init_file = Path(directory) / "__init__.py"
            if not init_file.exists():
                init_file.touch()
        
        # Create .gitkeep for data directories
        if directory.startswith("data"):
            gitkeep = Path(directory) / ".gitkeep"
            if not gitkeep.exists():
                gitkeep.touch()
    
    print("✅ Directory structure created successfully!")

if __name__ == "__main__":
    create_directory_structure()
```

### Script 2: `scripts/migrate_code.py`
**Purpose**: Migrate existing code to new structure

```python
#!/usr/bin/env python3
"""
Code migration script.
Moves and refactors existing code to new structure.
"""

import shutil
from pathlib import Path

def migrate_model_runner():
    """Migrate model_runner.py to models/llm_manager.py"""
    print("Migrating LocalLLM to LLMManager...")
    # Copy and refactor logic here
    
def migrate_bank_standardizer():
    """Migrate bank_statement_standardizer.py to tools/bank_parsers.py"""
    print("Migrating bank statement standardizer...")
    # Copy and refactor logic here

def migrate_agent_core():
    """Migrate agent_core.py to core/base_agent.py"""
    print("Migrating agent core...")
    # Copy and refactor logic here

def migrate_all():
    """Run all migrations"""
    migrations = [
        migrate_model_runner,
        migrate_bank_standardizer,
        migrate_agent_core,
    ]
    
    for migration in migrations:
        try:
            migration()
            print(f"✅ {migration.__name__} completed")
        except Exception as e:
            print(f"❌ {migration.__name__} failed: {e}")

if __name__ == "__main__":
    migrate_all()
```

### Script 3: `scripts/setup_knowledge_base.py`
**Purpose**: Initialize financial knowledge base

```python
#!/usr/bin/env python3
"""
Initialize financial knowledge base with sample documents.
"""

from pathlib import Path

KNOWLEDGE_BASE_CONTENT = {
    "budgeting/50_30_20_rule.md": """# The 50/30/20 Budgeting Rule

## Overview
The 50/30/20 rule is a simple budgeting framework that divides your after-tax income into three categories:

- **50% Needs**: Essential expenses (housing, food, utilities, transportation)
- **30% Wants**: Discretionary spending (dining out, entertainment, hobbies)
- **20% Savings**: Savings, investments, and debt repayment

## How to Apply
1. Calculate your after-tax monthly income
2. Allocate 50% to needs
3. Allocate 30% to wants
4. Allocate 20% to savings and debt repayment

## Benefits
- Simple to understand and implement
- Flexible framework
- Encourages savings
- Balances present enjoyment with future security
""",
    
    "savings/emergency_fund.md": """# Emergency Fund Guide

## What is an Emergency Fund?
An emergency fund is a savings account specifically for unexpected expenses or financial emergencies.

## How Much to Save
- **Minimum**: 3 months of essential expenses
- **Recommended**: 6 months of essential expenses
- **Ideal**: 9-12 months for self-employed or single-income households

## Where to Keep It
- High-yield savings account
- Money market account
- Easily accessible, low-risk accounts

## When to Use It
- Job loss
- Medical emergencies
- Major home or car repairs
- Unexpected travel for family emergencies
""",
    
    "category_tips/groceries.md": """# Grocery Savings Tips

## Planning
- Create a weekly meal plan
- Make a shopping list and stick to it
- Check what you already have before shopping

## Shopping Strategies
- Buy store brands
- Use coupons and loyalty programs
- Shop seasonal produce
- Buy in bulk for non-perishables
- Avoid shopping when hungry

## Storage & Waste Reduction
- Properly store produce to extend freshness
- Freeze items before they spoil
- Use leftovers creatively
- Practice FIFO (First In, First Out)

## Potential Savings
Following these tips can reduce grocery spending by 20-30%.
""",
}

def create_knowledge_base():
    """Create knowledge base files."""
    base_path = Path("data/knowledge_base")
    
    for file_path, content in KNOWLEDGE_BASE_CONTENT.items():
        full_path = base_path / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        full_path.write_text(content)
        print(f"✅ Created {file_path}")
    
    print(f"\n✅ Knowledge base initialized with {len(KNOWLEDGE_BASE_CONTENT)} documents")

if __name__ == "__main__":
    create_knowledge_base()
```

### Script 4: `scripts/init_vector_db.py`
**Purpose**: Initialize ChromaDB vector store

```python
#!/usr/bin/env python3
"""

### Script 5: `scripts/init_frontend.py`
**Purpose**: Initialize React + TypeScript frontend

```python
#!/usr/bin/env python3
"""
Initialize React + TypeScript frontend with Vite.
"""

import subprocess
import os
from pathlib import Path
import json

def init_frontend():
    """Initialize frontend application."""
    print("🚀 Initializing React + TypeScript frontend...")
    
    # Create frontend directory
    frontend_dir = Path("frontend")
    frontend_dir.mkdir(exist_ok=True)
    
    # Initialize Vite project
    print("📦 Creating Vite project...")
    subprocess.run([
        "npm", "create", "vite@latest", "frontend",
        "--", "--template", "react-ts"
    ], check=True)
    
    # Navigate to frontend directory
    os.chdir("frontend")
    
    # Install dependencies
    print("📦 Installing dependencies...")
    dependencies = [
        "react-router-dom",
        "axios",
        "socket.io-client",
        "zustand",
        "@tanstack/react-query",
        "react-hook-form",
        "zod",
        "@hookform/resolvers",
        "recharts",
        "lucide-react",
        "date-fns",
        "clsx",
        "tailwind-merge"
    ]
    
    subprocess.run(["npm", "install"] + dependencies, check=True)
    
    # Install dev dependencies
    print("📦 Installing dev dependencies...")
    dev_dependencies = [
        "@testing-library/react",
        "@testing-library/jest-dom",
        "@testing-library/user-event",
        "vitest",
        "@vitest/ui",
        "autoprefixer",
        "postcss",
        "tailwindcss",
        "prettier"
    ]
    
    subprocess.run(["npm", "install", "--save-dev"] + dev_dependencies, check=True)
    
    # Initialize Tailwind CSS
    print("🎨 Initializing Tailwind CSS...")
    subprocess.run(["npx", "tailwindcss", "init", "-p"], check=True)
    
    # Create directory structure
    print("📁 Creating directory structure...")
    directories = [
        "src/components/layout",
        "src/components/upload",
        "src/components/chat",
        "src/components/charts",
        "src/components/filters",
        "src/components/goals",
        "src/components/common",
        "src/pages",
        "src/services",
        "src/hooks",
        "src/store",
        "src/types",
        "src/utils",
        "src/styles",
        "tests/components",
        "tests/pages",
        "tests/utils"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    # Create .env.example
    print("⚙️ Creating .env.example...")
    env_content = """VITE_API_BASE_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
VITE_APP_NAME=Finance Advisor
VITE_MAX_FILE_SIZE=10485760
"""
    Path(".env.example").write_text(env_content)
    
    # Update vite.config.ts
    print("⚙️ Updating Vite configuration...")
    vite_config = """import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  server: {
    port: 5173,
    host: true,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
"""
    Path("vite.config.ts").write_text(vite_config)
    
    # Update tsconfig.json
    print("⚙️ Updating TypeScript configuration...")
    with open("tsconfig.json", "r") as f:
        tsconfig = json.load(f)
    
    tsconfig["compilerOptions"]["paths"] = {
        "@/*": ["./src/*"]
    }
    
    with open("tsconfig.json", "w") as f:
        json.dump(tsconfig, f, indent=2)
    
    # Create tailwind.config.js
    print("⚙️ Configuring Tailwind CSS...")
    tailwind_config = """/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
"""
    Path("tailwind.config.js").write_text(tailwind_config)
    
    # Create global CSS with Tailwind directives
    print("🎨 Creating global styles...")
    global_css = """@tailwind base;
@tailwind components;
@tailwind utilities;

:root {
  --primary: #3b82f6;
  --secondary: #8b5cf6;
  --success: #10b981;
  --warning: #f59e0b;
  --error: #ef4444;
  --background: #ffffff;
  --foreground: #0f172a;
}

body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',
    'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue',
    sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}
"""
    Path("src/styles/globals.css").write_text(global_css)
    
    print("✅ Frontend initialization complete!")
    print("\n📝 Next steps:")
    print("1. cd frontend")
    print("2. cp .env.example .env")
    print("3. npm run dev")

if __name__ == "__main__":
    init_frontend()
```

Initialize ChromaDB vector store and populate with knowledge base.
"""

import chromadb
from pathlib import Path

def init_vector_db():
    """Initialize ChromaDB and populate with knowledge base."""
    # Create ChromaDB client
    client = chromadb.PersistentClient(path="data/chroma_db")
    
    # Create collection
    collection = client.get_or_create_collection(
        name="financial_knowledge",
        metadata={"description": "Financial advice and tips"}
    )
    
    # Load knowledge base documents
    kb_path = Path("data/knowledge_base")
    documents = []
    metadatas = []
    ids = []
    
    for md_file in kb_path.rglob("*.md"):
        content = md_file.read_text()
        documents.append(content)
        metadatas.append({
            "source": str(md_file.relative_to(kb_path)),
            "category": md_file.parent.name
        })
        ids.append(str(md_file.relative_to(kb_path)))
    
    # Add to collection
    if documents:
        collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )
        print(f"✅ Added {len(documents)} documents to vector store")
    else:
        print("⚠️ No documents found in knowledge base")

if __name__ == "__main__":
    init_vector_db()
```

## Risk Mitigation

### Backup Strategy
1. Create backup branch: `git checkout -b backup-pre-restructure`
2. Tag current state: `git tag v0.1.0-pre-restructure`
3. Keep old files until migration verified

### Rollback Plan
If issues arise:
1. `git checkout backup-pre-restructure`
2. Review migration logs
3. Fix issues incrementally
4. Re-attempt migration

### Testing Checkpoints
After each phase:
1. Run existing tests
2. Verify imports work
3. Test basic functionality
4. Document any issues

## Success Criteria

### Phase Completion Checklist
- [ ] All directories created
- [ ] All `__init__.py` files in place
- [ ] Core components migrated
- [ ] Service 1 functional
- [ ] Service 2 functional
- [ ] Service 3 functional
- [ ] CLI working
- [ ] Tests passing (>80% coverage)
- [ ] Documentation complete
- [ ] Old files removed/archived

### Verification Steps
1. Import all new modules successfully
2. Run full test suite
3. Execute CLI commands
4. Test each service independently
5. Test integrated workflow
6. Review code quality (linting, type hints)

## Timeline Summary

| Phase | Duration | Key Deliverables |
|-------|----------|------------------|
| 1. Preparation | 1 day | Directory structure, scripts |
| 2. Core Infrastructure | 2 days | LLMManager, Router, Storage |
| 3. Service 1 | 2 days | Spending Tracker complete |
| 4. Service 2 | 2 days | What-If Analyzer complete |
| 5. Service 3 | 2 days | Financial Planner complete |
| 6. CLI & Testing | 2 days | CLI, comprehensive tests |
| 7. Documentation | 1 day | Docs, notebooks, cleanup |
| **Total** | **12 days** | Fully restructured repository |

## Next Steps

1. **Review this plan** with stakeholders
2. **Create backup branch** before starting
3. **Run `scripts/restructure.py`** to create directory structure
4. **Begin Phase 1** migration
5. **Test incrementally** after each phase
6. **Update documentation** as you go

## Appendix: File-by-File Migration Map

### Existing Files → New Locations

| Old Path | New Path | Action | Notes |
|----------|----------|--------|-------|
| `agent/model_runner.py` | `agent/models/llm_manager.py` | Migrate & Enhance | Add LangChain integration |
| `agent/agent_core.py` | `agent/core/base_agent.py` | Migrate & Refactor | Split into base + router |
| `agent/tools/bank_statement_standardizer.py` | `agent/tools/bank_parsers.py` | Migrate & Enhance | Add multi-bank support |
| `agent/mcp_server.py` | Keep temporarily | Review | Integrate into services later |
| `agent/config/granite4:tiny-h.yaml` | `agent/config/models/granite4_tiny_h.yaml` | Move | Rename file |
| `agent/prompts/granite4_tiny_h_templates.py` | `agent/prompts/categorization.py` | Migrate & Split | Split into multiple prompt files |
| `agent/tests/tests.py` | `agent/tests/test_tools/test_bank_parsers.py` | Migrate & Expand | Create comprehensive test suite |
| `playground.py` | `notebooks/playground.ipynb` | Convert | Convert to Jupyter notebook |

### New Files to Create (Priority Order)

**High Priority** (Phase 1-2):
1. `agent/core/router.py`
2. `agent/core/state.py`
3. `agent/core/workflow.py`
4. `agent/models/llm_manager.py`
5. `agent/storage/vector_store.py`
6. `agent/storage/memory.py`
7. `agent/config/settings.py`

**Medium Priority** (Phase 3-5):
8. `agent/services/spending_tracker/service.py`
9. `agent/services/whatif_analyzer/service.py`
10. `agent/services/financial_planner/service.py`
11. `agent/tools/chart_generator.py`
12. `agent/tools/scenario_calculator.py`
13. `agent/tools/rag_retriever.py`

**Lower Priority** (Phase 6-10):
14. `cli/main.py`
15. `api/main.py`
16. Frontend application (entire `frontend/` directory)
17. Documentation files
18. Demo notebooks

## Timeline Summary (Updated with Frontend)

| Phase | Duration | Key Deliverables |
|-------|----------|------------------|
| 1. Preparation | 1 day | Directory structure, scripts |
| 2. Core Infrastructure | 2 days | LLMManager, Router, Storage |
| 3. Service 1 | 2 days | Spending Tracker complete |
| 4. Service 2 | 2 days | What-If Analyzer complete |
| 5. Service 3 | 2 days | Financial Planner complete |
| 6. Frontend Core | 3 days | React app, layout, routing |
| 7. Frontend Features | 3 days | Upload, Chat, Analytics, Goals |
| 8. Frontend Polish | 2 days | Responsive, dark mode, UX |
| 9. CLI & Testing | 2 days | CLI, comprehensive tests |
| 10. Documentation & Deployment | 2 days | Docs, Docker, deployment |
| **Total** | **21 days** | Full-stack application |

## Frontend-Backend Integration Guide

### Communication Flow

```
Frontend (React)
    ↓ HTTP/WebSocket
API Layer (FastAPI)
    ↓
Router Agent (LangGraph)
    ↓
Services (Spending/WhatIf/Planning)
    ↓
Storage (ChromaDB, Memory)
```

### Key Integration Points

#### 1. File Upload Flow
```typescript
// Frontend: Upload component
const uploadFile = async (file: File) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await axios.post('/api/upload', formData);
  return response.data;
};
```

```python
# Backend: Upload endpoint
@router.post("/upload")
async def upload_file(file: UploadFile):
    agent = DataIngestionAgent()
    result = await agent.process_file(file)
    return result
```

#### 2. Real-Time Chat Flow
```typescript
// Frontend: WebSocket connection
const socket = io('ws://localhost:8000');

socket.on('message', (data) => {
  setMessages(prev => [...prev, data]);
});

socket.emit('message', { content: userInput });
```

```python
# Backend: WebSocket handler
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    router_agent = RouterAgent()
    
    while True:
        data = await websocket.receive_json()
        response = await router_agent.process(data['content'])
        await websocket.send_json({'content': response})
```

#### 3. Analytics Data Flow
```typescript
// Frontend: Fetch analytics with filters
const fetchAnalytics = async (filters: FilterState) => {
  const params = new URLSearchParams({
    start_date: filters.dateRange.start,
    end_date: filters.dateRange.end,
    categories: filters.selectedCategories.join(',')
  });
  
  const response = await axios.get(`/api/analytics/spending?${params}`);
  return response.data;
};
```

```python
# Backend: Analytics endpoint
@router.get("/analytics/spending")
async def get_spending(
    start_date: datetime,
    end_date: datetime,
    categories: list[str] = Query(None)
):
    agent = AnalysisAgent()
    return await agent.get_spending_data(start_date, end_date, categories)
```

### Development Workflow

#### Running Locally

**Option 1: Separate Processes**
```bash
# Terminal 1: Backend
cd /path/to/project
python -m uvicorn api.main:app --reload --port 8000

# Terminal 2: Frontend
cd frontend
npm run dev

# Terminal 3: Ollama
ollama serve
```

**Option 2: Docker Compose**
```bash
# Start all services
docker-compose up

# Access:
# - Frontend: http://localhost:5173
# - Backend API: http://localhost:8000
# - API Docs: http://localhost:8000/docs
```

### Environment Configuration

**Backend `.env`:**
```env
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_MODEL=granite3-dense:2b
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:5173
```

**Frontend `.env`:**
```env
VITE_API_BASE_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
```

### API Documentation

FastAPI automatically generates interactive API documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

This documentation is invaluable for frontend developers to understand available endpoints, request/response schemas, and test API calls.

## Quick Start Guide

### For Backend Developers

1. **Setup Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # or `venv\Scripts\activate` on Windows
   pip install -r requirements.txt
   ```

2. **Run Scripts**
   ```bash
   python scripts/restructure.py
   python scripts/setup_knowledge_base.py
   python scripts/init_vector_db.py
   ```

3. **Start Backend**
   ```bash
   uvicorn api.main:app --reload
   ```

### For Frontend Developers

1. **Initialize Frontend**
   ```bash
   python scripts/init_frontend.py
   cd frontend
   cp .env.example .env
   ```

2. **Install Dependencies**
   ```bash
   npm install
   ```

3. **Start Development Server**
   ```bash
   npm run dev
   ```

4. **Access Application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000/docs

### For Full-Stack Development

1. **Use Docker Compose**
   ```bash
   docker-compose up --build
   ```

2. **Access Services**
   - Frontend: http://localhost:5173
   - Backend: http://localhost:8000
   - Ollama: http://localhost:11434

---

**Document Version**: 2.0
**Created**: 2025-12-26
**Updated**: 2025-12-26
**Status**: Ready for Implementation with Frontend