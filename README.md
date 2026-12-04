# AI Agent System - Build It From Scratch

> 🇹🇷 **Türkçe sürüm:** Bu projenin Türkçe belgeli hâli [Releases → Türkçe sürüm](https://github.com/VMG-Emjan/ai-agent-registry/releases/tag/turkce) altında. *(A Turkish-language edition is available under Releases.)*

A local-first multi-agent system that runs on Markdown files.
All you need: **VSCode + Claude Code**.

## What Is This?

AI agents that each focus on a single job, have measurable goals and run in scheduled cycles.
No code. No database. Everything is Markdown.

```
You (human) --> Orchestrator --> Agents --> Outputs
                                    |
                                    v
                              Journal (shared memory)
                                    ^
                                    |
                              All agents read it
```

## Quick Start (5 minutes)

### 1. Copy the folder
```bash
git clone <this-repo> my-agents
cd my-agents
code .
```

### 2. Open Claude Code
In VSCode, `Cmd+Shift+P` → "Claude Code" → Enter.

### 3. Create your first agent
Tell Claude Code:
```
"Copy the agents/standard-agent folder and create a new agent as agents/[my-agent-name].
My mission: [what it should do, in one sentence].
My KPIs: [2-3 measurable goals]."
```

### 4. Define the heartbeat
```
"Fill in this agent's HEARTBEAT.md file.
It should run daily/weekly, and in each cycle [what it should do]."
```

### 5. Add a skill
```
"Create a [skill-name] skill for this agent.
Purpose: [what it should do]. Input: [what it will read]. Output: [what it will produce]."
```

Done. You now have an agent.

---

## The 4 Pillars of the Architecture

### 1. Specific Goals
Every agent has measurable KPIs. Not "produce content" — "3 posts per week, engagement rate >5%".

### 2. Focused Skills
Every skill serves a goal. A skill that does not serve a goal is deleted.

### 3. Heartbeat (Scheduled Cycle)
Agents do not run only when asked; they run in scheduled cycles. Each cycle: read → assess → produce → log.

### 4. Shared Memory (Journal)
Agents do not talk to each other directly. They write to the journal and read from the journal. This is the shared memory layer.

---

## Folder Structure

```
my-agents/
├── CLAUDE.md              ← Main file that Claude Code reads
├── CONVENTIONS.md         ← Naming and structure rules
├── AGENT_REGISTRY.md      ← List of all agents
├── NEW_AGENT_BOOTSTRAP.md ← Guide to creating a new agent
│
├── agents/                ← Each agent in its own folder
│   └── standard-agent/    ← Copy from the template
│       ├── AGENT.md       ← Mission, goals, KPIs
│       ├── HEARTBEAT.md   ← Cycle schedule and steps
│       ├── MEMORY.md      ← The agent's own learnings
│       ├── RULES.md       ← Boundaries and hand-off rules
│       ├── skills/        ← Each skill in a separate file
│       ├── data/imports/  ← Data dropped in by the human
│       ├── outputs/       ← Agent outputs
│       └── scripts/       ← Automation scripts
│
├── knowledge/             ← Static reference (brand, strategy, target audience)
├── journal/               ← Living memory (events, decisions)
├── templates/             ← Reusable formats
├── orchestrator/          ← Coordination layer
├── outputs/               ← Dated outputs
│
└── examples/              ← Example agent (podcast-agent)
```

---

## How Does an Agent Work?

```
Each Cycle (daily/weekly):
┌───────────────────────────┐
│  1. READ CONTEXT          │
│     - check journal/      │
│     - read knowledge/     │
│     - read MEMORY.md      │
├───────────────────────────┤
│  2. ASSESS SITUATION      │
│     - Most valuable action│
│     - Which skill to run  │
├───────────────────────────┤
│  3. RUN SKILL             │
│     - Input → Process →   │
│       Output              │
├───────────────────────────┤
│  4. LOG                   │
│     - write to journal/   │
│     - update MEMORY.md    │
│     - save to outputs/    │
└───────────────────────────┘
```

---

## Example Agent: Podcast Agent

There is a completed example in the `examples/podcast-agent/` folder.
Study it to see how to create your own agent.

---

## Why This Structure?

| Advantage | Description |
|---------|----------|
| Copyable | YouTube agent → TikTok agent with small changes |
| Understandable | Few files, clear purpose |
| Measurable | Pass/fail against KPIs |
| Autonomous | Scheduled cycles via heartbeat |
| Shared memory | Information flows between agents through the journal |
| Zero dependencies | Markdown + Claude Code, nothing else |

---

## Tips

- **Start simple.** One goal, one skill, weekly cycle. Then grow.
- **If you don't set KPIs, you can't measure.** Every agent should have at least 2 measurable goals.
- **Memory starts empty.** Learnings come from real data, not assumptions.
- **Delete any skill that doesn't serve a goal.** Unnecessary complexity is the enemy.
- **Without a weekly review, the agent can't learn.** This is the most important step.

---

## Questions?

Ask Claude Code:
```
"Explain the structure of this project and create an [X] agent for me."
```

Claude Code will read the CLAUDE.md file and understand the whole structure.
