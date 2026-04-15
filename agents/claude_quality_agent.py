import json

output = {
    "agent": "Code Quality",
    "issues": [
        {"type": "naming", "description": "Function 'calc' is not descriptive", "severity": "low"},
        {"type": "structure", "description": "No error handling in login", "severity": "medium"}
    ]
}

with open("outputs/quality.json", "w") as f:
    json.dump(output, f, indent=4)

print("Quality analysis done")