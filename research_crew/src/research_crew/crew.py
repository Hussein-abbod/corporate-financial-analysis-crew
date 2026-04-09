import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from research_crew.tools.custom_tool import fetch_stock_data, fetch_financial_statements

@CrewBase
class ResearchCrew():
    agents: list[BaseAgent]
    tasks: list[Task]
    
    # Configure Groq LLM as per the user's API Key and request
    llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=os.environ.get("GROQ_API_KEY"),
        temperature=0.2
    )

    @agent
    def data_gatherer(self) -> Agent:
        return Agent(
            config=self.agents_config['data_gatherer'],
            verbose=True,
            tools=[fetch_stock_data, fetch_financial_statements],
            max_iter=3,
            allow_delegation=False,
            respect_context_window=True,
            llm=self.llm
        )

    @agent
    def financial_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_analyst'],
            verbose=True,
            allow_delegation=False,
            respect_context_window=True,
            llm=self.llm
        )

    @agent
    def report_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['report_writer'],
            verbose=True,
            allow_delegation=False,
            respect_context_window=True,
            llm=self.llm
        )

    @task
    def gather_data(self) -> Task:
        return Task(config=self.tasks_config['gather_data'])
        
    @task
    def analyze_data(self) -> Task:
        return Task(config=self.tasks_config['analyze_data'])
        
    @task
    def generate_report(self) -> Task:
        return Task(
            config=self.tasks_config['generate_report']
        )

    @crew
    def crew(self) -> Crew:
        """Creates the ResearchCrew crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )