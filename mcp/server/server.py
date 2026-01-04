"""
MCP Server - Exposes Finance Advisor Agent capabilities to LLM clients

This server exposes the agent's financial tools, resources, and prompts
via the Model Context Protocol (MCP), allowing LLM clients like Claude
to interact with the Finance Advisor Agent.
"""

from fastmcp import FastMCP
from typing import Any, Dict, List
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

# Initialize MCP server
mcp = FastMCP("FinanceAdvisorAgent")


# ============================================================================
# TOOLS - Financial Analysis Capabilities
# ============================================================================

@mcp.tool()
async def analyze_spending(
    start_date: str,
    end_date: str,
    category: str | None = None
) -> Dict[str, Any]:
    """
    Analyze spending patterns for a given time period.
    
    Args:
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format
        category: Optional category filter (e.g., "Food", "Transport")
    
    Returns:
        Dictionary with spending analysis including totals, trends, and insights
    """
    # TODO: Integrate with agent/services/spending_tracker
    return {
        "status": "success",
        "period": f"{start_date} to {end_date}",
        "category": category or "all",
        "total_spent": 0.0,
        "transaction_count": 0,
        "message": "Integration with spending tracker pending"
    }


@mcp.tool()
async def run_whatif_scenario(
    scenario_name: str,
    monthly_savings: float,
    target_amount: float,
    current_balance: float = 0.0
) -> Dict[str, Any]:
    """
    Run a what-if financial scenario to project outcomes.
    
    Args:
        scenario_name: Name for this scenario
        monthly_savings: Amount to save per month
        target_amount: Target savings goal
        current_balance: Current savings balance
    
    Returns:
        Dictionary with scenario projections and timeline
    """
    # TODO: Integrate with agent/services/whatif_analyzer
    months_needed = (target_amount - current_balance) / monthly_savings if monthly_savings > 0 else 0
    
    return {
        "status": "success",
        "scenario_name": scenario_name,
        "months_to_goal": round(months_needed, 1),
        "monthly_savings": monthly_savings,
        "target_amount": target_amount,
        "current_balance": current_balance,
        "message": "Integration with what-if analyzer pending"
    }


@mcp.tool()
async def get_financial_recommendations(
    focus_area: str = "general"
) -> Dict[str, Any]:
    """
    Get personalized financial recommendations based on spending patterns.
    
    Args:
        focus_area: Area to focus on (general, savings, debt, budgeting)
    
    Returns:
        Dictionary with personalized recommendations and action items
    """
    # TODO: Integrate with agent/services/financial_planner
    return {
        "status": "success",
        "focus_area": focus_area,
        "recommendations": [],
        "message": "Integration with financial planner pending"
    }


@mcp.tool()
async def categorize_transaction(
    description: str,
    amount: float,
    merchant: str | None = None
) -> Dict[str, Any]:
    """
    Categorize a financial transaction using AI.
    
    Args:
        description: Transaction description
        amount: Transaction amount
        merchant: Optional merchant name
    
    Returns:
        Dictionary with predicted category and confidence score
    """
    # TODO: Integrate with agent/tools/bank_statement_standardizer
    return {
        "status": "success",
        "description": description,
        "amount": amount,
        "predicted_category": "Uncategorized",
        "confidence": 0.0,
        "message": "Integration with categorization tool pending"
    }


# ============================================================================
# RESOURCES - Financial Data Access
# ============================================================================

@mcp.resource("transactions://recent")
async def get_recent_transactions() -> str:
    """
    Get recent transactions from the database.
    
    Returns:
        JSON string with recent transaction data
    """
    # TODO: Integrate with data storage
    return '{"transactions": [], "message": "Integration pending"}'


@mcp.resource("knowledge://financial-tips/{category}")
async def get_financial_tips(category: str) -> str:
    """
    Get financial tips from the knowledge base.
    
    Args:
        category: Category of tips (budgeting, savings, debt, investing)
    
    Returns:
        Markdown formatted financial tips
    """
    # TODO: Integrate with data/knowledge_base
    return f"# Financial Tips: {category}\n\nIntegration with knowledge base pending."


# ============================================================================
# PROMPTS - Financial Planning Templates
# ============================================================================

@mcp.prompt()
async def budget_analysis_prompt() -> List[Dict[str, str]]:
    """
    Generate a prompt for comprehensive budget analysis.
    
    Returns:
        List of message dictionaries for the LLM
    """
    return [
        {
            "role": "user",
            "content": """Analyze my spending patterns and create a comprehensive budget plan.
            
Please:
1. Review my transaction history
2. Identify spending categories and trends
3. Suggest a realistic monthly budget
4. Recommend areas for cost reduction
5. Set savings goals based on my income"""
        }
    ]


@mcp.prompt()
async def debt_payoff_prompt(debt_amount: float, monthly_payment: float) -> List[Dict[str, str]]:
    """
    Generate a prompt for debt payoff planning.
    
    Args:
        debt_amount: Total debt amount
        monthly_payment: Proposed monthly payment
    
    Returns:
        List of message dictionaries for the LLM
    """
    return [
        {
            "role": "user",
            "content": f"""Help me create a debt payoff plan.
            
Current debt: ${debt_amount:,.2f}
Proposed monthly payment: ${monthly_payment:,.2f}

Please:
1. Calculate payoff timeline
2. Show total interest paid
3. Suggest strategies to pay off faster
4. Compare different payment scenarios
5. Provide motivation and milestones"""
        }
    ]


# ============================================================================
# SERVER STARTUP
# ============================================================================

def main():
    """Start the MCP server."""
    print("🚀 Starting Finance Advisor MCP Server...")
    print("📊 Exposing financial tools, resources, and prompts")
    print("🔌 LLM clients can now connect to use the agent's capabilities")
    
    # Run server with stdio transport (standard for MCP)
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()

# Made with Bob
