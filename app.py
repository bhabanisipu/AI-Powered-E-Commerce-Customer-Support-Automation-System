import uuid
import streamlit as st

from src.graph import app

st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🛍️",
    layout="centered"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())


st.title("🛍️ Intelligent E-Commerce Customer Support")

st.write(
    "Ask questions about your orders, refunds, "
    "returns, and products."
)

st.caption(
    "Supported languages: English, Hindi and Odia"
)

with st.sidebar:

    st.header("Customer Support")

    st.write("Available services:")

    st.write("📦 Order Tracking")
    st.write("💰 Refund Support")
    st.write("🛒 Product Enquiry")

    st.divider()

    if st.button("New Conversation"):

        st.session_state.messages = []
        st.session_state.thread_id = str(uuid.uuid4())

        st.rerun()

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

user_query = st.chat_input(
    "Ask your question here..."
)


if user_query:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_query
        }
    )

    with st.chat_message("user"):
        st.markdown(user_query)

    with st.chat_message("assistant"):

        with st.spinner("Processing your question..."):

            try:

                config = {
                    "configurable": {
                        "thread_id": st.session_state.thread_id
                    }
                }

                result = app.invoke(
                    {
                        "user_query": user_query
                    },
                    config=config
                )

                assistant_response = result.get(
                    "final_response",
                    "Sorry, I could not generate a response."
                )

                st.markdown(assistant_response)

                # Save assistant response in Streamlit session
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": assistant_response
                    }
                )

            except Exception as error:

                error_message = (
                    "Sorry, something went wrong while "
                    "processing your question. Please try again."
                )

                st.error(error_message)

                st.exception(error)
