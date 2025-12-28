"""
LangGraph State Definitions for Finance Advisor Agent.
Defines the state structure for multi-agent workflows.
"""

from typing import TypedDict, List, Dict, Any, Optional, Annotated
from datetime import datetime
import operator


class Message(TypedDict):
    """Individual message in conversation."""
    role: str  # 'user' or 'assistant'
    content: str
    timestamp: str
    metadata: Optional[Dict[str, Any]]


class Transaction(TypedDict):
    """Financial transaction data."""
    id: str
    date: str
    description: str
    amount: float
    currency: str
    category: Optional[str]
    merchant: Optional[str]
    account: Optional[str]


class AgentState(TypedDict):
    """
    Main state for the Finance Advisor Agent workflow.
    
    This state is passed between agents in the LangGraph workflow.
    Uses Annotated with operator.add for list fields to enable appending.
    """
    # Conversation state
    messages: Annotated[List[Message], operator.add]
    current_query: str
    
    # User context
    user_id: Optional[str]
    session_id: str
    
    # Data state
    transactions: Annotated[List[Transaction], operator.add]
    uploaded_files: Annotated[List[str], operator.add]
    
    # Analysis state
    current_service: Optional[str]  # 'spending_tracker', 'whatif_analyzer', 'financial_planner'
    analysis_results: Dict[str, Any]
    
    # Workflow control
    next_agent: Optional[str]
    requires_user_input: bool
    error: Optional[str]
    
    # Metadata
    created_at: str
    updated_at: str


class SpendingTrackerState(TypedDict):
    """State specific to Spending Tracker service."""
    transactions: List[Transaction]
    categories: List[str]
    date_range: Dict[str, str]  # {'start': 'YYYY-MM-DD', 'end': 'YYYY-MM-DD'}
    filters: Dict[str, Any]
    analysis_type: str  # 'breakdown', 'trends', 'anomalies', 'budget'
    results: Dict[str, Any]


class WhatIfAnalyzerState(TypedDict):
    """State specific to What-If Analyzer service."""
    scenario_type: str  # 'savings', 'debt', 'budget'
    parameters: Dict[str, Any]
    baseline_data: Dict[str, Any]
    projections: List[Dict[str, Any]]
    comparison_results: Dict[str, Any]


class FinancialPlannerState(TypedDict):
    """State specific to Financial Planner service."""
    goal_type: str  # 'savings', 'debt_payoff', 'budget_optimization'
    current_situation: Dict[str, Any]
    recommendations: List[Dict[str, Any]]
    insights: List[str]
    action_items: List[Dict[str, Any]]


def create_initial_state(
    user_query: str,
    user_id: Optional[str] = None,
    session_id: Optional[str] = None
) -> AgentState:
    """
    Create initial state for a new conversation.
    
    Args:
        user_query: The user's initial query
        user_id: Optional user identifier
        session_id: Optional session identifier
        
    Returns:
        Initial AgentState
    """
    now = datetime.utcnow().isoformat()
    
    return AgentState(
        messages=[{
            "role": "user",
            "content": user_query,
            "timestamp": now,
            "metadata": None
        }],
        current_query=user_query,
        user_id=user_id,
        session_id=session_id or f"session_{now}",
        transactions=[],
        uploaded_files=[],
        current_service=None,
        analysis_results={},
        next_agent=None,
        requires_user_input=False,
        error=None,
        created_at=now,
        updated_at=now
    )


def add_message(state: AgentState, role: str, content: str, metadata: Optional[Dict[str, Any]] = None) -> AgentState:
    """
    Add a message to the state.
    
    Args:
        state: Current state
        role: Message role ('user' or 'assistant')
        content: Message content
        metadata: Optional metadata
        
    Returns:
        Updated state
    """
    message = Message(
        role=role,
        content=content,
        timestamp=datetime.utcnow().isoformat(),
        metadata=metadata
    )
    
    state["messages"].append(message)
    state["updated_at"] = datetime.utcnow().isoformat()
    
    return state


def update_service(state: AgentState, service_name: str) -> AgentState:
    """
    Update the current service in the state.
    
    Args:
        state: Current state
        service_name: Name of the service to activate
        
    Returns:
        Updated state
    """
    state["current_service"] = service_name
    state["updated_at"] = datetime.utcnow().isoformat()
    
    return state


def set_error(state: AgentState, error_message: str) -> AgentState:
    """
    Set an error in the state.
    
    Args:
        state: Current state
        error_message: Error message
        
    Returns:
        Updated state
    """
    state["error"] = error_message
    state["updated_at"] = datetime.utcnow().isoformat()
    
    return state


def clear_error(state: AgentState) -> AgentState:
    """
    Clear any error in the state.
    
    Args:
        state: Current state
        
    Returns:
        Updated state
    """
    state["error"] = None
    state["updated_at"] = datetime.utcnow().isoformat()
    
    return state

# Made with Bob
