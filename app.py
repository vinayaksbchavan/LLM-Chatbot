from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

# Load API key from .env file
load_dotenv()

# Initialize Groq LLM (free & fast)
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile"
)

# Store conversation history
chat_history = []

print("🤖 AI Chatbot is ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "exit":
        print("Bye!")
        break
    
    # Add user message to history
    chat_history.append(HumanMessage(content=user_input))
    
    # Get response from LLM
    response = llm.invoke(chat_history)
    
    # Add AI response to history
    chat_history.append(AIMessage(content=response.content))
    
    print(f"Bot: {response.content}\n")