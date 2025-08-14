# pstasks.py
from crewai import Task
from textwrap import dedent

class CustomTasks:
    def __tip_section(self):
        return "If you do your BEST WORK, you'll help the user achieve financial freedom!"

    def analyze_expenses(self, agent, expenses_text, month):
        return Task(
            description=dedent(f"""
                Analyze the user's expenses for {month}.
                
                Data provided:
                {expenses_text}
                
                Categorize the spending into groups such as food, utilities, entertainment, 
                transportation, and miscellaneous. Highlight top 3 spending categories 
                and provide cost-cutting suggestions.

                {self.__tip_section()}
            """),
            expected_output="Detailed expense report with categories, totals, and savings suggestions.",
            agent=agent
        )

    def create_savings_plan(self, agent):
        return Task(
            description=dedent(f"""
                Using the expense analysis results from Task 1, 
                create a realistic monthly savings and investment plan. 
                Suggest a budget split (needs, wants, savings/investments) 
                and recommend investment instruments based on risk tolerance.

                {self.__tip_section()}
            """),
            expected_output="Actionable savings and investment strategy with monthly targets.",
            agent=agent
        )
