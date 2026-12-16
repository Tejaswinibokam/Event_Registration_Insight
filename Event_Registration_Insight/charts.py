
import csv
import matplotlib.pyplot as plt

events = {}

# Read CSV file
with open("registrations.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:

        event = row.get("Event")

        # Skip empty event names
        if event is None or event.strip() == "":
            continue

        event = event.strip()

        if event in events:
            events[event] += 1
        else:
            events[event] = 1

# Check whether data is available
if not events:
    print("No valid registration data found!")

else:
    names = list(events.keys())
    counts = list(events.values())

    # Bar Chart
    plt.figure(figsize=(8, 5))
    plt.bar(names, counts)

    plt.title("Event-wise Registrations")
    plt.xlabel("Events")
    plt.ylabel("Number of Registrations")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

    # Pie Chart
    plt.figure(figsize=(6, 6))
    plt.pie(
        counts,
        labels=names,
        autopct="%1.1f%%"
    )

    plt.title("Event Popularity")
    plt.tight_layout()
    plt.show()

    print("Charts created successfully!")
