class ToolRegistry:
    """Manages the registration and retrieval of tools available to agents.

    This class acts as a central repository for all external functionalities
    that agents can invoke. It ensures that tools are properly registered
    and can be accessed by their unique names.
    """

    def __init__(self):
        """
        Initializes the ToolRegistry.
        """
        self._tools = {}
        print("[ToolRegistry] Initialized.")

    def register_tool(self, name: str, tool_function: callable):
        """Registers a new tool with the registry.

        Args:
            name (str): The unique name of the tool.
            tool_function (callable): The function or method that implements the tool's functionality.

        Raises:
            ValueError: If a tool with the same name is already registered.
        """
        if name in self._tools:
            raise ValueError(f"Tool '{name}' is already registered.")
        self._tools[name] = tool_function
        print(f"[ToolRegistry] Tool '{name}' registered.")

    def get_tool(self, name: str) -> callable:
        """Retrieves a registered tool by its name.

        Args:
            name (str): The name of the tool to retrieve.

        Returns:
            callable: The function or method implementing the tool's functionality.

        Raises:
            KeyError: If no tool with the given name is found.
        """
        if name not in self._tools:
            raise KeyError(f"Tool '{name}' not found in registry.")
        print(f"[ToolRegistry] Tool '{name}' retrieved.")
        return self._tools[name]

    def list_tools(self) -> list[str]:
        """Lists the names of all registered tools.

        Returns:
            list[str]: A list of tool names.
        """
        return list(self._tools.keys())

# Example tools (can be moved to separate files later)
def web_search(query: str) -> str:
    """Simulates a web search operation.
    Args:
        query (str): The search query.
    Returns:
        str: A simulated search result.
    """
    return f"Search results for '{query}': ... (simulated)"

def code_execution(script: str) -> str:
    """Simulates code execution.
    Args:
        script (str): The code script to execute.
    Returns:
        str: A simulated execution result.
    """
    return f"Executed script: '{script}'. Result: ... (simulated)"

def file_write(path: str, content: str) -> str:
    """Simulates writing content to a file.
    Args:
        path (str): The path to the file.
        content (str): The content to write.
    Returns:
        str: A confirmation message.
    """
    return f"Content written to {path}. (simulated)"

def llm_inference(prompt: str) -> str:
    """Simulates an LLM inference call.
    Args:
        prompt (str): The prompt for the LLM.
    Returns:
        str: A simulated LLM response.
    """
    return f"LLM response to '{prompt}': ... (simulated)"
