from agno.agent import Agent
from agno.models.google import Gemini


agent = Agent(
    model = Gemini(id = 'gemini-2.0-flash-001'),
    add_history_to_context=True,
    markdown=True
)

agent.print_response('What is the meaning of API', stream=True)


