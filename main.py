from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent
from agents.evaluator_agent import EvaluatorAgent
from tools.tool_registry import ToolRegistry, web_search, code_execution, file_write, llm_inference
from memory.memory_manager import MemoryManager
from orchestrator.orchestrator import Orchestrator

def main():
    """Main entry point for demonstrating the agentic AI architecture.

    This function initializes the core components of the agentic AI system,
    sets up a simple workflow, and demonstrates the interaction between
    different agents and modules.
    """
    print("\n--- Initializing Agentic AI Architecture Components ---")

    # 1. Initialize Tool Registry and register tools
    tool_registry = ToolRegistry()
    tool_registry.register_tool("web_search", web_search)
    tool_registry.register_tool("code_execution", code_execution)
    tool_registry.register_tool("file_write", file_write)
    tool_registry.register_tool("llm_inference", llm_inference)

    # 2. Initialize Memory Manager
    memory_manager = MemoryManager()
    # Example: Add some initial long-term memory
    memory_manager.add_long_term_memory("project_goal", "Develop a robust agentic AI architecture.")

    # 3. Initialize Agents
    planner_agent = PlannerAgent("planner_001")
    executor_agent = ExecutorAgent("executor_001", tool_registry)
    evaluator_agent = EvaluatorAgent("evaluator_001")

    # 4. Initialize Orchestrator and register agents
    agent_registry = {
        planner_agent.agent_id: planner_agent,
        executor_agent.agent_id: executor_agent,
        evaluator_agent.agent_id: evaluator_agent,
    }
    orchestrator = Orchestrator(agent_registry)

    print("\n--- Demonstrating a Simple Agent Workflow ---")

    # Define a high-level goal
    high_level_goal = "Research and summarize the latest advancements in quantum computing."
    print(f"\nOrchestrator received high-level goal: \"{high_level_goal}\"\n")

    # Step 1: Planner Agent plans the task
    print("Orchestrator delegating planning to PlannerAgent...")
    plan_output = orchestrator.delegate_task(
        task=high_level_goal,
        target_agent_id=planner_agent.agent_id
    )
    print(f"PlannerAgent generated plan: {plan_output}\n")

    # Simulate a more concrete plan for execution
    simulated_plan = [
        {"action": "gather_information", "tool": "web_search", "query": "latest quantum computing advancements 2026"},
        {"action": "analyze_information", "tool": "llm_inference", "prompt": "Summarize key findings from search results"},
        {"action": "save_summary", "tool": "file_write", "path": "quantum_computing_summary.md", "content": "[LLM Summary Placeholder]"}
    ]

    # Step 2: Executor Agent executes the plan
    print("Orchestrator delegating execution to ExecutorAgent...")
    execution_results = orchestrator.delegate_task(
        task=simulated_plan,
        target_agent_id=executor_agent.agent_id
    )
    print(f"ExecutorAgent completed with results: {execution_results}\n")

    # Step 3: Evaluator Agent evaluates the outcome
    print("Orchestrator delegating evaluation to EvaluatorAgent...")
    # Assuming the last step of execution_results contains the final outcome
    final_outcome = execution_results[-1].get("result") if execution_results else "no_result"
    evaluation_report = orchestrator.delegate_task(
        task={"outcome": final_outcome, "expected_result": "Content written to quantum_computing_summary.md. (simulated)"},
        target_agent_id=evaluator_agent.agent_id
    )
    print(f"EvaluatorAgent generated report: {evaluation_report}\n")

    # Example of memory usage
    memory_manager.add_short_term_memory("User asked about quantum computing.")
    print(f"Recent memory: {memory_manager.get_short_term_memory()}\n")

    print("--- Agentic AI Architecture Demonstration Complete ---")

if __name__ == "__main__":
    main()
