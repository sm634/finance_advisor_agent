"""
Base Agent class for Finance Advisor Agent.
Migrated and enhanced from agent/agent_core.py
"""

import asyncio
from typing import Any, Dict, Optional
from abc import ABC, abstractmethod

from agent.models.llm_manager import LLMManager
from agent.core.state import AgentState, add_message


class BaseAgent(ABC):
    """
    Abstract base class for all agents in the system.
    Provides common functionality and interface for agent implementations.
    """
    
    def __init__(
        self,
        llm_manager: LLMManager,
        agent_name: str,
        agent_description: str = ""
    ):
        """
        Initialize base agent.
        
        Args:
            llm_manager: LLM manager instance
            agent_name: Name of the agent
            agent_description: Description of agent's purpose
        """
        self.llm = llm_manager
        self.name = agent_name
        self.description = agent_description
    
    @abstractmethod
    async def process(self, state: AgentState) -> AgentState:
        """
        Process the current state and return updated state.
        Must be implemented by subclasses.
        
        Args:
            state: Current agent state
            
        Returns:
            Updated agent state
        """
        pass
    
    async def invoke(self, user_input: str) -> str:
        """
        Simple invocation for backward compatibility.
        
        Args:
            user_input: User's input text
            
        Returns:
            Agent's response
        """
        prompt = f"User: {user_input}\nAssistant:"
        return self.llm.generate(prompt)
    
    def _create_prompt(self, template: str, **kwargs) -> str:
        """
        Create a prompt from template and variables.
        
        Args:
            template: Prompt template string
            **kwargs: Template variables
            
        Returns:
            Formatted prompt
        """
        try:
            return template.format(**kwargs)
        except KeyError as e:
            raise ValueError(f"Missing template variable: {e}")
    
    async def _call_llm(self, prompt: str, **kwargs) -> str:
        """
        Call LLM with error handling.
        
        Args:
            prompt: Prompt text
            **kwargs: Additional LLM parameters
            
        Returns:
            LLM response
        """
        try:
            return self.llm.generate(prompt, **kwargs)
        except Exception as e:
            raise RuntimeError(f"LLM call failed in {self.name}: {str(e)}")
    
    def _add_response(self, state: AgentState, content: str, metadata: Optional[Dict[str, Any]] = None) -> AgentState:
        """
        Add agent response to state.
        
        Args:
            state: Current state
            content: Response content
            metadata: Optional metadata
            
        Returns:
            Updated state
        """
        return add_message(state, role="assistant", content=content, metadata=metadata)
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"


class SimpleAgent(BaseAgent):
    """
    Simple agent implementation for basic query-response interactions.
    Backward compatible with the original Agent class.
    """
    
    def __init__(self, llm_manager: LLMManager):
        super().__init__(
            llm_manager=llm_manager,
            agent_name="SimpleAgent",
            agent_description="Basic query-response agent"
        )
    
    async def process(self, state: AgentState) -> AgentState:
        """
        Process user query and generate response.
        
        Args:
            state: Current state
            
        Returns:
            Updated state with response
        """
        # Get the latest user message
        user_message = state["current_query"]
        
        # Generate response
        prompt = f"User: {user_message}\nAssistant:"
        response = await self._call_llm(prompt)
        
        # Add response to state
        state = self._add_response(state, response)
        
        return state
    
    def run_sync(self):
        """
        Run interactive loop (backward compatible).
        """
        loop = asyncio.get_event_loop()
        try:
            print(f"{self.name} started. Type 'exit' or 'quit' to stop.")
            while True:
                user_input = input("You: ")
                if user_input.lower() in ("exit", "quit"):
                    break
                
                response = loop.run_until_complete(self.invoke(user_input))
                print(f"Assistant: {response}")
        finally:
            loop.close()


class ToolCallingAgent(BaseAgent):
    """
    Agent with tool calling capabilities.
    Can call external tools/APIs as needed.
    """
    
    def __init__(
        self,
        llm_manager: LLMManager,
        agent_name: str = "ToolCallingAgent",
        tools: Optional[Dict[str, Any]] = None
    ):
        super().__init__(
            llm_manager=llm_manager,
            agent_name=agent_name,
            agent_description="Agent with tool calling capabilities"
        )
        self.tools = tools or {}
    
    async def process(self, state: AgentState) -> AgentState:
        """
        Process with tool calling support.
        
        Args:
            state: Current state
            
        Returns:
            Updated state
        """
        user_message = state["current_query"]
        
        # Determine if tool call is needed
        tool_decision_prompt = f"""
        User query: {user_message}
        
        Available tools: {list(self.tools.keys())}
        
        Should a tool be called? If yes, which one? Respond with tool name or 'none'.
        """
        
        tool_name = await self._call_llm(tool_decision_prompt)
        tool_name = tool_name.strip().lower()
        
        if tool_name != "none" and tool_name in self.tools:
            # Call tool
            tool_result = await self._call_tool(tool_name, {"query": user_message})
            
            # Generate response with tool result
            response_prompt = f"""
            User query: {user_message}
            Tool result: {tool_result}
            
            Provide a helpful response based on the tool result.
            """
            response = await self._call_llm(response_prompt)
        else:
            # Direct response without tool
            response = await self._call_llm(f"User: {user_message}\nAssistant:")
        
        state = self._add_response(state, response)
        return state
    
    async def _call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Any:
        """
        Call a registered tool.
        
        Args:
            tool_name: Name of the tool
            arguments: Tool arguments
            
        Returns:
            Tool result
        """
        if tool_name not in self.tools:
            raise ValueError(f"Tool {tool_name} not found")
        
        tool = self.tools[tool_name]
        
        if asyncio.iscoroutinefunction(tool):
            return await tool(**arguments)
        else:
            return tool(**arguments)
    
    def register_tool(self, name: str, tool_func: Any):
        """
        Register a new tool.
        
        Args:
            name: Tool name
            tool_func: Tool function (sync or async)
        """
        self.tools[name] = tool_func
