from agent import Agent
from tools import recommend_destination, estimate_budget, get_activities

# Create the agent HERE
travel_agent = Agent(
    name="TravelAgent",
    tools=[
        recommend_destination,
        estimate_budget,
        get_activities
    ]
)

print("🧳 Travel Agent (Local, ADK-style)\n")

travel_type = input("Enter travel type (beach/mountain/city): ")
budget = input("Enter budget (low/medium/high): ")

places = travel_agent.run("recommend_destination", travel_type)
budget_est = travel_agent.run("estimate_budget", budget)

print("\n📍 Recommended Places:")
for p in places:
    print("-", p)

print("\n💰 Estimated Budget:", budget_est)

if places:
    print(f"\n🎯 Activities in {places[0]}:")
    acts = travel_agent.run("get_activities", places[0])
    for a in acts:
        print("✔", a)
