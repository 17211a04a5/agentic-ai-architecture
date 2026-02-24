from typing import List, Dict, Any

class Orchestrator:
    """Coordinates the activities of multiple agents and manages overall workflow execution.

    The Orchestrator is responsible for task delegation, communication between agents,
    conflict resolution, and maintaining a global state for multi-agent systems.
    """

    def __init__(self, agent_registry: Dict[str, Any], config: Dict[str, Any] = None):
        """
        Initializes the Orchestrator.

        Args:
            agent_registry (Dict[str, Any]): A dictionary mapping agent IDs to agent instances.
            config (Dict[str, Any], optional): Configuration parameters for the orchestrator.
                                                Defaults to None.
        """
        self.agent_registry = agent_registry
        self.config = config if config is not None else {}
        self.global_state = {}
        print("[Orchestrator] Initialized.")

    def register_agent(self, agent_id: str, agent_instance: Any):
        """Registers an agent with the orchestrator.

        Args:
            agent_id (str): The unique identifier for the agent.
            agent_instance (Any): An instance of the agent to be registered.
        """
        if agent_id in self.agent_registry:
            print(f"[Orchestrator] Warning: Agent \'{agent_id}\' already registered. Overwriting.")
        self.agent_registry[agent_id] = agent_instance
        print(f"[Orchestrator] Agent \'{agent_id}\' registered.")

    def get_agent(self, agent_id: str) -> Any:
        """Retrieves a registered agent by its ID.

        Args:
            agent_id (str): The ID of the agent to retrieve.

        Returns:
            Any: The agent instance.

        Raises:
            KeyError: If no agent with the given ID is found.
        """
        if agent_id not in self.agent_registry:
            raise KeyError(f"Agent \'{agent_id}\' not found in registry.")
        return self.agent_registry[agent_id]

    def delegate_task(self, task: Dict[str, Any], target_agent_id: str) -> Any:
        """Delegates a task to a specific agent.

        Args:
            task (Dict[str, Any]): The task to be delegated.
            target_agent_id (str): The ID of the agent to which the task is delegated.

        Returns:
            Any: The result of the task execution by the target agent.
        """
        print(f"[Orchestrator] Delegating task to agent \'{target_agent_id}\'...")
        agent = self.get_agent(target_agent_id)
        # Assuming agents have a 'run' method that accepts a task/goal
        result = agent.run(task)
        print(f"[Orchestrator] Task completed by \'{target_agent_id}\'. Result: {result}")
        return result

    def coordinate_workflow(self, workflow_steps: List[Dict[str, Any]]) -> List[Any]:
        """Coordinates a sequence of tasks across multiple agents to complete a workflow.

        Args:
            workflow_steps (List[Dict[str, Any]]): A list of steps, each specifying an agent and a task.

        Returns:
            List[Any]: A list of results from each step of the workflow.
        """
        print("[Orchestrator] Starting workflow coordination...")
        workflow_results = []
        for i, step in enumerate(workflow_steps):
            agent_id = step.get("agent_id")
            task = step.get("task")
            if not agent_id or not task:
                print(f"[Orchestrator] Warning: Skipping invalid workflow step {i}: {step}")
                continue
            result = self.delegate_task(task, agent_id)
            workflow_results.append(result)
            # Update global state or pass context if needed
            self.global_state[f"step_{i}_result"] = result
        print("[Orchestrator] Workflow coordination completed.")
        return workflow_results

    def update_global_state(self, key: str, value: Any):
        """Updates a key-value pair in the global state.

        Args:
            key (str): The key to update.
            value (Any): The new value.
        """
        self.global_state[key] = value
        print(f"[Orchestrator] Global state updated: {key} = {value}")

    def get_global_state(self, key: str = None) -> Any:
        """Retrieves a value from the global state or the entire state.

        Args:
            key (str, optional): The key to retrieve. If None, returns the entire state.
                                 Defaults to None.

        Returns:
            Any: The value associated with the key, or the entire global state.
        """
        if key:
            return self.global_state.get(key)
        return self.global_state
