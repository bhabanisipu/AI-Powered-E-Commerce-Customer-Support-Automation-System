from typing import TypedDict,List,Literal,Annotated
from operator import add

from langchain_core.messages import BaseMessage

class CustomerSupportState(TypedDict,total = False):
    user_query:str

    conversation_history:Annotated[List[BaseMessage],add]

    intent: Literal[
        "order_tracking",
        "refund_support",
        "product_enquiry"
    ]

    order_information: str
    refund_information: str
    product_information: str

    final_response:str

    