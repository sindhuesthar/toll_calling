 Tool Calling Agent (Python)

This project demonstrates a simple **Tool Calling Agent** built using Python.  
The agent intelligently selects and executes tools based on user queries.


## 📌 Overview

In this project, we simulate how an AI agent:
- Understands user input
- Decides which tool to use
- Executes the tool
- Returns structured output

---

## 🧠 Features

✅ Manual tool selection logic  
✅ Multiple tools implemented  
✅ Tool chaining (web search → summarize)  
✅ Simple and easy-to-understand code  

---

## 🛠️ Tools Implemented

### 1. Web Search Tool
Simulates fetching latest information.
```python
def web_search(query):
    return f"[Web Result] Latest info about '{query}': AI and OpenAI are trending."
