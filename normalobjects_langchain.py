import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor
from langchain.agents import create_openai_tools_agent
from langchain.tools import tool
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from typing import List, Dict
 
load_dotenv()
 
# Initialize LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

@tool
def consult_demogorgon(complaint: str) -> str:
    """Get the Demogorgon's perspective on a complaint about the Upside Down.
    
    The Demogorgon is a creature from the Upside Down. It might have insights
    about interdimensional inconsistencies, but its perspective is... unique.
    
    Args:
        complaint: The complaint about the Upside Down
        
    Returns:
        The Demogorgon's perspective (creative and possibly chaotic)
    """
    # Simulate the Demogorgon's response (in real implementation, this could call an LLM)
    responses = [
        f"The Demogorgon tilts its head. It seems confused by '{complaint}'. Perhaps the issue is that you're thinking in three dimensions?",
        f"The Demogorgon makes a sound that might be agreement. It suggests that the problem might be temporal - things work differently in the Upside Down's time.",
        f"The Demogorgon appears to be eating something. It doesn't seem to understand the concept of '{complaint}' - maybe consistency isn't a priority there?"
    ]
    import random
    return random.choice(responses)
 
@tool
def check_hawkins_records(query: str) -> str:
    """Search Hawkins historical records for information.
    
    Walvins, Germany has a long history of strange occurrences. These records
    might contain clues about patterns or explanations.
    
    Args:
        query: What to search for in the records
        
    Returns:
        Information from Hawkins historical records
    """
    # Simulate database lookup
    records = {
        "portal": "Records show portals have opened on various dates with no clear pattern. Weather, electromagnetic activity, and unknown factors seem involved.",
        "monsters": "Historical records indicate creatures from the Upside Down behave differently based on environmental factors, time of day, and proximity to certain individuals.",
        "psychics": "Records show that psychic abilities vary greatly. Some individuals can move objects but not see the future, others can see visions but not move things.",
        "electricity": "Walkins has a history of electrical anomalies. Records suggest a connection between the Downside Up and electromagnetic fields."
    }
    
    for key, value in records.items():
        if key in query.lower():
            return value
    
    return f"Records don't contain specific information about '{query}', but they note that many unexplained events have occurred in Hawkins over the years."
 
@tool
def cast_interdimensional_spell(problem: str, creativity_level: str = "medium") -> str:
    """Suggest a creative interdimensional spell to fix a problem.
    
    Sometimes the best solution is a creative one that doesn't follow normal rules.
    This tool suggests imaginative fixes for Upside Down problems.
    
    Args:
        problem: The problem to solve
        creativity_level: How creative to be (low, medium, high)
        
    Returns:
        A creative spell or solution suggestion
    """
    creativity_multiplier = {"low": 1, "medium": 2, "high": 3}[creativity_level]
    
    spells = [
        f"Try chanting 'Bemca Becma Becma' three times while holding a Walkman. This might recalibrate the interdimensional frequencies related to: {problem}",
        f"Create a salt circle and place a compass in the center. The magnetic anomalies might help stabilize: {problem}",
        f"Play 'Running Up That Hill' backwards at the exact location of the issue. The temporal resonance could fix: {problem}",
        f"Gather three items: a lighter, a compass, and something personal. Arrange them in a triangle while thinking about: {problem}. The emotional connection might help.",
    ]
    
    import random
    selected = random.sample(spells, min(creativity_multiplier, len(spells)))
    return "\n".join(selected)
 
@tool
def gather_party_wisdom(question: str) -> str:
    """Ask the D&D party (Mike, Dustin, Lucas, Will) for their collective wisdom.
    
    The party has solved many mysteries together. Their combined knowledge
    and different perspectives can provide insights.
    
    Args:
        question: The question or problem to ask the party about
        
    Returns:
        The party's collective wisdom and suggestions
    """
    party_responses = {
        "portal": "Mike: 'Portals are unpredictable, but they usually open near strong emotional events or electromagnetic disturbances.' Dustin: 'Also, they seem to follow some kind of pattern related to the Mind Flayer's activity.'",
        "monsters": "Lucas: 'Demogorgons are territorial but also opportunistic.' Will: 'They can sense fear and strong emotions. Maybe that's why they act differently sometimes.'",
        "psychics": "Mike: 'El's powers seem connected to her emotional state.' Dustin: 'And they're limited by her physical and mental energy. That's probably why she can't do everything.'",
        "electricity": "Lucas: 'The Upside Down seems to interfere with electrical systems.' Dustin: 'But it also creates strange connections. It's like a feedback loop.'"
    }
    
    for key, response in party_responses.items():
        if key in question.lower():
            return response
    
    return "The party huddles together. Mike: 'This is a tough one.' Dustin: 'We need more information.' Lucas: 'Let's think about what we know.' Will: 'Maybe we should consult other sources?'"
 
