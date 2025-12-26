#!/usr/bin/env python3
"""
Automated repository restructuring script.
Creates new directory structure while preserving existing code.

Phase 1 of the Finance Advisor Agent restructure plan.
"""

import os
from pathlib import Path
from typing import List

def create_directory_structure():
    """Create new directory structure for the finance advisor agent."""
    
    print("🚀 Starting Finance Advisor Agent Restructure - Phase 1")
    print("=" * 60)
    
    # Define all directories to create
    directories: List[str] = [
        # Core agent directories
        "agent/core",
        "agent/services/spending_tracker",
        "agent/services/whatif_analyzer",
        "agent/services/financial_planner",
        "agent/models",
        "agent/storage",
        
        # Config directories
        "agent/config/models",
        
        # Tests directories
        "agent/tests/test_services",
        "agent/tests/test_agents",
        "agent/tests/test_tools",
        "agent/tests/test_integration",
        
        # Data directories
        "data/raw",
        "data/processed",
        "data/knowledge_base/budgeting",
        "data/knowledge_base/savings",
        "data/knowledge_base/debt_management",
        "data/knowledge_base/category_tips",
        "data/scenarios",
        "data/chroma_db",
        
        # CLI directories
        "cli/commands",
        
        # API directories
        "api/routes",
        
        # Frontend directories (placeholder for later)
        "frontend",
        
        # Notebooks directory
        "notebooks",
        
        # Documentation directory
        "docs",
    ]
    
    created_count = 0
    skipped_count = 0
    
    print("\n📁 Creating directory structure...")
    print("-" * 60)
    
    for directory in directories:
        dir_path = Path(directory)
        
        if dir_path.exists():
            print(f"⏭️  Skipped (exists): {directory}")
            skipped_count += 1
        else:
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✅ Created: {directory}")
            created_count += 1
        
        # Create __init__.py for Python packages
        if directory.startswith(("agent", "cli", "api")) and not directory.endswith("frontend"):
            init_file = dir_path / "__init__.py"
            if not init_file.exists():
                init_file.touch()
                print(f"   └─ Created __init__.py")
        
        # Create .gitkeep for data directories
        if directory.startswith("data"):
            gitkeep = dir_path / ".gitkeep"
            if not gitkeep.exists():
                gitkeep.touch()
                print(f"   └─ Created .gitkeep")
    
    print("-" * 60)
    print(f"\n📊 Summary:")
    print(f"   ✅ Created: {created_count} directories")
    print(f"   ⏭️  Skipped: {skipped_count} directories (already exist)")
    print(f"   📦 Total: {len(directories)} directories")
    
    # Create additional configuration files
    print("\n⚙️  Creating configuration files...")
    print("-" * 60)
    
    create_env_example()
    create_docker_files()
    create_setup_py()
    
    print("\n" + "=" * 60)
    print("✅ Phase 1 Complete: Directory structure created successfully!")
    print("\n📝 Next steps:")
    print("   1. Review the created structure")
    print("   2. Run: python scripts/migrate_code.py")
    print("   3. Run: python scripts/setup_knowledge_base.py")
    print("   4. Run: python scripts/init_vector_db.py")
    print("   5. Run: python scripts/init_frontend.py")
    print("=" * 60)

def create_env_example():
    """Create .env.example file."""
    env_content = """# Backend Configuration
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_MODEL=granite3-dense:2b
CHROMA_PERSIST_DIRECTORY=data/chroma_db
EMBEDDING_MODEL=nomic-embed-text
MAX_TRANSACTIONS_PER_ANALYSIS=10000
DEFAULT_CURRENCY=USD

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:5173

# Frontend Configuration (for reference)
# VITE_API_BASE_URL=http://localhost:8000
# VITE_WS_URL=ws://localhost:8000
"""
    
    env_file = Path(".env.example")
    if not env_file.exists():
        env_file.write_text(env_content)
        print("✅ Created: .env.example")
    else:
        print("⏭️  Skipped: .env.example (already exists)")

def create_docker_files():
    """Create Docker configuration files."""
    
    # Docker Compose
    docker_compose_content = """version: '3.8'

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
      - ./api:/app/api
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
"""
    
    # Backend Dockerfile
    dockerfile_backend_content = """FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    build-essential \\
    curl \\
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
"""
    
    # Frontend Dockerfile
    dockerfile_frontend_content = """FROM node:18-alpine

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
"""
    
    files = {
        "docker-compose.yml": docker_compose_content,
        "Dockerfile.backend": dockerfile_backend_content,
        "Dockerfile.frontend": dockerfile_frontend_content,
    }
    
    for filename, content in files.items():
        file_path = Path(filename)
        if not file_path.exists():
            file_path.write_text(content)
            print(f"✅ Created: {filename}")
        else:
            print(f"⏭️  Skipped: {filename} (already exists)")

def create_setup_py():
    """Create setup.py for package installation."""
    setup_content = """from setuptools import setup, find_packages

setup(
    name="finance-advisor-agent",
    version="1.0.0",
    description="AI-powered personal finance advisor with local LLMs",
    author="Your Name",
    author_email="your.email@example.com",
    packages=find_packages(),
    install_requires=[
        "pandas>=2.0.0",
        "ollama>=0.1.0",
        "pyyaml>=6.0",
        "langchain>=0.1.0",
        "langchain-community>=0.0.20",
        "langgraph>=0.0.20",
        "chromadb>=0.4.0",
        "plotly>=5.18.0",
        "fastapi>=0.109.0",
        "uvicorn>=0.27.0",
        "pydantic>=2.5.0",
        "pydantic-settings>=2.1.0",
        "typer>=0.9.0",
        "rich>=13.7.0",
        "pytest>=7.4.0",
        "pytest-asyncio>=0.21.0",
    ],
    python_requires=">=3.11",
    entry_points={
        "console_scripts": [
            "finance-advisor=cli.main:app",
        ],
    },
)
"""
    
    setup_file = Path("setup.py")
    if not setup_file.exists():
        setup_file.write_text(setup_content)
        print("✅ Created: setup.py")
    else:
        print("⏭️  Skipped: setup.py (already exists)")

if __name__ == "__main__":
    create_directory_structure()

# Made with Bob
