""" Step 5: wrap the retriever as a tool the agent can call """
from langchain.tools import tool

def create_search_tool(retriever):
    """ Return @tool function that searches the HR Policy document."""

    @tool
    def search_hr_policy(question: str)->str:
        """
            Search the HR policy documents for relevant information based on the provided query.
        """
        matching_chunks = retriever.invoke(question)
        return "\n\n".join([chunk.page_content for chunk in matching_chunks])
    
    return search_hr_policy