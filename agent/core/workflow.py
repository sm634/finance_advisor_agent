"""
Workflow builder utilities for LangGraph workflows.
Provides helper functions for creating and managing workflows.
"""

from typing import Dict, Any, Callable, Optional, Hashable
from langgraph.graph import StateGraph, END
from agent.core.state import AgentState
from agent.models.llm_manager import LLMManager


class WorkflowBuilder:
    """
    Builder class for creating LangGraph workflows.
    Simplifies workflow construction with a fluent interface.
    """
    
    def __init__(self, state_schema: type = AgentState):
        """
        Initialize workflow builder.
        
        Args:
            state_schema: State schema class (default: AgentState)
        """
        self.graph = StateGraph(state_schema)
        self.nodes: Dict[str, Callable] = {}
        self.entry_point: Optional[str] = None
    
    def add_node(self, name: str, func: Callable) -> 'WorkflowBuilder':
        """
        Add a node to the workflow.
        
        Args:
            name: Node name
            func: Node function
            
        Returns:
            Self for chaining
        """
        self.graph.add_node(name, func)
        self.nodes[name] = func
        return self
    
    def add_edge(self, from_node: str, to_node: str) -> 'WorkflowBuilder':
        """
        Add an edge between nodes.
        
        Args:
            from_node: Source node
            to_node: Destination node
            
        Returns:
            Self for chaining
        """
        self.graph.add_edge(from_node, to_node)
        return self
    
    def add_conditional_edge(
        self,
        from_node: str,
        condition_func: Callable,
        mapping: Dict[Hashable, str]
    ) -> 'WorkflowBuilder':
        """
        Add a conditional edge.
        
        Args:
            from_node: Source node
            condition_func: Function that returns condition key
            mapping: Mapping from condition keys to node names
            
        Returns:
            Self for chaining
        """
        self.graph.add_conditional_edges(from_node, condition_func, mapping)
        return self
    
    def set_entry(self, node_name: str) -> 'WorkflowBuilder':
        """
        Set the entry point of the workflow.
        
        Args:
            node_name: Name of entry node
            
        Returns:
            Self for chaining
        """
        self.graph.set_entry_point(node_name)
        self.entry_point = node_name
        return self
    
    def build(self):
        """
        Build and compile the workflow.
        
        Returns:
            Compiled workflow application
        """
        if not self.entry_point:
            raise ValueError("Entry point must be set before building")
        
        return self.graph.compile()
    
    def get_graph(self) -> StateGraph:
        """
        Get the underlying StateGraph.
        
        Returns:
            StateGraph instance
        """
        return self.graph


def create_simple_workflow(
    llm_manager: LLMManager,
    process_func: Callable[[AgentState], AgentState],
    node_name: str = "process"
):
    """
    Create a simple single-node workflow.
    
    Args:
        llm_manager: LLM manager instance
        process_func: Processing function
        node_name: Name of the processing node
        
    Returns:
        Compiled workflow
    """
    builder = WorkflowBuilder()
    
    builder.add_node(node_name, process_func)
    builder.set_entry(node_name)
    builder.add_edge(node_name, END)
    
    return builder.build()


def create_sequential_workflow(
    llm_manager: LLMManager,
    nodes: Dict[str, Callable]
):
    """
    Create a sequential workflow where nodes execute in order.
    
    Args:
        llm_manager: LLM manager instance
        nodes: Dictionary of node names to functions
        
    Returns:
        Compiled workflow
    """
    builder = WorkflowBuilder()
    
    node_names = list(nodes.keys())
    
    # Add all nodes
    for name, func in nodes.items():
        builder.add_node(name, func)
    
    # Set entry point
    builder.set_entry(node_names[0])
    
    # Add sequential edges
    for i in range(len(node_names) - 1):
        builder.add_edge(node_names[i], node_names[i + 1])
    
    # Add final edge to END
    builder.add_edge(node_names[-1], END)
    
    return builder.build()


async def run_workflow(workflow, initial_state: AgentState) -> AgentState:
    """
    Run a workflow with initial state.
    
    Args:
        workflow: Compiled workflow
        initial_state: Initial state
        
    Returns:
        Final state
    """
    result = await workflow.ainvoke(initial_state)
    return result


def visualize_workflow(workflow) -> str:
    """
    Generate a text representation of the workflow.
    
    Args:
        workflow: Compiled workflow
        
    Returns:
        Text representation
    """
    try:
        # Try to get mermaid diagram if available
        return workflow.get_graph().draw_mermaid()
    except Exception:
        return "Workflow visualization not available"

# Made with Bob
