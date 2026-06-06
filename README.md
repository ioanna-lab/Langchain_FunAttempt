# Downside-Up Complaint Bureau
### Lab 1 — NormalObjects: Creative Complaint Handler (LangChain)

A Stranger Things-themed AI agent that handles complaints about inconsistencies in the Upside Down universe. Built with LangChain's tool-calling framework as part of the Ironhack AI Engineering programme.

> **Disclaimer:** This lab is entirely a work of fiction. Names, characters, and incidents are the product of the author's imagination.

---

## What it does

The agent — named **Becma** — receives a complaint, decides which tools to consult (and in what order), and produces a creative response. The LLM chooses the tool sequence at runtime; nothing is hardcoded.

---

## Project structure

```
normalobjects_langchain.py   # Complete agent implementation
.env                         # API keys (not committed)
requirements.txt             # Pinned dependencies
README.md                    # This file
lab_summary.md               # One-paragraph reflection (submission requirement)
```

---

## Setup

**1. Clone the repo and navigate to the folder**
```bash
git clone <your-repo-url>
cd <repo-folder>
```

**2. Install dependencies**
```bash
pip install langchain==0.2.16 langchain-openai==0.1.23 langchain-core==0.2.40 langchain-community==0.2.16 python-dotenv
```

Or using the requirements file:
```bash
pip install -r requirements.txt
```

**3. Add your OpenAI API key**

Create a `.env` file in the project root:
```
OPENAI_API_KEY=your-key-here
```

**4. Run the agent**
```bash
python normalobjects_langchain.py
```

---

## Tools available to the agent

| Tool | What it does |
|---|---|
| `consult_demogorgon` | Gets a chaotic, random perspective from the Demogorgon |
| `check_hawkins_records` | Searches simulated historical records by keyword |
| `cast_interdimensional_spell` | Suggests creative solutions at configurable creativity levels |
| `gather_party_wisdom` | Asks Mike, Dustin, Lucas, and Will for their collective insight |

The agent reads each tool's docstring to decide when and whether to use it — no sequence is hardcoded.

---

## Sample complaints handled

```
1. Why do demogorgons sometimes eat people and sometimes don't?
2. The portal opens on different days — is there a schedule?
3. Why can some psychics see the Downside Up and others can't?
4. Why do creatures and power lines react so strangely together?
```

---

## How the agent works

```
User complaint
      ↓
AgentExecutor starts the loop
      ↓
LLM reads complaint + available tool descriptions
      ↓
LLM decides: call a tool
      ↓
Tool runs, result appended to scratchpad
      ↓
LLM reads updated scratchpad, decides: another tool or final answer?
      ↓
Final response returned
```

Set `verbose=True` in `AgentExecutor` (default in this lab) to see each tool call printed in the terminal.

---

## Dependencies

```
langchain==0.2.16
langchain-openai==0.1.23
langchain-core==0.2.40
langchain-community==0.2.16
python-dotenv
```

> Note: langchain 1.x removes `AgentExecutor`. Pin to `0.2.16` to avoid import errors.

---

## What's next

**Lab 2 (Thursday)** re-implements the same complaint handler using **LangGraph** with strict, structured workflows — and compares the two approaches directly.
