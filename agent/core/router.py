"""
Router Agent using LangGraph for multi-agent orchestration.
Routes user queries to appropriate services.
"""

from typing import Literal, Optional
from langgraph.graph import StateGraph, END
from agent.models.llm_manager import LLMManager
from agent.core.state import AgentState, add_message, update_service
from agent.core.base_agent import BaseAgent
from agent.prompts.router_prompts import get_routing_prompt, SERVICE_DESCRIPTIONS


class RouterAgent(BaseAgent):
    """
    Router agent that determines which service should handle a user query.
    Uses LangGraph for workflow orchestration.
    """
    
    def __init__(self, llm_manager: LLMManager):
        super().__init__(
            llm_manager=llm_manager,
            agent_name="RouterAgent",
            agent_description="Routes queries to appropriate services"
        )
        
        # Load service descriptions from prompts module
        self.services = SERVICE_DESCRIPTIONS
    
    async def process(self, state: AgentState) -> AgentState:
        """
        Route the query to appropriate service.
        
        Args:
            state: Current state
            
        Returns:
            Updated state with service selection
        """
        user_query = state["current_query"]
        
        # Get routing prompt from prompts module
        routing_prompt = get_routing_prompt(user_query)
        
        # Get service decision from LLM
        service_name = await self._route_query(routing_prompt)
        
        # Update state with selected service
        state = update_service(state, service_name)
        state["next_agent"] = service_name
        
        # Add routing decision to messages
        routing_message = f"Routing to {service_name} service"
        state = add_message(
            state,
            role="assistant",
            content=routing_message,
            metadata={"type": "routing", "service": service_name}
        )
        
        return state
    
    async def _route_query(self, prompt: str) -> str:
        """
        Determine which service should handle the query.
        
        Args:
            prompt: Routing prompt
            
        Returns:
            Service name
        """
        response = await self._call_llm(prompt)
        service = response.strip().lower()
        
        # Validate service name
        if service not in self.services:
            # Default to spending_tracker if unclear
            return "spending_tracker"
        
        return service
    
    def should_continue(self, state: AgentState) -> Literal["spending_tracker", "whatif_analyzer", "financial_planner", "end"]:
        """
        Determine next node in the graph.
        
        Args:
            state: Current state
            
        Returns:
            Next node name
        """
        if state.get("error"):
            return "end"
        
        next_agent = state.get("next_agent")
        
        if next_agent in self.services:
            # Type cast to satisfy the Literal return type
            return next_agent  # type: ignore[return-value]
        
        return "end"


def create_router_workflow(llm_manager: LLMManager) -> StateGraph:
    """
    Create the main router workflow using LangGraph.
    
    Args:
        llm_manager: LLM manager instance
        
    Returns:
        StateGraph workflow
    """
    # Initialize router
    router = RouterAgent(llm_manager)
    
    # Create workflow graph
    workflow = StateGraph(AgentState)
    
    # Add router node
    workflow.add_node("router", router.process)
    
    # Placeholder nodes for services (to be implemented in later phases)
    async def spending_tracker_node(state: AgentState) -> AgentState:
        """Placeholder for spending tracker service."""
        state = add_message(
            state,
            role="assistant",
            content="Spending Tracker service (to be implemented in Phase 3)",
            metadata={"service": "spending_tracker", "status": "placeholder"}
        )
        return state
    
    async def whatif_analyzer_node(state: AgentState) -> AgentState:
        """Placeholder for what-if analyzer service."""
        state = add_message(
            state,
            role="assistant",
            content="What-If Analyzer service (to be implemented in Phase 4)",
            metadata={"service": "whatif_analyzer", "status": "placeholder"}
        )
        return state
    
    async def financial_planner_node(state: AgentState) -> AgentState:
        """Placeholder for financial planner service."""
        state = add_message(
            state,
            role="assistant",
            content="Financial Planner service (to be implemented in Phase 5)",
            metadata={"service": "financial_planner", "status": "placeholder"}
        )
        return state
    
    # Add service nodes
    workflow.add_node("spending_tracker", spending_tracker_node)
    workflow.add_node("whatif_analyzer", whatif_analyzer_node)
    workflow.add_node("financial_planner", financial_planner_node)
    
    # Set entry point
    workflow.set_entry_point("router")
    
    # Add conditional edges from router to services
    workflow.add_conditional_edges(
        "router",
        router.should_continue,
        {
            "spending_tracker": "spending_tracker",
            "whatif_analyzer": "whatif_analyzer",
            "financial_planner": "financial_planner",
            "end": END
        }
    )
    
    # Add edges from services to end
    workflow.add_edge("spending_tracker", END)
    workflow.add_edge("whatif_analyzer", END)
    workflow.add_edge("financial_planner", END)
    
    return workflow


async def route_query(llm_manager: LLMManager, user_query: str, user_id: Optional[str] = None) -> AgentState:
    """
    Convenience function to route a query through the workflow.
    
    Args:
        llm_manager: LLM manager instance
        user_query: User's query
        user_id: Optional user ID
        
    Returns:
        Final state after routing
    """
    from agent.core.state import create_initial_state
    
    # Create workflow
    workflow = create_router_workflow(llm_manager)
    app = workflow.compile()
    
    # Create initial state
    initial_state = create_initial_state(user_query, user_id=user_id)
    
    # Run workflow
    final_state = await app.ainvoke(initial_state)
    
    # Type cast since LangGraph's ainvoke returns dict[str, Any]
    return final_state  # type: ignore[return-value]

# Made with Bob
