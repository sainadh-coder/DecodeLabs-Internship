responses = {
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! What's on your mind?",
    "how are you": "I'm just a bunch of if-else logic, but I'm doing great!",
    "what is your name": "I'm RuleBot, your friendly rule-based assistant.",
    "what can you do": "I can chat about a few basic things — try 'help' to see topics!",
    "help": "Try greetings like 'hello', or ask 'what is your name'.",
    "thanks": "You're welcome!",
    "thank you": "Anytime! Happy to help.",
}

exit_commands = {"exit", "quit", "bye", "goodbye"}

def sanitize(raw_input):
    return raw_input.lower().strip()

def run_chatbot():
    print("RuleBot: Hello! Type 'bye' anytime to exit.")
    
    while True:
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)
        
        if clean_input in exit_commands:
            print("RuleBot: Goodbye! Have a great day.")
            break
        
        reply = responses.get(clean_input, "I don't understand that yet. Try 'help'.")
        print(f"RuleBot: {reply}")

if __name__ == "__main__":
    run_chatbot()