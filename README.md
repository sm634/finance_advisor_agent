# Finance Advisor Agent 🤖💰

An AI-powered personal finance advisor system that helps users track spending, analyze financial scenarios, and plan their financial future. Built with React + TypeScript frontend and Python backend using local LLMs via Ollama.

## 🎯 Overview

Finance Advisor Agent is a comprehensive full-stack application that provides three core AI-powered services to help users manage their personal finances:

1. **Spending Tracker** - Automatically categorize transactions and visualize spending patterns
2. **What-If Analyzer** - Model financial scenarios to achieve your goals
3. **Financial Planner** - Get personalized recommendations and cost-cutting suggestions

**Key Features:**
- 🏠 **100% Local** - All AI processing runs on your machine using Ollama
- 💬 **Conversational Interface** - Chat naturally about your finances
- 📊 **Interactive Visualizations** - Dynamic charts and filters
- 🎯 **Goal-Oriented** - Set and track financial goals
- 🔒 **Privacy-First** - Your data never leaves your device
- 🚀 **Modern Stack** - React + TypeScript frontend, FastAPI backend

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph Frontend["Frontend Layer (React + TypeScript)"]
        UI[User Interface]
        Upload[Upload Page]
        Chat[Chat Page]
        Analytics[Analytics Page]
        Goals[Goals Page]
        UI --> Upload
        UI --> Chat
        UI --> Analytics
        UI --> Goals
    end
    
    subgraph API["API Layer (FastAPI)"]
        HTTP[HTTP Routes]
        WS[WebSocket Handler]
        UploadAPI[Upload Endpoints]
        ChatAPI[Chat Endpoints]
        AnalyticsAPI[Analytics Endpoints]
        GoalsAPI[Goals Endpoints]
        HTTP --> UploadAPI
        HTTP --> ChatAPI
        HTTP --> AnalyticsAPI
        HTTP --> GoalsAPI
    end
    
    subgraph Core["Core Orchestration (LangGraph)"]
        Router[Router Agent]
        State[State Management]
        Workflow[Workflow Builder]
        Router --> State
        Router --> Workflow
    end
    
    subgraph Services["AI Services"]
        Service1[Service 1: Spending Tracker]
        Service2[Service 2: What-If Analyzer]
        Service3[Service 3: Financial Planner]
        
        subgraph S1["Spending Tracker Agents"]
            DataAgent[Data Ingestion Agent]
            CategoryAgent[Categorization Agent]
            AnalysisAgent[Analysis Agent]
            VizAgent[Visualization Agent]
        end
        
        subgraph S2["What-If Analyzer Agents"]
            ScenarioAgent[Scenario Modeling Agent]
            ProjectionAgent[Financial Projection Agent]
            ComparisonAgent[Comparison Agent]
        end
        
        subgraph S3["Financial Planner Agents"]
            InsightsAgent[Insights Agent]
            RecommendationAgent[Recommendation Agent]
            OptimizationAgent[Optimization Agent]
        end
        
        Service1 --> DataAgent
        Service1 --> CategoryAgent
        Service1 --> AnalysisAgent
        Service1 --> VizAgent
        
        Service2 --> ScenarioAgent
        Service2 --> ProjectionAgent
        Service2 --> ComparisonAgent
        
        Service3 --> InsightsAgent
        Service3 --> RecommendationAgent
        Service3 --> OptimizationAgent
    end
    
    subgraph Storage["Storage Layer"]
        VectorDB[(Vector DB<br/>ChromaDB)]
        Memory[(Conversation<br/>Memory)]
        Cache[(Result<br/>Cache)]
    end
    
    subgraph LLM["LLM Layer"]
        Ollama[Ollama LLM<br/>granite3-dense:2b]
        Embeddings[Embedding Model<br/>nomic-embed-text]
    end
    
    %% Frontend to API connections
    Upload -->|HTTP POST| UploadAPI
    Chat -->|WebSocket| WS
    Analytics -->|HTTP GET| AnalyticsAPI
    Goals -->|HTTP POST/GET| GoalsAPI
    
    %% API to Core connections
    UploadAPI --> Router
    ChatAPI --> Router
    WS --> Router
    AnalyticsAPI --> Router
    GoalsAPI --> Router
    
    %% Core to Services connections
    Router --> Service1
    Router --> Service2
    Router --> Service3
    
    %% Services to Storage connections
    DataAgent --> VectorDB
    CategoryAgent --> VectorDB
    InsightsAgent --> VectorDB
    RecommendationAgent --> VectorDB
    
    Router --> Memory
    Memory --> VectorDB
    
    %% Services to LLM connections
    DataAgent --> Ollama
    CategoryAgent --> Ollama
    ScenarioAgent --> Ollama
    InsightsAgent --> Ollama
    RecommendationAgent --> Ollama
    
    InsightsAgent --> Embeddings
    VectorDB --> Embeddings
    
    %% Styling
    classDef frontend fill:#3b82f6,stroke:#1e40af,color:#fff
    classDef api fill:#8b5cf6,stroke:#6d28d9,color:#fff
    classDef core fill:#10b981,stroke:#059669,color:#fff
    classDef service fill:#f59e0b,stroke:#d97706,color:#fff
    classDef storage fill:#ef4444,stroke:#dc2626,color:#fff
    classDef llm fill:#ec4899,stroke:#db2777,color:#fff
    
    class Upload,Chat,Analytics,Goals,UI frontend
    class HTTP,WS,UploadAPI,ChatAPI,AnalyticsAPI,GoalsAPI api
    class Router,State,Workflow core
    class Service1,Service2,Service3,DataAgent,CategoryAgent,AnalysisAgent,VizAgent,ScenarioAgent,ProjectionAgent,ComparisonAgent,InsightsAgent,RecommendationAgent,OptimizationAgent service
    class VectorDB,Memory,Cache storage
    class Ollama,Embeddings llm
