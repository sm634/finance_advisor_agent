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

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React + TS)                    │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Upload  │  │   Chat   │  │Analytics │  │  Goals   │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/WebSocket
┌────────────────────────▼────────────────────────────────────┐
│                    API Layer (FastAPI)                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Upload  │  │   Chat   │  │Analytics │  │  Goals   │   │
│  │  Routes  │  │   WS     │  │  Routes  │  │  Routes  │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│              Router Agent (LangGraph)                        │
│                  Orchestrates Services                       │
└────────────────────────┬────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
┌───────▼──────┐  ┌──────▼──────┐  ┌─────▼────────┐
│   Service 1  │  │  Service 2  │  │  Service 3   │
│   Spending   │  │   What-If   │  │  Financial   │
│   Tracker    │  │   Analyzer  │  │   Planner    │
└───────┬──────┘  └──────┬──────┘  └─────┬────────┘
        │                │                │
        └────────────────┼────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
┌───────▼──────┐  ┌──────▼──────┐  ┌─────▼────────┐
│  Vector DB   │  │   Memory    │  │    Ollama    │
│  (ChromaDB)  │  │   Storage   │  │     LLM      │
└──────────────┘  └─────────────┘  └──────────────┘
```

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
