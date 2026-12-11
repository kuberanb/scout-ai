
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate

from scout_ai.models.llm import get_llm
from scout_ai.schemas.research import ResearchPlan


load_dotenv()


def main() -> None:
    # Initialize the language model
    llm = get_llm()

    # Configure the model to return structured Pydantic output
    structured_llm = llm.with_structured_output(ResearchPlan)

    # Define the research planner prompt
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
                You are ScoutAI's research planner.

                Decide whether the user's question requires
                current or external research.

                If it asks about recent developments, current events,
                latest technologies, or information that may have changed,
                research is required.

                If it asks about stable general knowledge,
                research may not be necessary.

                Generate specific search queries when research is required.

                If research is not required, return an empty
                research_queries list.
                """,
            ),
            (
                "human",
                "{question}",
            ),
        ]
    )

    # Compose the prompt and structured model into a chain
    chain = prompt | structured_llm

    # Execute the chain
    result = chain.invoke(
        {
            "question": "What are the latest developments in agentic AI?"
        }
    )

    print(result)
    print(type(result))

    # Convert the Pydantic object into a Python dictionary
    print(result.model_dump())


if __name__ == "__main__":
    main()