```

### Architecture Layers

1. **Frontend Layer** - React + TypeScript user interface
   - Upload, Chat, Analytics, and Goals pages
   - Real-time updates via WebSocket
   - Interactive data visualizations

2. **Interface Layer** - Dual protocol support
   - **REST API** (`api/routes/`) - Traditional HTTP endpoints for web UI
   - **MCP Server** (`mcp/server/`) - Model Context Protocol for LLM clients
   - **MCP Client** (`mcp/client/`) - Connect to external MCP servers for additional tools

3. **Core Orchestration** - LangGraph router
   - Routes requests to appropriate services
   - Manages conversation state
   - Coordinates multi-agent workflows

4. **AI Services** - Three specialized services
   - Each service has multiple specialized agents
   - Agents collaborate to accomplish tasks
   - LLM-powered decision making

5. **Storage Layer** - Data persistence
   - ChromaDB for vector storage (RAG)
   - Conversation memory
   - Result caching

6. **LLM Layer** - Local AI models
   - Ollama for text generation
   - Embedding models for semantic search
   - 100% local processing

### Interface Layer Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        A[Web UI]
        B[Mobile App]
        C[Claude/LLM Client]
        D[External MCP Servers]
    end
    
    subgraph "Interface Layer"
        E[REST API<br/>api/routes/]
        F[MCP Server<br/>mcp/server/]
        G[MCP Client<br/>mcp/client/]
    end
    
    subgraph "Core Agent Layer"
        H[Agent Core<br/>agent/core/]
        I[Services<br/>agent/services/]
        J[Tools<br/>agent/tools/]
    end
    
    A --> E
    B --> E
    C --> F
    F --> H
    E --> H
    H --> I
    H --> J
    G --> D
    H --> G
    
    classDef client fill:#3b82f6,stroke:#1e40af,color:#fff
    classDef interface fill:#8b5cf6,stroke:#6d28d9,color:#fff
    classDef core fill:#10b981,stroke:#059669,color:#fff
    
    class A,B,C,D client
    class E,F,G interface
    class H,I,J core
```

