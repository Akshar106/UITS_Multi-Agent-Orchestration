from agents.base_agents import BaseAgent
from mcp_client import call_mcp_tool
from utils.query_sanitizer import extract_search_terms

class GitHubSearchAgent(BaseAgent):
    agent_type = "mcp"
    is_embedding_based = False
    routing_priority = 2

    def __init__(self):
        super().__init__(
            name="GITHUB_SEARCH",
            description="""
            Searches GitHub to find relevant open-source repositories based on a user query.

            Use this agent when the user is looking for:
            - GitHub repositories
            - Open-source projects
            - Codebases related to a specific topic
            - Libraries, frameworks, or tools hosted on GitHub

            This agent is designed specifically for discovering repositories
            and does NOT answer conceptual questions or explanations.
            It returns real, up-to-date repository information from GitHub.

            This agent should be used when the user intent is to FIND or DISCOVER
            code projects, not to explain concepts.

            This agent does NOT:
            - Explain what a concept is
            - Summarize documentation
            - Answer theoretical questions
            - Perform code analysis

            Example queries:
            - "Find a GitHub repository for multi-agent systems"
            - "Show me open source projects for vector search"
            - "Search GitHub for FAISS repositories"
            - "Find GitHub repos related to LLM agents"
            - "Open source repositories for RAG systems"
            - "Find GitHub projects for AI agents"
            - "GitHub repository for multi-agent orchestration"
            - "Search GitHub for autonomous agent frameworks"
            - "Open source code for retrieval augmented generation"
            - "Find GitHub repos implementing MCP servers"
            - "Show me popular GitHub repos for AI tooling"
            - "GitHub projects related to large language models"
            """
        )


    def query(self, query: str) -> str:
        search_query = extract_search_terms(query)

        data = call_mcp_tool(
            tool_name="github_search",
            input_data={"query": search_query}
        )

        repos = data.get("repositories", [])
        if not repos:
            return f"No GitHub repositories found for '{search_query}'."

        lines = []
        for repo in repos[:5]:
            lines.append(
                f"- **{repo['name']}** ({repo['stars']}⭐)\n"
                f"  {repo['description']}\n"
                f"  {repo['url']}"
            )

        return (
            f"Here are some GitHub repositories related to **{search_query}**:\n\n"
            + "\n\n".join(lines)
        )

github_search_agent = GitHubSearchAgent()