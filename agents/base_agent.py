class BaseAgent:
    """Base class for all agents in the agentic AI architecture.

    This class provides the fundamental structure and common functionalities
    that all specialized agents will inherit. It defines the basic lifecycle
    of an agent, including initialization, planning, execution, and learning.
    """

    def __init__(self, agent_id: str, config: dict = None):
        """
        Initializes the BaseAgent with a unique ID and configuration.

        Args:
            agent_id (str): A unique identifier for the agent.
            config (dict, optional): Configuration parameters for the agent.
                                     Defaults to None.
        """
        self.agent_id = agent_id
        self.config = config if config is not None else {}
        self.memory = None  # To be initialized by a MemoryManager
        self.tools = None   # To be initialized by a ToolRegistry

    def perceive(self, observation: any) -> None:
        """Processes observations from the environment.

        This method is responsible for taking raw environmental data and
        converting it into a format that the agent can use for reasoning
        and planning. It typically involves filtering, parsing, and
        interpreting the observation.

        Args:
            observation (any): Raw data received from the environment.
        """
        raise NotImplementedError("Subclasses must implement perceive method")

    def plan(self, goal: any) -> any:
        """Generates a plan to achieve a given goal.

        This method uses the agent's current knowledge, memory, and available
        tools to formulate a sequence of actions to reach the specified goal.

        Args:
            goal (any): The objective the agent needs to achieve.

        Returns:
            any: A structured plan or sequence of actions.
        """
        raise NotImplementedError("Subclasses must implement plan method")

    def execute(self, plan: any) -> any:
        """Executes the given plan.

        This method translates the abstract plan into concrete actions,
        invoking tools as necessary, and interacting with the environment.

        Args:
            plan (any): The plan to be executed.

        Returns:
            any: The outcome or result of the execution.
        """
        raise NotImplementedError("Subclasses must implement execute method")

    def learn(self, feedback: any) -> None:
        """Updates the agent's knowledge and behavior based on feedback.

        This method incorporates new information, successes, and failures
        into the agent's memory and potentially modifies its strategies
        or parameters for future interactions.

        Args:
            feedback (any): Information about the outcome of past actions or plans.
        """
        raise NotImplementedError("Subclasses must implement learn method")

    def run(self, initial_goal: any) -> any:
        """Starts the agent's operational loop.

        This method orchestrates the perceive-plan-execute-learn cycle
        until the initial goal is achieved or a termination condition is met.

        Args:
            initial_goal (any): The primary goal for the agent to pursue.

        Returns:
            any: The final result or status of the agent's operation.
        """
        raise NotImplementedError("Subclasses must implement run method")

    def _log(self, message: str) -> None:
        """Internal logging utility for agent activities.

        Args:
            message (str): The message to log.
        """
        print(f"[Agent {self.agent_id}] {message}")

