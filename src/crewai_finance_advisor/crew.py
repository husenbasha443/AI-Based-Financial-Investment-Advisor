from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class CrewaiFinanceAdvisor():
    """CrewaiFinanceAdvisor crew"""

    agents: List[BaseAgent]
    tasks: List[Task]
    
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def market_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['market_analyst'], 
            verbose=True
        )

    @agent
    def risk_assessor(self) -> Agent:
        return Agent(
            config=self.agents_config['risk_assessor'], 
            verbose=True
        )
    @agent
    def investment_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['investment_advisor'], 
            verbose=True
        )
        
    @task
    def analyze_market(self) -> Task:
        return Task(
            config=self.tasks_config['analyze_market'], 
        )

    @task
    def assess_risk(self) -> Task:
        return Task(
            config=self.tasks_config['assess_risk'], 
            
        )
        
    @task
    def recommend_investment(self) -> Task:
        return Task(
            config=self.tasks_config['recommend_investment'], 
            output_file='blogs/report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CrewaiFinanceAdvisor crew"""

        return Crew(
            agents=self.agents, 
            tasks=self.tasks,
            verbose=True,
            trace=True,
            process=Process.sequential,
        )
