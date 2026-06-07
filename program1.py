RESPONSES = {

 # Greetings
"hello" : "hey there! I'm  Orion. How can I assist you today?",
"hi" : "hi! Great to see you. What's  on your mind?",
"hey" : "hey! What can i do for you?",
"good morning" : "good morning! hope your day is off to a great start!",
"good evening" : "good evening! how's your day been ?",

   # Identity
"who are you" : "I'm Orion - a rule based AI chatbot built during the DecodeLabs internship(Batch 2026). ",
"what are you" : "I'm a deterministic chatbot I matche your input to a knowledge base and return the right response - no guessing!",
"what is your name" : "MY name is Orion! Built with pure Python logic.",

 # About AI
"what is ai"            : "AI (Artificial Intelligence) is the simulation of human intelligence in machines — enabling them to learn, reason, and solve problems.",
"what is machine learning" : "Machine Learning is a subset of AI where models learn patterns from data instead of being explicitly programmed.",
"what is deep learning" : "Deep Learning uses neural networks with many layers to learn complex representations from large datasets.",
"what is nlp"           : "NLP (Natural Language Processing) helps computers understand, interpret, and generate human language.",

    # About the project
"what is this project"  : "This is Project 1 of DecodeLabs' AI Industrial Training — a Rule-Based Chatbot built using control flow and dictionaries.",
"what is a rule based chatbot" : "A rule-based chatbot responds using predefined rules (if-else / dictionary lookup) — fully deterministic, zero hallucination risk!",

    # Small talk
"how are you"  : "I'm running at 100% efficiency! Thanks for asking ",
"what can you do" : "I can answer questions about AI, tell you about myself, or just have a chat. Ask away!",
"tell me a joke"  : "Why do programmers prefer dark mode? Because light attracts bugs!",
"thank you"    : "You're welcome! Happy to help",
"thanks"       : "Anytime! That's what I'm here for",

    # Farewells (exit is handled separately in the loop)
"bye"       : "Goodbye! Keep building, keep learning. See you soon",
"goodbye"   : "Take care! Remember — every expert was once a beginner",
"see you"   : "See you later! Come back anytime ",

}

FALLBACK = "i don't understand that yet. Try asking about AI, ML, or just say 'hello'!" 
EXIT_COMMANDS = {"exit", "quit", "stop", "q"}

def sanitize(raw: str)  -> str:
    """Lowercase + strip whitespace - normalize all variants"""
    return raw.lower().strip()

def get_response(clean_input: str) -> str:
    """O(1) dictionary lookup with fallback - The Professional Approach."""
    return RESPONSES.get(clean_input, FALLBACK)

def chat():
    print("=" * 55)
    print("Orion: Rule-Based AI Chatbot")
    print("DecodeLabs Industrial Training | Batch 2026")
    print("=" * 55)
    print("Type 'exit' / 'quit' / 'stop' to end the session.\n")

    while True:
        raw_input = input("You: ")
        clean_input =sanitize(raw_input)

        if clean_input in EXIT_COMMANDS:
            print("Orion: Session terminated. Goodbye, engineer!")
            break

        if not clean_input:
            print("Orion: Please type something!\n")
            continue

        reply = get_response(clean_input)
        print(f"Orion: {reply}\n")

if __name__ == "__main__":
     chat()
