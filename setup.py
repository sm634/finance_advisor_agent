from setuptools import setup, find_packages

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
