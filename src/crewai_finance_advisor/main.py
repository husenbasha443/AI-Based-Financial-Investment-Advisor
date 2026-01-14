from crewai_finance_advisor.crew import CrewaiFinanceAdvisor


def run():
    """
    Run the AI-Based Financial Investment Advisor crew.
    """
    # inputs = {
    #     "topic": "nippon india silver etf fof fund direct - growth",
    #     "market_type": "Stock Market",
    #     "investment_goal": "Long-term wealth creation",
    #     "risk_profile": "Very High"
    # }
    
    inputs = {
    "query": "I earn ₹40,000 per month and want to save for the future."
    }


    try:
        CrewaiFinanceAdvisor().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(
            f"An error occurred while running the Financial Investment Advisor crew: {e}"
        )


if __name__ == "__main__":
    run()
