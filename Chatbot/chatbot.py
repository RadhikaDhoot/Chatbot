from database import run_query
from query_builder import build_query
from llm_client import ask_ollama

def conversate():
    print("Chatbot connected to Neo4j. Ask me anything!")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Thankyou for using the chatbot. Goodbye")
            break

        # Build query from user input
        query, params = build_query(user_input)

        # Run query
        results = run_query(query, params)

        if not results:
            print("No data found for your query.")
            continue

        # Format results as text
        info_text = "\n".join(str(x) for x in results)

        # Ask Ollama to generate a friendly answer
        prompt = f"User asked: {user_input}\nHere is the Neo4j data:\n{info_text}\nProvide a clear explanation:"
        ask_ollama(prompt)
