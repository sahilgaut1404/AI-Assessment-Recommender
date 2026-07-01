from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
load_dotenv()
from prompt import SYSTEM_PROMPT

llm = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", "{input}")
    ]
)

chain = prompt | llm


def generate_reply(user_query, retrieved_docs):

    context = "\n\n".join(
        doc["content"] for doc in retrieved_docs
    )

    input_text = f"""
User Requirement:
{user_query}

Retrieved SHL Assessments:
{context}

Instructions:
- Recommend only from the retrieved assessments.
- Explain briefly why each assessment fits.
- Mention the assessment names exactly as provided.
- Do not invent URLs or assessments.
"""

    try:
        response = chain.invoke(
            {
                "input": input_text
            }
        )

        return response.content

    except Exception as e:
        return f"Error generating response: {str(e)}"
    
def compare_assessments(user_query, retrieved_docs):

    context = "\n\n".join(
        doc["content"]
        for doc in retrieved_docs
    )

    prompt = f"""
    User Question:
    {user_query}

    Retrieved SHL Assessments:

    {context}

    Compare these assessments.

    Explain:

    1. Purpose
    2. Skills measured
    3. Best use case
    4. Which hiring situation each assessment fits

    Use only the retrieved information.
    Do not invent anything.
    """

    response = chain.invoke(
            {
                "input": prompt
            }
        )

    return response.content
def refine_recommendations(user_query, retrieved_docs):

    context = "\n\n".join(
        doc["content"]
        for doc in retrieved_docs
    )

    prompt = f"""
Conversation:
{user_query}

Retrieved SHL Assessments:

{context}

The user wants to refine the previous recommendation.

Update the recommendations based on the new request.

Recommend only from the retrieved assessments.

Explain why the updated assessments fit.

Do not invent assessment names.
"""

    response = chain.invoke(
        {
            "input": prompt
        }
    )

    return response.content