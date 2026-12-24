from detector import find_names

examples = [
    ("Maria Lopez sent the invoice.", ["Maria Lopez"]),
    ("Charlotte called me about rent.", ["Charlotte"]),
    ("I flew to Jordan last summer.", []),
    ("James Carter met Aisha Brown at Target.", ["James Carter", "Aisha Brown"]),
    ("Daniel Brooks approved the payment.", ["Daniel Brooks"]),
    ("Priya Sharma submitted the report.", ["Priya Sharma"]),
    ("Wei Chen scheduled the meeting.", ["Wei Chen"]),
    ("Fatima Hassan updated the spreadsheet.", ["Fatima Hassan"]),
    ("Diego Ramirez requested a refund.", ["Diego Ramirez"]),
    ("Amara Okafor completed the assignment.", ["Amara Okafor"]),
    ("Hana Kim sent the confirmation email.", ["Hana Kim"]),
    ("Luca Romano reviewed the documents.", ["Luca Romano"]),
    ("Jamal called about the appointment.", ["Jamal"]),
    ("Sofia finished the project.", ["Sofia"]),
    ("Aarav sent me a message.", ["Aarav"]),
    ("Amazon delivered the package yesterday.", []),
    ("We visited Charlotte last weekend.", []),
    ("Samsung released a new phone.", []),
    ("maya patel sent the email.", ["maya patel"]),
    ("Omar Ali and Elena Cruz attended the meeting.", ["Omar Ali", "Elena Cruz"]),
]

caught = 0
missed = 0
false_alarms = 0

for text, real_names in examples: 
    found = find_names(text)
    for name in real_names:
        if name in found:
            caught = caught + 1
        else:
            missed = missed + 1
            print("MISSED:", name, "|", text)
    for name in found:
        if name not in real_names:
            false_alarms = false_alarms + 1
            print("FALSE ALARM:", name, "|", text)

print("Caught:", caught)
print("Missed:", missed)
print("False alarms:", false_alarms)

recall = caught / (caught + missed)
precision = caught / (caught + false_alarms)

print("Recall:", round(recall, 2))
print("Precision:", round(precision, 2))