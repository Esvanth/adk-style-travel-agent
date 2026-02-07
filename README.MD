🧳 Travel Agent (ADK-Style, Python, Local)
📌 Overview

This project implements a local Travel Planning Agent in Python, inspired by Google ADK (Agent Development Kit) design principles.
The agent follows a tool-based architecture to recommend travel destinations, estimate budgets, and suggest activities — all without using external APIs.

The system runs entirely locally in VS Code, making it lightweight, offline-friendly, and easy to extend.

🎯 Key Features

✅ ADK-style agent architecture (tool-based reasoning)

✅ Fully local execution (no internet / no APIs)

✅ Modular and extensible design

✅ Clear, readable console output

✅ Suitable for academic projects & resumes

🧠 Agent Architecture (Concept)

The agent follows these principles:

Agent: Central controller

Tools: Independent functions the agent can invoke

Data Layer: Local datasets (destinations, budgets, activities)

Execution Flow:
User Input → Agent → Tool Selection → Output

🗂 Project Structure
Agentbuild/
│── agent.py        # Core Agent class (ADK-style)
│── data.py         # Local travel datasets
│── tools.py        # Tools used by the agent
│── main.py         # Entry point (runs the agent)
│── README.md

⚙️ Requirements

Python 3.8+

VS Code (recommended)

No external APIs or cloud services required.

🚀 How to Run the Project
1️⃣ Clone / Open the Project

Open the project folder in VS Code.

2️⃣ (Optional) Create Virtual Environment
python -m venv .venv


Activate it:

Windows

.venv\Scripts\activate


Mac / Linux

source .venv/bin/activate

3️⃣ Run the Agent
python main.py

🖥 Sample Interaction

Input

Enter travel type (beach/mountain/city): beach
Enter budget (low/medium/high): medium


Output

🧳 Travel Agent (Local, ADK-style)

📍 Recommended Places:
- Goa
- Bali
- Maldives

💰 Estimated Budget: ₹50k – ₹1L

🎯 Activities in Goa:
✔ Beach hopping
✔ Water sports
✔ Nightlife

📄 File Descriptions
agent.py

Defines a lightweight Agent class that:

Registers tools

Executes tools by name

Mimics Google ADK agent behavior

tools.py

Contains agent tools:

recommend_destination

estimate_budget

get_activities

Each tool performs a single responsibility.

data.py

Stores all travel-related data locally:

Destinations

Budgets

Activities

main.py

Creates the agent instance

Takes user input

Displays structured output

🧪 Design Choice Explanation

Why no APIs?
To ensure offline execution and full control over data.

Why ADK-style?
Google ADK is not publicly released; this project implements its core architectural ideas in a transparent and runnable way.

Why tool-based design?
Improves modularity, testability, and extensibility.

🔮 Future Enhancements

Multi-agent system (Planner, Budget Agent, Activity Agent)

Web interface using FastAPI

Logging & reasoning traces

LLM integration (optional)

Docker support

🧑‍💻 Author

Esvanth M.
AI & Software Engineering Enthusiast

🏁 Conclusion

This project demonstrates how agent-based systems can be built locally using clean software architecture principles, making it ideal for:

Academic submissions

Resume projects

Agent-based AI experimentation