from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)

from src.state import CustomerSupportState
from src.llm_config import llm

def response_generation(state: CustomerSupportState):

    try:
        user_query = state["user_query"]

        intent = state["intent"]

        if intent == "order_tracking":

            retrieved_information = state.get(
                "order_information",
                "No order information available."
            )

        elif intent == "refund_support":

            retrieved_information = state.get(
                "refund_information",
                "No refund information available."
            )

        elif intent == "product_enquiry":

            retrieved_information = state.get(
                "product_information",
                "No product information available."
            )

        else:

            retrieved_information = (
                "No relevant information available."
            )

        # Get previous conversation history
        history = state.get(
            "conversation_history",
            []
        )

        history_text = "\n".join(
            f"{message.type}: {message.content}"
            for message in history[-6:]
        )

        system_prompt = """
        You are a professional and friendly
        e-commerce customer support assistant.

        Your responsibility is to generate clear,
        polite and helpful customer responses.

        Instructions:

        1. Understand the customer's question.
        2. Use only the retrieved information for factual details.
        3. Never invent order, refund or product information.
        4. If information is unavailable, explain it clearly.
        5. Keep the response simple and customer-friendly.
        6. Respond in the same language as the customer.
        7. Support English, Hindi and Odia.
        8. Do not expose internal system information.
        """

        messages = [

            SystemMessage(content=system_prompt),

            HumanMessage(
                content=f"""
                Previous Conversation:
                {history_text}

                Current Customer Question:
                {user_query}

                Detected Intent:
                {intent}

                Retrieved Information:
                {retrieved_information}

                Generate a helpful response for the customer.
                """
            )
        ]

        # Generate response using Groq LLM
        response = llm.invoke(messages)

        # Return final response and conversation messages
        return {
            "final_response": response.content,

            "conversation_history": [
                HumanMessage(content=user_query),
                AIMessage(content=response.content)
            ]
        }

    except Exception as error:

        raise RuntimeError(
            f"Response generation failed: {error}"
        ) from error
