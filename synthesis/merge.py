import json

files = [
    "outputs/quality.json",
    "outputs/security.json",
    "outputs/test.json",
    "outputs/doc.json"
]

final = {"issues": []}

for file in files:
    try:
        with open(file) as f:
            data = json.load(f)
            final["issues"].extend(data["issues"])
    except:
        pass

priority = {"high": 3, "medium": 2, "low": 1}
final["issues"].sort(key=lambda x: priority[x["severity"]], reverse=True)

with open("outputs/final_report.json", "w") as f:
    json.dump(final, f, indent=4)

print("Final report generated")