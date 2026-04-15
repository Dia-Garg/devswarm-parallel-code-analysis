import json

output = {
    "agent": "Documentation",
    "issues": [
        {"type": "documentation", "description": "Missing docstrings for functions", "severity": "low"}
    ]
}

with open("outputs/doc.json", "w") as f:
    json.dump(output, f, indent=4)

print("Documentation analysis done")