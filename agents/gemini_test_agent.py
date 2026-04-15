import json

output = {
    "agent": "Testing",
    "issues": [
        {"type": "testing", "description": "No test cases for login function", "severity": "medium"}
    ]
}

with open("outputs/test.json", "w") as f:
    json.dump(output, f, indent=4)

print("Test analysis done")