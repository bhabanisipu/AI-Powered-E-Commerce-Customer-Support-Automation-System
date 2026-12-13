# Intelligent E-Commerce Customer Support System

An AI-powered e-commerce customer support application built using **LangGraph, LangChain, Groq LLM, and Streamlit**. It understands customer questions, identifies their intent, routes requests to specialized processing nodes, retrieves relevant information, and generates helpful responses in English, Hindi, and Odia.

## Business Problem

E-commerce companies receive a large number of customer queries related to order tracking, refunds, returns, and product information.

Handling these queries manually requires customer support employees to repeatedly check order records, verify refund statuses, and search product information.

This project addresses the problem by building an AI-powered customer support system that automatically understands customer queries, identifies their intent, retrieves relevant information, and generates natural-language responses.

## Key Features

- **AI-Based Intent Classification:** Uses an LLM to identify customer intent.
- **Order Tracking:** Retrieves order status, expected delivery date, and payment information.
- **Refund Support:** Checks refund status and return eligibility.
- **Product Enquiry:** Provides product prices, availability, ratings, and descriptions.
- **Multilingual Support:** Understands customer questions in English, Hindi, and Odia.
- **Conditional Routing:** Routes queries to the appropriate specialized LangGraph node.
- **Conversation Checkpointing:** Maintains conversation state using LangGraph memory.
- **AI Response Generation:** Generates friendly, context-aware customer responses.
- **Streamlit Interface:** Provides an interactive customer support chat application.

## System Architecture

```text
                 Customer Query
                       |
                       v
              Intent Classification
                       |
                       v
               Conditional Routing
                       |
          +------------+------------+
          |            |            |
          v            v            v
     Order Tracking  Refund       Product
        Node         Support      Enquiry
                     Node          Node
          |            |            |
          +------------+------------+
                       |
                       v
              Response Generation
                       |
                       v
                Final Response
                       |
                       v
                      END
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Workflow orchestration and conditional routing |
| LangChain | LLM integration |
| Groq | Hosted LLM inference |
| Llama 3.3 70B Versatile | Intent classification and response generation |
| Pydantic | Structured output validation |
| Streamlit | User interface |
| JSON | Sample order and product data |
| Jupyter Notebook | Workflow development and experimentation |

## Project Structure

```text
intelligent_customer_support/
│
├── app.py
├── test_workflow.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── data/
│   ├── orders.json
│   └── products.json
│
├── notebooks/
│   └── customer_support_workflow.ipynb
│
└── src/
    ├── __init__.py
    ├── state.py
    ├── llm_config.py
    ├── intent_classifier.py
    ├── order_tracking.py
    ├── refund_support.py
    ├── product_enquiry.py
    ├── response_generator.py
    ├── routing.py
    └── graph.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd intelligent_customer_support
```

### 2. Create a virtual environment

```bash
python -m venv support
```

### 3. Activate the environment

Windows:

```bash
support\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Sample Customer Queries

**Order Tracking**

```text
Where is my order ORD101?
```

**Refund Support**

```text
Can I return my order ORD102?
```

**Product Enquiry**

```text
What is the price of iPhone 17?
```

**Hindi Query**

```text
मेरा ऑर्डर ORD101 कहाँ है?
```

**Odia Query**

```text
ମୋର ORD101 ଅର୍ଡର କେଉଁଠି ଅଛି?
```

## Workflow and Conversation Management

The application uses LangGraph to coordinate the complete customer support workflow.

- A shared `TypedDict` state passes information between nodes.
- Conditional edges select the appropriate processing node.
- A response generation node creates the final customer response.
- LangGraph checkpointing maintains conversation state using a customer-specific `thread_id`.

## Current Project Limitations

- Uses sample order and product information stored in JSON files.
- Does not connect to a real e-commerce database or order management system.
- Refund eligibility is checked, but actual refunds and return requests are not processed.
- Checkpointing uses in-memory storage and does not persist after application restart.
- Supports three customer intent categories: order tracking, refund support, and product enquiry.

## Future Enhancements

- Integration with real e-commerce databases and APIs.
- Automated return and refund processing with human approval.
- Persistent conversation history using a database.
- Additional customer support categories.
- Improved multilingual intent classification and response generation.
- Customer authentication and personalized support.

## Author

**Bhabani Sankar Sahoo**

Generative AI | Agentic AI | LangGraph | Python | Machine Learning

---

*This project demonstrates the use of agentic workflow orchestration, LLM-based intent classification, conditional routing, and conversational AI for e-commerce customer support.*