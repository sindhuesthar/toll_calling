
print(" Script Running...\n")


def web_search(query):
    return f"[Web Result] Latest info about '{query}': AI and OpenAI are trending."

def summarize(text):
    return f"[Summary] {text[:60]}..."

def notes(text):
    return f"""
Title: Notes
Content: {text}
"""


def agent(query):
    print("\n Query:", query)

    q = query.lower()

    
    if "latest" in q or "news" in q:
        print("🔧 Tool Used: web_search")
        result = web_search(query)
        print(" Output:", result)

        
        if "summarize" in q:
            print(" Tool Used: summarize")
            result = summarize(result)
            print(" Final Output:", result)

    
    elif "summarize" in q:
        print(" Tool Used: summarize")

        if ":" in query:
            text = query.split(":", 1)[1]
        else:
            text = query

        result = summarize(text)
        print(" Output:", result)

    
    elif "notes" in q:
        print(" Tool Used: notes")
        result = notes(query)
        print(" Output:", result)

    else:
        print(" No tool used")


if __name__ == "__main__":
    agent("What is the latest news on OpenAI?")
    agent("Summarize this: AI is growing fast in many industries like healthcare and finance.")
    agent("Find the latest news on AI agents and summarize it")