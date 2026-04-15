# DevSwarm Parallel Code Analysis Swarm

## 🚀 Overview
A DevSwarm-inspired system where multiple AI agents analyze code **in parallel** using isolated branches, eliminating sequential bottlenecks.

---

## 🤖 AI Agents

| Agent | Role | Model (Simulated) |
|------|------|----------------|
| Claude | Code Quality | Claude Code |
| Codex | Security | OpenAI Codex |
| Gemini | Testing | Google Gemini |
| Copilot | Documentation | GitHub Copilot |

---

## ⚙️ Architecture

Input Code  
→ Parallel AI Agents (independent)  
→ Individual Outputs  
→ Synthesis Agent  
→ Final Report  

---

## 🔀 Parallelization

- All agents run **simultaneously**
- No dependency between agents
- Faster than sequential workflows

---

## 🌿 Branch Strategy

- `claude-quality`
- `codex-security`
- `gemini-testing`
- `copilot-docs`

Each branch represents an isolated AI agent (DevSwarm simulation).

---

## ▶️ Run

```bash
python orchestrator/run_all_agents.py
python synthesis/merge.py
📊 Output

outputs/final_report.json
→ Combined + severity-sorted issues

💡 Key Insight

Parallel AI agents reduce latency and improve development speed by eliminating sequential bottlenecks.

⚠️ Note

This is a simulation of DevSwarm architecture, focusing on workflow design rather than direct API integration.