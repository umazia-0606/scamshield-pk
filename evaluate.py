import csv
from analyzer import analyze

total = correct = 0
false_alarms = []
missed_scams = []

with open("dataset.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        verdict = analyze(row["message"])["verdict"]
        predicted = "SAFE" if verdict == "SAFE" else "SCAM"
        total += 1
        if predicted == row["label"]:
            correct += 1
        elif row["label"] == "SAFE":
            false_alarms.append(row["message"])
        else:
            missed_scams.append(row["message"])

print(f"Accuracy: {correct}/{total} = {correct / total * 100:.1f}%")

print("\nSAFE message ko scam kaha (false alarm):")
for m in false_alarms:
    print(" -", m)

print("\nScam ko SAFE kaha (pakda nahi):")
for m in missed_scams:
    print(" -", m)
