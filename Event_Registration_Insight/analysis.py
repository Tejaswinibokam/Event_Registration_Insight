
import csv

file_name = "registrations.csv"

# Read CSV file
with open(file_name, "r") as file:
    reader = csv.DictReader(file)
    data = list(reader)

# Total registrations
total = len(data)

# Unique participants
participants = set()

# Count event registrations
events = {}

for row in data:

    participants.add(row["Email"])

    event = row["Event"]

    if event in events:
        events[event] += 1
    else:
        events[event] = 1

# Display results
print("EVENT REGISTRATION INSIGHTS")
print("---------------------------")

print("Total Registrations:", total)

print("Unique Participants:", len(participants))

print("\nEvent-wise Registrations:")

for event, count in events.items():
    print(event, ":", count)

# Most popular event
if events:
    popular = max(events, key=events.get)
    print("\nMost Popular Event:", popular)
else:
    print("\nNo event registrations found.")
