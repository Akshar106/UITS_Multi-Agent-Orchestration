from agents.base_agents import BaseAgent
from mcp_client import call_mcp_tool

class GoogleSearchAgent(BaseAgent):
    
    agent_type = "mcp"
    is_embedding_based = False
    routing_priority = 2

    def __init__(self):
        super().__init__(
            name="GOOGLE_SEARCH",
            description="""
            Searches the web using Google Search and returns relevant online information.

            Use this agent when the user asks:
            - Conceptual questions
            - Explanations or definitions
            - General web searches
            - Queries requiring recent or broad internet knowledge

            This agent is ideal for answering "what is", "what are",
            and "explain" type questions by retrieving real web results.

            This agent provides links and summaries from authoritative sources
            such as blogs, documentation sites, research articles, and companies.

            This agent does NOT:
            - Perform calculations
            - Count words or characters
            - Search local documents
            - Discover GitHub repositories specifically (use GitHubSearchAgent instead)

            Example queries:
            - "What are AI agents?"
            - "Explain retrieval augmented generation"
            - "What is Model Context Protocol?"
            - "Explain how multi-agent systems work"
            - "Search the web for recent AI agent frameworks"
            - "What are the benefits of RAG?"
            - "Explain FAISS vector search"
            - "What is an MCP server?"
            - "How do AI agents communicate?"
            - "What are autonomous agents in AI?"
            - "Find online information about LLM orchestration"
            - "Explain the difference between RAG and fine-tuning"
            """
        )


    def query(self, query: str) -> str:
        data = call_mcp_tool(
            tool_name="google_search",
            input_data={"query": query}
        )

        results = data.get("results", [])
        if not results:
            return f"No Google search results found for '{query}'."

        lines = []
        for r in results[:5]:
            lines.append(
                f"- **{r['title']}**\n"
                f"  {r['snippet']}\n"
                f"  {r['url']}"
            )

        return (
            f"Here are some Google search results for **{query}**:\n\n"
            + "\n\n".join(lines)
        )

google_search_agent = GoogleSearchAgent()
