from src.graph import app


def test_customer_support(user_query, thread_id):

    try:
        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }
        result = app.invoke(
            {
                "user_query": user_query
            },
            config=config
        )

        print("\n" + "=" * 60)

        print("CUSTOMER QUESTION:")
        print(user_query)

        print("\nDETECTED INTENT:")
        print(result.get("intent"))

        print("\nASSISTANT RESPONSE:")
        print(result.get("final_response"))

        print("=" * 60)

        return result

    except Exception as error:

        print(f"Error processing question: {error}")

        return None

test_customer_support(
    "Where is my order ORD101?",
    "customer_001"
)

test_customer_support(
    "Can I return my order ORD102?",
    "customer_002"
)

test_customer_support(
    "What is the price of iPhone 17?",
    "customer_003"
)

test_customer_support(
    "मेरा ऑर्डर ORD101 कहाँ है?",
    "customer_004"
)

test_customer_support(
    "ମୋର ORD101 ଅର୍ଡର କେଉଁଠି ଅଛି?",
    "customer_005"
)
