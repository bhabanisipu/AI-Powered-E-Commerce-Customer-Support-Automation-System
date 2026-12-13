
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from src.state import CustomerSupportState

from src.intent_classifier import intent_classification
from src.order_tracking import order_tracking
from src.refund_support import refund_support
from src.product_enquiry import product_enquiry
from src.response_generator import response_generation

from src.routing import route_by_intent

workflow = StateGraph(CustomerSupportState)

workflow.add_node(
    "intent_classification",
    intent_classification
)

workflow.add_node(
    "order_tracking",
    order_tracking
)

workflow.add_node(
    "refund_support",
    refund_support
)

workflow.add_node(
    "product_enquiry",
    product_enquiry
)

workflow.add_node(
    "response_generation",
    response_generation
)


# Connect START to intent classification
workflow.add_edge(
    START,
    "intent_classification"
)


# Add conditional routing
workflow.add_conditional_edges(
    "intent_classification",
    route_by_intent,
    {
        "order_tracking": "order_tracking",
        "refund_support": "refund_support",
        "product_enquiry": "product_enquiry"
    }
)


# Connect specialized nodes to response generation
workflow.add_edge(
    "order_tracking",
    "response_generation"
)

workflow.add_edge(
    "refund_support",
    "response_generation"
)

workflow.add_edge(
    "product_enquiry",
    "response_generation"
)


# Connect response generation to END
workflow.add_edge(
    "response_generation",
    END
)


# Initialize in-memory checkpointing
memory = MemorySaver()


# Compile the workflow with checkpointing
app = workflow.compile(
    checkpointer=memory
)