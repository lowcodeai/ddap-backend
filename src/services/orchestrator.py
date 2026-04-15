from src.agents import problem_definition

class MultiAgentOrchestrator:

    def execute(self, message: str) -> str:

        respone = problem_definition.problem_chat(message)

        return respone