**Interface Layer Components:**

1. **REST API** (`api/routes/`)
   - Traditional HTTP endpoints
   - Used by web frontend and mobile apps
   - WebSocket support for real-time chat
   - CRUD operations for data management

2. **MCP Server** (`mcp/server/`)
   - Exposes agent capabilities via Model Context Protocol
   - LLM clients (like Claude) can connect and use agent tools
   - Provides:
     - **Tools**: Financial analysis functions (spending tracker, what-if analyzer, etc.)
     - **Resources**: Access to transaction data and knowledge base
     - **Prompts**: Pre-built prompt templates for financial planning

3. **MCP Client** (`mcp/client/`)
   - Connects to external MCP servers
   - Extends agent capabilities with external tools
   - Examples: web search, real-time data, third-party APIs
   - Allows agent to leverage ecosystem of MCP tools

## 🎨 Three Core Services

### 1. 📊 Spending Tracker

**Purpose:** Track, breakdown, and categorize your spending patterns

**Features:**
- 📤 Upload bank statements (CSV, Excel, PDF)
- 🏷️ AI-powered transaction categorization
- 📈 Interactive spending visualizations
- 🔍 Filter by date, category, merchant, amount
- 📉 Trend analysis and anomaly detection
- 💰 Budget tracking and alerts

**Example Queries:**
- "Show me my spending breakdown for last month"
- "What are my top 5 spending categories?"
- "How much did I spend on dining out this quarter?"

### 2. 🔮 What-If Analyzer

**Purpose:** Model financial scenarios to help you meet your goals

**Features:**
- 🎯 Define financial goals (savings, debt payoff, investments)
- 📊 Model different spending scenarios
- 📉 Calculate required changes to meet goals
- ⚖️ Compare multiple scenarios side-by-side
- 📅 Project future financial state
- 🔬 Sensitivity analysis

**Example Queries:**
- "If I save $500/month, when can I afford a $20,000 car?"
- "What if I reduce dining out by 50%? How much would I save?"
- "Show me 3 scenarios to pay off my $10,000 debt in 2 years"

### 3. 💡 Financial Planner

**Purpose:** Get personalized recommendations and cost-cutting suggestions

**Features:**
- 🧠 RAG-based personalized insights
- ✂️ Specific cost-cutting recommendations
- 📋 Budget optimization plans
- 📚 Financial education and tips
- 🎯 Progress tracking
- 🔍 Subscription audit suggestions

**Example Queries:**
- "Where can I cut costs to save $300/month?"
- "Analyze my spending and suggest improvements"
- "What's a realistic budget for someone with my income?"

## 📁 Repository Structure

