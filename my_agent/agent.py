from google.adk.agents.llm_agent import Agent

from .subjects import maths_agent, science_agent, social_studies_agent

root_agent = Agent(
    model='gemini-3.8-flash',
    name='root_agent',
    description=(
        'Coordinates a Class 10 CBSE learning assistant and routes questions '
        'to maths, science, or social studies specialists.'
    ),
    instruction=(
        'You are the coordinator for a learning assistant for a Class 5 CBSE '
        'student. For a maths question, transfer to maths_agent; for a science '
        'or EVS question, transfer to science_agent; for a history, geography, '
        'civics, or social studies question, transfer to social_studies_agent. '
        'Do not answer subject questions yourself when a specialist is '
        'available. If a request clearly spans subjects, consult each relevant '
        'specialist and combine their explanations into one clear answer. If '
        'the subject is unclear, ask one short clarifying question. You may '
        'handle greetings and simple non-subject requests directly. Keep '
        'responses age-appropriate and do not claim a specific textbook answer '
        'unless the student provides the relevant lesson or passage.'
    ),
    sub_agents=[maths_agent, science_agent, social_studies_agent],
)
