


import pandas as pd
import random
from itertools import product

# Make results reproducible
random.seed(42)

# Four categories with 10 seed tickets each.
# Each ticket has a category and priority label.

seeds = {
    "Fees & Payments": [
        ("My tuition fee payment failed and the deadline is tomorrow.", "High"),
        ("I was charged twice for the same semester.", "High"),
        ("My scholarship payment has not been credited before the deadline.", "High"),
        ("I cannot download my fee receipt.", "Medium"),
        ("My fee payment status is still showing pending.", "Medium"),
        ("I need help updating my payment details.", "Medium"),
        ("I would like to know the tuition fee structure.", "Low"),
        ("Can you explain the available scholarship options?", "Low"),
        ("I want information about the refund policy.", "Low"),
        ("Where can I find my previous semester fee receipts?", "Low"),
    ],

    "Academics": [
        ("I cannot access the exam portal and my exam is tomorrow.", "High"),
        ("My examination registration failed before the deadline.", "High"),
        ("My result is incorrect and the correction deadline is today.", "High"),
        ("My attendance percentage is not updated.", "Medium"),
        ("I cannot download my assignment submission receipt.", "Medium"),
        ("My class timetable has conflicting lecture timings.", "Medium"),
        ("When will the next semester timetable be published?", "Low"),
        ("Where can I find the examination syllabus?", "Low"),
        ("I want information about the grading system.", "Low"),
        ("When will the semester results be announced?", "Low"),
    ],

    "IT & Technical Support": [
        ("The student portal is completely inaccessible before my exam.", "High"),
        ("I cannot log in to the university system before the submission deadline.", "High"),
        ("The campus network is down and our online examination starts shortly.", "High"),
        ("My university email account is not working.", "Medium"),
        ("The student portal displays an unexpected error.", "Medium"),
        ("The campus Wi-Fi keeps disconnecting.", "Medium"),
        ("How can I change my portal password?", "Low"),
        ("Where can I find instructions for using the student portal?", "Low"),
        ("I want to know how to connect to campus Wi-Fi.", "Low"),
        ("Can I get information about available computer lab software?", "Low"),
    ],

    "Hostel & Facilities": [
        ("There is an electrical safety issue in my hostel room.", "High"),
        ("There is no drinking water in our hostel building.", "High"),
        ("The hostel entrance security system is not working.", "High"),
        ("The water tap in my room is leaking.", "Medium"),
        ("My hostel room fan is not working.", "Medium"),
        ("The bathroom needs urgent cleaning.", "Medium"),
        ("What are the hostel admission procedures?", "Low"),
        ("What are the hostel visiting hours?", "Low"),
        ("Can I get information about hostel room facilities?", "Low"),
        ("I would like to know the hostel fee structure.", "Low"),
    ]
}

# Different ways students may begin and end their tickets
openers = [
    "Hello.",
    "Hi support team.",
    "Good morning.",
    "I need assistance.",
    "Please help."
]

closers = [
    "Please resolve this issue.",
    "Kindly look into this matter.",
    "I would appreciate your assistance.",
    "Please let me know what to do.",
    "Thank you for your support."
]

# Generate ticket variations
records = []

for category, tickets in seeds.items():

    for issue, priority in tickets:

        # Generate 25 different opener/closer combinations
        combinations = list(product(openers, closers))
        selected = random.sample(combinations, 25)

        for opener, closer in selected:

            ticket_text = f"{opener} {issue} {closer}"

            records.append({
                "ticket_text": ticket_text,
                "category": category,
                "priority": priority
            })

# Shuffle the dataset
random.shuffle(records)

# Create DataFrame
df = pd.DataFrame(records)

# Add unique ticket IDs
df.insert(
    0,
    "ticket_id",
    [f"TKT{i:04d}" for i in range(1, len(df) + 1)]
)

# Save dataset
df.to_csv("data/tickets.csv", index=False)

# Display results
print("Dataset created successfully!")
print("Total tickets:", len(df))

print("\nCategory distribution:")
print(df["category"].value_counts())

print("\nPriority distribution:")
print(df["priority"].value_counts())

print("\nFirst 5 tickets:")
print(df.head())

print("\nDataset saved to data/tickets.csv")

