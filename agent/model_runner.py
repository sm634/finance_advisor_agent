import ollama # we will use Ollama's local model runtime
import yaml


class LocalLLM:
    """
    A wrapper around Ollama's local model runtime.
    Given a model config name, this class loads the model config and initializes an Ollama client.
    It can be then used for LLM-related inference.
    """
    def __init__(self, model_config_name: str):
        
        # set proper model config path
        if not model_config_name.endswith(".yaml"):
            model_config_name += ".yaml"
        
        self.model_path = "agent/config/" + model_config_name
        self.prompt_template_path = "agent/prompts/" + model_config_name.replace(".yaml", "-templates.py")
        
        # Load the YAML config
        with open(self.model_path, "r") as f:
            config = yaml.safe_load(f)

        self.model_config = config
        self.client = ollama.Client()
    
    def generate(self, prompt_template: str) -> str:
        """Generate text using the local LLM model based on the provided prompt template.
        :param prompt_template: The prompt template to use for generation. Loaded from prompts reference folder.
        :return: Generated text from the model.
        """
        self.model_config["prompt"] = prompt_template

        resp = self.client.generate(**self.model_config)

        text = resp.response
        return text
    