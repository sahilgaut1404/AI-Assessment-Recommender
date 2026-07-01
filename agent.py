from retriever import retrieve_assessments
from llm import generate_reply, compare_assessments,refine_recommendations
HIRING_KEYWORDS = [
    "developer",
    "engineer",
    "analyst",
    "manager",
    "sales",
    "java",
    "python",
    "sql",
    "tester",
    "role",
    "intern",
    "executive"
]
def is_refinement_query(message: str) -> bool:
    """
    Detect whether the user wants to refine the previous recommendation.
    """

    message = message.lower()

    refinement_words = [
        "also",
        "include",
        "instead",
        "add",
        "remove",
        "exclude",
        "only",
        "more",
        "less",
        "personality",
        "cognitive",
        "technical",
        "behavioral"
    ]

    return any(word in message for word in refinement_words)
def needs_clarification(user_message: str) -> bool:
    """
    Returns True if the user hasn't provided enough
    information to recommend assessments.
    """

    message = user_message.lower()

    if len(message.split()) < 4:
        return True

    # Generic requests
    vague_phrases = [
        "assessment",
        "need assessment",
        "recommend assessment",
        "test",
        "hire",
        "hiring"
    ]

    if any(phrase == message.strip() for phrase in vague_phrases):
        return True

    if not any(word in message for word in HIRING_KEYWORDS):
        return True

    return False
def is_comparison_query(message: str) -> bool:
    """
    Detect whether the user is asking to compare assessments.
    """

    message = message.lower()

    comparison_words = [
        "compare",
        "difference",
        "different",
        "vs",
        "versus"
    ]

    return any(word in message for word in comparison_words)
def is_out_of_scope(message: str) -> bool:
    """
    Returns True if the question is unrelated to SHL assessments.
    """

    message = message.lower()

    shl_keywords = [
        "assessment",
        "test",
        "candidate",
        "hiring",
        "recruitment",
        "developer",
        "engineer",
        "analyst",
        "manager",
        "personality",
        "cognitive",
        "behavioral",
        "behavioural",
        "java",
        "python",
        "sql",
        "sales",
        "leadership",
        "comparison",
        "compare",
        "difference"
    ]

    return not any(keyword in message for keyword in shl_keywords)

def chat(messages):

    user_context = "\n".join(
    message["content"]
    for message in messages
    if message["role"] == "user"
    )
    if is_out_of_scope(user_context):
        return {
            "reply": (
                "I'm designed to help with SHL assessment recommendations, "
                "comparisons, and hiring-related queries. "
                "Please ask a question related to SHL assessments."
            ),
            "recommendations": [],
            "end_of_conversation": False
        }

    if is_comparison_query(user_context):

        docs = retrieve_assessments(
        user_context,
        k=2
        )

        comparison = compare_assessments(
        user_context,
        docs
        )

        recommendations = [
        {
            "name": doc["name"],
            "url": doc["url"]
        }
        for doc in docs
        ]

        return {
        "reply": comparison,
        "recommendations": recommendations,
        "end_of_conversation": False
        }
    if is_refinement_query(user_context):

        docs = retrieve_assessments(
            user_context,
            k=5
        )

        reply = refine_recommendations(
            user_context,
            docs
        )

        recommendations = [
            {
                "name": doc["name"],
                "url": doc["url"]
            }
            for doc in docs
        ]

        return {
            "reply": reply,
            "recommendations": recommendations,
            "end_of_conversation": False
        }
    if needs_clarification(user_context):

        return {
            "reply": (
                "Could you tell me a little more about the role you're hiring for? "
                "For example, the job title, experience level, and whether you're looking "
                "to assess technical, cognitive, or personality skills."
            ),
            "recommendations": [],
            "end_of_conversation": False
        }

    results = retrieve_assessments(user_context)

    recommendations = []

    for doc in results:
        recommendations.append({
            "name": doc["name"],
            "url": doc["url"]
        })

    reply = generate_reply(
    user_query=user_context,
    retrieved_docs=results
    )

    return {
    "reply": reply,
    "recommendations": recommendations,
    "end_of_conversation": False
}