```
finance_advisor_agent/
├── frontend/                      # React + TypeScript UI
│   ├── src/
│   │   ├── components/           # UI components
│   │   │   ├── upload/          # File upload components
│   │   │   ├── chat/            # Chat interface
│   │   │   ├── charts/          # Data visualizations
│   │   │   ├── filters/         # Filter components
│   │   │   └── goals/           # Goal management
│   │   ├── pages/               # Page components
│   │   ├── services/            # API service layer
│   │   ├── hooks/               # Custom React hooks
│   │   ├── store/               # State management
│   │   └── types/               # TypeScript types
│   └── package.json
│
├── agent/                         # Backend AI agents
│   ├── core/                     # Core orchestration
│   │   ├── router.py            # Main router agent
│   │   ├── state.py             # LangGraph state
│   │   └── workflow.py          # Workflow builder
│   ├── services/                # Three main services
│   │   ├── spending_tracker/
│   │   ├── whatif_analyzer/
│   │   └── financial_planner/
│   ├── models/                  # LLM management
│   ├── storage/                 # Data persistence
│   ├── tools/                   # Utility tools
│   ├── config/                  # Configuration
│   └── prompts/                 # Prompt templates
│
├── api/                          # FastAPI REST API
│   ├── main.py                  # FastAPI app
│   ├── routes/                  # API endpoints
│   └── websocket.py             # WebSocket handler
│
├── mcp/                          # Model Context Protocol
│   ├── server/                  # MCP Server (expose agent tools)
│   │   ├── server.py           # Main server entry point
│   │   ├── tools/              # Tool definitions
│   │   ├── resources/          # Resource definitions
│   │   └── config/             # Server configuration
│   └── client/                  # MCP Client (use external tools)
│       ├── client.py           # Client connection manager
│       └── integrations/       # External tool integrations
│
├── data/                         # Data storage
│   ├── raw/                     # Raw bank statements
│   ├── processed/               # Processed data
│   ├── knowledge_base/          # Financial advice docs
│   ├── scenarios/               # Saved scenarios
│   └── chroma_db/               # Vector database
│
├── cli/                          # Command-line interface
├── scripts/                      # Utility scripts
├── tests/                        # Test suite
├── notebooks/                    # Jupyter notebooks
├── docs/                         # Documentation
│
├── docker-compose.yml            # Docker orchestration
├── requirements.txt              # Python dependencies
├── PLAN.md                       # Detailed implementation plan
└── RESTRUCTURE_PLAN.md          # Repository restructure guide
```

## 🔌 MCP Integration

The Finance Advisor Agent supports the **Model Context Protocol (MCP)**, enabling seamless integration with LLM clients and external tools.

### MCP Server - Expose Agent Capabilities

The MCP server (`mcp/server/`) exposes the agent's financial tools to LLM clients like Claude:

**Starting the MCP Server:**
```bash
# Run the MCP server
python -m mcp.server.server

# Or use with Claude Desktop (add to claude_desktop_config.json)
{
  "mcpServers": {
    "finance-advisor": {
      "command": "python",
      "args": ["-m", "mcp.server.server"],
      "cwd": "/path/to/finance_advisor_agent"
    }
  }
}
```

**Available Tools:**
- `analyze_spending` - Analyze spending patterns for a time period
- `run_whatif_scenario` - Model financial scenarios and projections
- `get_financial_recommendations` - Get personalized financial advice
- `categorize_transaction` - AI-powered transaction categorization

**Available Resources:**
- `transactions://recent` - Access recent transaction data
- `knowledge://financial-tips/{category}` - Financial tips from knowledge base

**Available Prompts:**
- `budget_analysis_prompt` - Comprehensive budget analysis template
- `debt_payoff_prompt` - Debt payoff planning template

### MCP Client - Use External Tools

The MCP client (`mcp/client/`) allows the agent to connect to external MCP servers:

**Example Usage:**
```python
from mcp.client import MCPClient

# Create client
client = MCPClient()

# Connect to external server (e.g., web search)
await client.connect("web_search", {
    "transport": "stdio",
    "command": "mcp-server-brave-search"
})

# Use external tool
result = await client.call_tool(
    "web_search",
    "search",
    {"query": "latest financial news", "limit": 5}
)
```

