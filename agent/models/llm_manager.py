"""
Enhanced LLM Manager with LangChain integration.
"""

import yaml
from pathlib import Path
from typing import Optional, Dict, Any
from langchain_ollama import OllamaLLM as Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSerializable


class LLMManager:
    """
    Enhanced LLM manager with LangChain integration.
    Provides both direct Ollama access and LangChain chain building capabilities.
    """
    
    def __init__(self, model_config_name: str, base_url: str = "http://localhost:11434"):
        """
        Initialize LLM Manager.
        
        Args:
            model_config_name: Name of the model configuration file (with or without .yaml)
            base_url: Ollama server URL
        """
        # Ensure .yaml extension
        if not model_config_name.endswith(".yaml"):
            model_config_name += ".yaml"
        
        self.model_config_path = Path("agent/config") / model_config_name
        self.prompt_template_path = Path("agent/prompts") / model_config_name.replace(".yaml", "_templates.py")
        
        # Load configuration
        self.config = self._load_config()
        
        # Initialize Ollama client (direct access - backward compatible)
        import ollama
        self.client = ollama.Client(host=base_url)
        
        # Initialize LangChain Ollama wrapper
        self.llm = Ollama(
            model=self.config.get("model", "granite4:tiny-h"),
            base_url=base_url,
            temperature=self.config.get("temperature", 0.0),
        )
        
        self.base_url = base_url
    
    def _load_config(self) -> Dict[str, Any]:
        """Load model configuration from YAML file."""
        try:
            with open(self.model_config_path, "r") as f:
                config = yaml.safe_load(f)
            return config
        except FileNotFoundError:
            # Return default config if file not found
            return {
                    'model': 'granite4:tiny-h',
                    'prompt': '',  # Empty string
                    'stream': False,  # Boolean
                    'options': {
                        'temperature': 0.0,  # Float
                        'top_p': 0.9,        # Float
                        'top_k': 50,         # Integer
                        'repeat_penalty': 1.1,  # Float
                        'num_predict': 150,  # Integer
                        'seed': 42,          # Integer
                        'num_ctx': 10000     # Integer
                    }
                }
    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate text using direct Ollama client (backward compatible).
        
        Args:
            prompt: The prompt text
            **kwargs: Additional generation parameters
            
        Returns:
            Generated text
        """
        # Merge config with kwargs
        gen_config = {**self.config, **kwargs}
        gen_config["prompt"] = prompt

        try:
            response = self.client.generate(**gen_config)
            return response.get("response", "")
        except Exception as e:
            raise RuntimeError(f"Generation failed: {str(e)}")
    
    def invoke(self, prompt: str, **kwargs) -> str:
        """
        Generate text using LangChain Ollama wrapper.
        
        Args:
            prompt: The prompt text
            **kwargs: Additional generation parameters
            
        Returns:
            Generated text
        """
        try:
            return self.llm.invoke(prompt, **kwargs)
        except Exception as e:
            raise RuntimeError(f"Invocation failed: {str(e)}")
    

    def create_chain(self, prompt_template: str, **template_vars) -> RunnableSerializable:
        """
        Create a LangChain chain using LCEL (2025 Standard).
        
        Returns:
            A Runnable object that can be called with .invoke()
        """
        # 1. Create the prompt
        prompt = PromptTemplate.from_template(prompt_template)
        
        # 2. Add default values if provided
        if template_vars:
            prompt = prompt.partial(**template_vars)
            
        # 3. Construct the LCEL chain
        # We pipe the prompt to the model, and then to a string parser. 
        chain = prompt | self.llm | StrOutputParser()
        
        return chain

    
    def get_llm(self) -> Ollama:
        """
        Get the underlying LangChain Ollama instance.
        Useful for integration with LangGraph and other LangChain components.
        
        Returns:
            Ollama LLM instance
        """
        return self.llm
    
    def stream(self, prompt: str, **kwargs):
        """
        Stream generation tokens.
        
        Args:
            prompt: The prompt text
            **kwargs: Additional generation parameters
            
        Yields:
            Generated tokens
        """
        try:
            for chunk in self.llm.stream(prompt, **kwargs):
                yield chunk
        except Exception as e:
            raise RuntimeError(f"Streaming failed: {str(e)}")
    
    @property
    def model_name(self) -> str:
        """Get the current model name."""
        return self.config.get("model", "unknown")
    
    def __repr__(self) -> str:
        return f"LLMManager(model={self.model_name}, base_url={self.base_url})"
