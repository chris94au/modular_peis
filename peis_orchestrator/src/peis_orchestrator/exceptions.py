class PEISOrchestratorError(Exception):
    """Base exception for all orchestrator errors."""
    pass


class WorkflowStepError(PEISOrchestratorError):
    """Raised when a specific workflow pipeline step fails."""
    def __init__(self, step_name: str, message: str):
        self.step_name = step_name
        super().__init__(f"Workflow failed at step '{step_name}': {message}")


class WorkflowValidationError(PEISOrchestratorError):
    """Raised when request data validation fails."""
    pass
