.PHONY: help setup env install clean clean-pyc clean-build clean-data test lint format type-check \
        run-api run-cli docker-up docker-down docker-build docker-logs \
        notebook jupyter chromadb-reset mcp-server docs

# Variables
CONDA_ENV_NAME := finance_advisor_env
PYTHON := python
PIP := pip
PYTEST := pytest
DOCKER_COMPOSE := docker-compose

# Color output
RED := \033[0;31m
GREEN := \033[0;32m
YELLOW := \033[0;33m
BLUE := \033[0;36m
NC := \033[0m # No Color

##@ Help

help: ## Display this help message
	@echo "$(BLUE)Finance Advisor Agent - Makefile Commands$(NC)"
	@echo ""
	@awk 'BEGIN {FS = ":.*##"; printf "\nUsage:\n  make $(YELLOW)<target>$(NC)\n"} /^[a-zA-Z_0-9-]+:.*?##/ { printf "  $(GREEN)%-20s$(NC) %s\n", $$1, $$2 } /^##@/ { printf "\n$(BLUE)%s$(NC)\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

##@ Environment Setup

setup: env install ## Complete project setup (create env + install dependencies)
	@echo "$(GREEN)✓ Setup complete! Activate environment with: conda activate $(CONDA_ENV_NAME)$(NC)"

env: ## Create conda environment from environment.yml
	@echo "$(BLUE)Creating conda environment: $(CONDA_ENV_NAME)$(NC)"
	@conda env list | grep -q $(CONDA_ENV_NAME) || conda env create -f environment.yml
	@echo "$(GREEN)✓ Environment created$(NC)"

install: ## Install project dependencies and package in development mode
	@echo "$(BLUE)Installing dependencies...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PIP) install -r requirements.txt && \
		$(PIP) install -e .
	@echo "$(GREEN)✓ Dependencies installed$(NC)"

update-deps: ## Update all dependencies to latest versions
	@echo "$(BLUE)Updating dependencies...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PIP) install --upgrade -r requirements.txt
	@echo "$(GREEN)✓ Dependencies updated$(NC)"

##@ Cleaning

clean: clean-pyc clean-build clean-data ## Remove all build, test, coverage and Python artifacts
	@echo "$(GREEN)✓ Cleaned all artifacts$(NC)"

clean-pyc: ## Remove Python file artifacts
	@echo "$(BLUE)Removing Python artifacts...$(NC)"
	@find . -type f -name '*.py[co]' -delete
	@find . -type d -name '__pycache__' -delete
	@find . -type d -name '*.egg-info' -exec rm -rf {} + 2>/dev/null || true
	@find . -type f -name '.pytest_cache' -exec rm -rf {} + 2>/dev/null || true

clean-build: ## Remove build artifacts
	@echo "$(BLUE)Removing build artifacts...$(NC)"
	@rm -rf build/
	@rm -rf dist/
	@rm -rf .eggs/
	@rm -rf *.egg-info

clean-data: ## Remove generated data and cache files
	@echo "$(YELLOW)⚠ Removing data artifacts...$(NC)"
	@find . -type d -name '.chroma' -exec rm -rf {} + 2>/dev/null || true
	@rm -rf data/processed/* 2>/dev/null || true
	@rm -rf data/vectorstore/* 2>/dev/null || true

clean-env: ## Remove conda environment
	@echo "$(YELLOW)⚠ Removing conda environment: $(CONDA_ENV_NAME)$(NC)"
	@conda env remove -n $(CONDA_ENV_NAME) -y

##@ Code Quality

lint: ## Run linting checks with flake8 and pylint
	@echo "$(BLUE)Running linters...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTHON) -m flake8 agent/ cli/ api/ --max-line-length=120 --exclude=__pycache__,.git,__init__.py || true && \
		$(PYTHON) -m pylint agent/ cli/ api/ --disable=C0111 || true
	@echo "$(GREEN)✓ Linting complete$(NC)"

format: ## Format code with black and isort
	@echo "$(BLUE)Formatting code...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTHON) -m black agent/ cli/ api/ --line-length=120 && \
		$(PYTHON) -m isort agent/ cli/ api/ --profile black
	@echo "$(GREEN)✓ Code formatted$(NC)"

type-check: ## Run type checking with mypy
	@echo "$(BLUE)Running type checks...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTHON) -m mypy agent/ cli/ api/ --ignore-missing-imports || true
	@echo "$(GREEN)✓ Type checking complete$(NC)"

check: lint type-check ## Run all code quality checks

##@ Testing

test: ## Run tests with pytest
	@echo "$(BLUE)Running tests...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTEST) tests/ -v
	@echo "$(GREEN)✓ Tests complete$(NC)"

test-cov: ## Run tests with coverage report
	@echo "$(BLUE)Running tests with coverage...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTEST) tests/ -v --cov=agent --cov=cli --cov=api --cov-report=html --cov-report=term
	@echo "$(GREEN)✓ Coverage report generated in htmlcov/$(NC)"

test-watch: ## Run tests in watch mode
	@echo "$(BLUE)Running tests in watch mode...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTEST) tests/ -v --watch

##@ Running Application

run-api: ## Start the FastAPI backend server
	@echo "$(BLUE)Starting FastAPI server...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		uvicorn api.main:app --reload --host 0.0.0.0 --port 8000

run-cli: ## Run the CLI application
	@echo "$(BLUE)Starting CLI application...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTHON) -m cli.main

run-agent: ## Run the agent directly
	@echo "$(BLUE)Starting Finance Advisor Agent...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTHON) -m agent.main

mcp-server: ## Start the MCP server
	@echo "$(BLUE)Starting MCP server...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTHON) -m mcp.server.main

##@ Docker

docker-build: ## Build Docker containers
	@echo "$(BLUE)Building Docker containers...$(NC)"
	@$(DOCKER_COMPOSE) build
	@echo "$(GREEN)✓ Docker containers built$(NC)"

docker-up: ## Start Docker containers
	@echo "$(BLUE)Starting Docker containers...$(NC)"
	@$(DOCKER_COMPOSE) up -d
	@echo "$(GREEN)✓ Docker containers started$(NC)"

docker-down: ## Stop Docker containers
	@echo "$(BLUE)Stopping Docker containers...$(NC)"
	@$(DOCKER_COMPOSE) down
	@echo "$(GREEN)✓ Docker containers stopped$(NC)"

docker-logs: ## View Docker container logs
	@$(DOCKER_COMPOSE) logs -f

docker-clean: ## Remove Docker containers, volumes and images
	@echo "$(YELLOW)⚠ Removing Docker containers, volumes and images...$(NC)"
	@$(DOCKER_COMPOSE) down -v --rmi all

##@ Development

notebook: ## Start Jupyter notebook server
	@echo "$(BLUE)Starting Jupyter notebook...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		jupyter notebook --notebook-dir=notebooks

jupyter: notebook ## Alias for notebook

playground: ## Run the playground script
	@echo "$(BLUE)Running playground...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTHON) playground.py

##@ Database

chromadb-reset: ## Reset ChromaDB vector store
	@echo "$(YELLOW)⚠ Resetting ChromaDB vector store...$(NC)"
	@rm -rf data/vectorstore/chroma
	@echo "$(GREEN)✓ ChromaDB reset$(NC)"

##@ Documentation

docs: ## Generate documentation
	@echo "$(BLUE)Generating documentation...$(NC)"
	@. $$(conda info --base)/etc/profile.d/conda.sh && \
		conda activate $(CONDA_ENV_NAME) && \
		$(PYTHON) -m pdoc --html --output-dir docs/api agent cli api --force
	@echo "$(GREEN)✓ Documentation generated in docs/api$(NC)"

##@ Git

git-status: ## Show git status
	@git status

git-log: ## Show recent git commits
	@git log --oneline --graph --decorate -10

##@ Quick Actions

dev: setup ## Quick dev setup (alias for setup)

start: run-api ## Quick start API server (alias for run-api)

all: clean setup test lint ## Run full build pipeline
	@echo "$(GREEN)✓ Full build pipeline complete!$(NC)"
