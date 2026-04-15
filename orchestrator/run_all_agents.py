import subprocess

print("Starting all AI agents in parallel...\n")

processes = []

processes.append(subprocess.Popen(["python", "agents/claude_quality_agent.py"]))
processes.append(subprocess.Popen(["python", "agents/codex_security_agent.py"]))
processes.append(subprocess.Popen(["python", "agents/gemini_test_agent.py"]))
processes.append(subprocess.Popen(["python", "agents/copilot_doc_agent.py"]))

for p in processes:
    p.wait()

print("\nAll AI agents completed!")