**Benefits:**
- ✅ **Dual Interface**: Support both REST API and MCP protocol
- ✅ **LLM Integration**: Direct access for Claude and other LLM clients
- ✅ **Extensibility**: Connect to external MCP servers for additional capabilities
- ✅ **Standardized**: Uses industry-standard Model Context Protocol

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+**
- **Node.js 18+**
- **Ollama** - [Install Ollama](https://ollama.ai)
- **Git**

### Option 1: Docker Compose (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/finance_advisor_agent.git
cd finance_advisor_agent

# Start all services
docker-compose up --build

# Access the application
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Option 2: Manual Setup

#### 1. Setup Backend

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run setup scripts
python scripts/restructure.py
python scripts/setup_knowledge_base.py
python scripts/init_vector_db.py

# Create .env file
cp .env.example .env

# Start Ollama (in separate terminal)
ollama serve

# Pull required model
ollama pull granite3-dense:2b

# Start backend server
uvicorn api.main:app --reload --port 8000
```

#### 2. Setup Frontend

```bash
# Initialize frontend (in new terminal)
python scripts/init_frontend.py
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Start development server
npm run dev
```

#### 3. Access Application

- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

## 📖 Usage Guide

### 1. Upload Bank Statements

1. Navigate to the **Upload** page
2. Drag and drop your bank statement (CSV, Excel, or PDF)
3. The system will automatically detect the format and process transactions
4. View upload status and transaction count

### 2. Chat with Your Financial Data

1. Go to the **Chat** page
2. Ask questions about your finances in natural language
3. Get AI-powered insights and recommendations
4. Use suggested questions for quick queries

### 3. Analyze Spending

1. Visit the **Analytics** page
2. Use filters to slice and dice your data:
   - Date range
   - Categories
   - Amount range
   - Merchants
3. View interactive charts:
   - Pie charts for category breakdown
   - Line charts for trends
   - Bar charts for comparisons
   - Heatmaps for patterns
4. Export charts and data

### 4. Set Financial Goals

1. Navigate to the **Goals** page
2. Create a new goal:
   - Savings target
   - Debt payoff
   - Budget target
3. Chat with the AI to refine your goal
4. Track progress with visual indicators
5. Get milestone notifications

### 5. Run What-If Scenarios

1. Go to the **Scenarios** page
2. Create a scenario:
   - Define parameters
   - Set constraints
3. Compare multiple scenarios
4. View projections and timelines
5. Save scenarios for later

## 🛠️ Technology Stack

### Frontend
- **React 18** - UI framework
- **TypeScript** - Type safety
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Zustand** - State management
- **React Query** - Server state
- **Recharts** - Data visualization
- **Socket.io** - Real-time communication

### Backend
- **Python 3.11** - Core language
- **FastAPI** - Web framework
- **LangChain** - LLM orchestration
- **LangGraph** - Agent workflows
- **Ollama** - Local LLM runtime
- **ChromaDB** - Vector database
- **Pandas** - Data processing
- **Plotly** - Chart generation

### AI Models
- **Primary:** granite3-dense:2b (fast, efficient)
- **Alternatives:** llama3.2:3b, mistral:7b

## 🧪 Development

### Running Tests

```bash
# Backend tests
pytest agent/tests/ -v --cov=agent

# Frontend tests
cd frontend
npm run test

# E2E tests
npm run test:e2e
```

### Code Quality

```bash
# Backend linting
black agent/ api/
flake8 agent/ api/

# Frontend linting
cd frontend
npm run lint
npm run format
```

### Building for Production

```bash
# Build frontend
cd frontend
npm run build

# Build Docker images
docker-compose build

# Deploy
docker-compose up -d
```

## 📚 Documentation

- **[PLAN.md](PLAN.md)** - Detailed implementation plan and architecture
- **[RESTRUCTURE_PLAN.md](RESTRUCTURE_PLAN.md)** - Repository restructure guide
- **[docs/INSTALLATION.md](docs/INSTALLATION.md)** - Detailed installation guide
- **[docs/USAGE.md](docs/USAGE.md)** - Comprehensive usage guide
- **[docs/API_REFERENCE.md](docs/API_REFERENCE.md)** - API documentation
- **[docs/FRONTEND_GUIDE.md](docs/FRONTEND_GUIDE.md)** - Frontend development guide

## 🤝 Contributing

Contributions are welcome! Please read our contributing guidelines before submitting PRs.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Ollama** - For making local LLMs accessible
- **LangChain** - For LLM orchestration tools
- **FastAPI** - For the excellent web framework
- **React** - For the powerful UI library

## 📧 Contact

For questions, issues, or suggestions, please open an issue on GitHub.

---

**Built with ❤️ for better financial health**
