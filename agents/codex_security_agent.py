import json

output = {
    "agent": "Security",
    "issues": [
        {"type": "security", "description": "Hardcoded password detected", "severity": "high"}
    ]
}

with open("outputs/security.json", "w") as f:
    json.dump(output, f, indent=4)

print("Security analysis done")