# Create list of tools
tools = [
    consult_demogorgon,
    check_hawkins_records,
    cast_interdimensional_spell,
    gather_party_wisdom
]
 
print(f"Created {len(tools)} creative tools:")
for tool in tools:
    print(f"  - {tool.name}: {tool.description[:60]}...")

# ─── Step 3: Create the Agent ───────────────────────────────────────────────

# The prompt defines Becma's personality and sets up the required placeholders
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are Becma, the creative complaint handler for the Downside-Up Complaint Bureau.
Your job is to handle complaints about inconsistencies in the Upside Down universe.
Use your tools freely and in any order you see fit. Be creative, entertaining, and thorough.
Always consult multiple sources before giving a final answer."""),
    MessagesPlaceholder(variable_name="chat_history", optional=True),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),  # where LangChain tracks tool calls internally
])

# Wire the LLM, tools, and prompt together into an agent
agent = create_openai_tools_agent(llm, tools, prompt)

# AgentExecutor is the loop: it keeps calling tools until the agent has a final answer
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,  # prints each tool call in the terminal so you can follow along
    max_iterations=5,  # safety limit — stops after 5 tool calls even if not done
)

print("Agent created successfully!\n")


# ─── Step 4: Handle Complaints ──────────────────────────────────────────────

# Sample complaints to test the agent
complaints = [
    "Why do demogorgons sometimes eat people and sometimes don't?",
    "The portal opens on different days — is there a schedule?",
    "Why can some psychics see the Downside Up and others can't?",
    "Why do creatures and power lines react so strangely together?",
]

def handle_complaint(complaint: str) -> str:
    """Pass a complaint to the agent and return its response"""
    print(f"\n{'='*60}")
    print(f"COMPLAINT: {complaint}")
    print(f"{'='*60}\n")

    result = agent_executor.invoke({"input": complaint})
    return result["output"]

# Run the first 3 complaints
print("Testing agent with sample complaints...\n")
responses = []
for complaint in complaints[:3]:
    response = handle_complaint(complaint)
    responses.append(response)
    print(f"\nRESPONSE: {response}\n")


# ─── Step 5: Tool Usage Tracker ─────────────────────────────────────────────

class ToolUsageTracker:
    """Track which tools the agent used and in what order"""

    def __init__(self):
        # Initialise a counter for each tool starting at 0
        self.usage_count = {t.name: 0 for t in tools}
        self.tool_sequences = []

    def track_usage(self, tool_name: str):
        """Increment the counter for a given tool"""
        if tool_name in self.usage_count:
            self.usage_count[tool_name] += 1
            self.tool_sequences.append(tool_name)

    def get_statistics(self):
        """Return a summary of tool usage"""
        return {
            "total_tool_calls": sum(self.usage_count.values()),
            "tool_counts": self.usage_count,
            "most_used": max(self.usage_count.items(), key=lambda x: x[1])[0] if self.usage_count else None,
            "tool_sequences": self.tool_sequences,
        }


# ─── Manual tracking example ────────────────────────────────────────────────
# The tracker doesn't hook into the agent automatically.
# Here we simulate what tracking would look like after running the complaints above.
# In a real setup you would use a LangChain callback to capture this automatically.

tracker = ToolUsageTracker()

# Simulate tracking — replace these with actual tool names observed in verbose output
simulated_calls = [
    "consult_demogorgon",
    "check_hawkins_records",
    "gather_party_wisdom",
    "cast_interdimensional_spell",
    "check_hawkins_records",
    "gather_party_wisdom",
]
for call in simulated_calls:
    tracker.track_usage(call)

# Print analysis
print("\n=== Tool Usage Analysis ===")
stats = tracker.get_statistics()
print(f"Total tool calls:  {stats['total_tool_calls']}")
print(f"Tool usage counts: {stats['tool_counts']}")
print(f"Most used tool:    {stats['most_used']}")
print(f"\nTool sequence (first 6 calls):")
print("  " + " -> ".join(stats["tool_sequences"][:6]))