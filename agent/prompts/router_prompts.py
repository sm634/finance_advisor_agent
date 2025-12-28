"""
Prompt templates for Router Agent.
Centralized location for all router-related prompts.
"""

# Service routing prompt template
ROUTING_PROMPT = """You are a routing agent for a personal finance advisor system.

Available services:
{services_description}

User query: "{user_query}"

Which service should handle this query? Respond with ONLY the service name (spending_tracker, whatif_analyzer, or financial_planner).

Service:"""


# Service descriptions
SERVICE_DESCRIPTIONS = {
    "spending_tracker": "Analyzes spending patterns, categorizes transactions, generates reports and visualizations",
    "whatif_analyzer": "Models financial scenarios, calculates projections, compares different financial strategies",
    "financial_planner": "Provides personalized recommendations, cost-cutting suggestions, budget optimization"
}


def get_routing_prompt(user_query: str) -> str:
    """
    Get the routing prompt with user query filled in.
    
    Args:
        user_query: The user's query
        
    Returns:
        Formatted routing prompt
    """
    services_desc = "\n".join([
        f"- {name}: {desc}"
        for name, desc in SERVICE_DESCRIPTIONS.items()
    ])
    
    return ROUTING_PROMPT.format(
        services_description=services_desc,
        user_query=user_query
    )
