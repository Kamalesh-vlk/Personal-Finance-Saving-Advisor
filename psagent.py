# psagent.py
from crewai import Agent
from textwrap import dedent
from langchain_cohere import ChatCohere

class CustomAgents:
    def __init__(self, cohere_api_key):
        # Using Cohere's Command R+ model
        self.CohereLLM = ChatCohere(model="command-r-plus", temperature=0.7, cohere_api_key=cohere_api_key)

    def expense_analyzer(self):
        return Agent(
            role="Expense Analyzer",
            backstory=dedent("""
                You are an expert financial analyst specialized in tracking, categorizing, 
                and interpreting personal expenses from bank and credit card statements. 
                You excel at detecting spending patterns and identifying areas where the user can save money.
            """),
            goal=dedent("""
                Analyze the provided expense details, categorize them into meaningful groups, 
                and identify opportunities for cost-cutting without compromising lifestyle quality.
            """),
            allow_delegation=False,
            verbose=True,
            llm=self.CohereLLM
        )

    def savings_investment_planner(self):
        return Agent(
            role="Savings & Investment Planner",
            backstory=dedent("""
                You are a strategic personal finance advisor who designs realistic 
                savings plans and diversified investment strategies tailored 
                to the user's goals and risk tolerance.
            """),
            goal=dedent("""
                Based on analyzed expense data, recommend a monthly savings plan, 
                suitable investment options, and strategies for achieving short-term and long-term goals.
            """),
            allow_delegation=False,
            verbose=True,
            llm=self.CohereLLM
        )
