from typing import Literal

from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, SystemMessage

from src.state import CustomerSupportState
from src.llm_config import llm

class IntentClassification(BaseModel):

    intent: Literal[
        "order_tracking",
        "refund_support",
        "product_enquiry"
    ] = Field(
        description="The category of the customer's question"
    )

intent_llm = llm.with_structured_output(
    IntentClassification,
    method="json_mode"
)


def intent_classification(state: CustomerSupportState):

    try:

        user_query = state["user_query"]

        history = state.get(
            "conversation_history",
            []
        )

        history_text = "\n".join(
            f"{message.type}: {message.content}"
            for message in history[-6:]
        )

        system_prompt = """
        You are an intelligent e-commerce customer
        support intent classification assistant.

        Classify the customer's question into exactly
        one of these categories:

        1. order_tracking
           - Order status
           - Order delivery
           - Shipment tracking
           - Expected delivery date

        2. refund_support
           - Refund requests
           - Product returns
           - Order cancellation
           - Refund status

        3. product_enquiry
           - Product information
           - Product price
           - Product availability
           - Product specifications
           - Product features

        Instructions:

        - Understand English, Hindi and Odia.
        - Use previous conversation context when relevant.
        - Select only one appropriate intent.
        - Return valid JSON only.
        - The JSON must contain the key "intent".
        - Do not include explanations or additional keys.

        Example:
        {"intent": "order_tracking"}
        """

        messages = [
            SystemMessage(content=system_prompt),

            HumanMessage(
                content=f"""
                Previous Conversation:
                {history_text}

                Current Customer Question:
                {user_query}
                """
            )
        ]

        result = intent_llm.invoke(messages)

        return {
            "intent": result.intent
        }

    except Exception as error:

        raise RuntimeError(
            f"Intent classification failed: {error}"
        ) from error
