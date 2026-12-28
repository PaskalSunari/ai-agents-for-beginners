
import asyncio

from agent_framework import tool
from agent_framework.ollama import OllamaChatClient


# ==========================================
# TOOL 1: RETRIEVE SALES DATA
# ==========================================

@tool
def retrieve_tool(quarter: str) -> str:
    """Retrieve sales data for a specific quarter."""

    print(f"\n[Tool] Retrieving sales data for {quarter}...")

    return """
    Q4 Sales Data:
    October: 50000
    November: 65000
    December: 85000
    """


# ==========================================
# TOOL 2: ANALYZE SALES DATA
# ==========================================

@tool
def analyze_tool(data: str) -> str:
    """Analyze the retrieved sales data."""

    print("\n[Tool] Analyzing sales data...")

    return """
    Sales Analysis:

    Total Revenue: $200,000

    October: $50,000
    November: $65,000
    December: $85,000

    Insights:
    - Sales increased every month.
    - December had the highest revenue.
    - Revenue increased by 70% from October to December.
    """


# ==========================================
# MAIN: MULTI-AGENT WORKFLOW
# ==========================================

async def main():

    # Connect to local Ollama model
    provider = OllamaChatClient(
        model="llama3.2"
    )

    # ======================================
    # AGENT 1: DATA RETRIEVAL
    # ======================================

    agent_retrieve = provider.as_agent(
        name="dataretrieval",
        instructions="""
        You are a Data Retrieval Agent.

        Your responsibility is to retrieve sales data.

        When the user requests sales data,
        use the retrieve_tool.

        Return the retrieved data clearly.
        """,
        tools=[retrieve_tool],
    )

    # ======================================
    # AGENT 2: DATA ANALYSIS
    # ======================================

    agent_analyze = provider.as_agent(
        name="dataanalysis",
        instructions="""
        You are a Data Analysis Agent.

        Your responsibility is to analyze sales data.

        Use the analyze_tool to analyze the
        data provided to you.

        Present the analysis and insights clearly.
        """,
        tools=[analyze_tool],
    )

    # ======================================
    # STEP 1: EXECUTE RETRIEVAL AGENT
    # ======================================

    print("\n===================================")
    print("       DATA RETRIEVAL AGENT")
    print("===================================")

    retrieval_result = await agent_retrieve.run(
        "Retrieve sales data for Q4."
    )

    print("\nRetrieved Data:")
    print(retrieval_result.text)

    # ======================================
    # STEP 2: EXECUTE ANALYSIS AGENT
    # ======================================

    print("\n===================================")
    print("        DATA ANALYSIS AGENT")
    print("===================================")

    analysis_result = await agent_analyze.run(
        f"""
        Analyze the following retrieved sales data:

        {retrieval_result.text}
        """
    )

    print("\nAnalysis Result:")
    print(analysis_result.text)

    # ======================================
    # WORKFLOW COMPLETED
    # ======================================

    print("\n===================================")
    print("       WORKFLOW COMPLETED")
    print("===================================")


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    asyncio.run(main())
