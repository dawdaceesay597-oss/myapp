import csv
import os

FILE = "data.csv"
REGIONS = ["Banjul", "Kanifing", "Brikama", "Mansakonko", "Kerewan", "Kuntaur", "Janjanbureh", "Basse"]
QUALIFICATIONS = ["Diploma", "Advanced Diploma", "Degree"]

def add_respondent():
    print("\n--- Add New Respondent ---")
    name = input("Name: ")
    print("Regions:", ", ".join(REGIONS))
    region = input("Region: ")
    print("Qualifications:", ", ".join(QUALIFICATIONS))
    qual = input("Qualification: ")
    score = input("Satisfaction 1-5 (1=Very Low, 5=Very High): ")
    exists = os.path.exists(FILE)
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["Name", "Region", "Qualification", "Satisfaction"])
        writer.writerow([name, region, qual, score])
    print("Saved!")

def view_data():
    print("\n--- All Responses ---")
    if not os.path.exists(FILE):
        print("No data yet.")
        return
    with open(FILE, encoding="utf-8") as f:
        print(f.read())

def analyse():
    print("\n--- Analysis ---")
    if not os.path.exists(FILE):
        print("No data yet.")
        return
    with open(FILE, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"Total respondents: {len(rows)}")
    print("\nBy Region:")
    for r in REGIONS:
        count = sum(1 for row in rows if row["Region"] == r)
        if count > 0:
            print(f"  {r}: {count}")
    print("\nAvg Satisfaction by Qualification:")
    for q in QUALIFICATIONS:
        scores = [int(row["Satisfaction"]) for row in rows if row["Qualification"] == q and row["Satisfaction"].isdigit()]
        if scores:
            print(f"  {q}: {sum(scores)/len(scores):.2f} (n={len(scores)})")
    all_scores = [int(row["Satisfaction"]) for row in rows if row["Satisfaction"].isdigit()]
    if all_scores:
        print(f"\nOverall Avg Satisfaction: {sum(all_scores)/len(all_scores):.2f}")

while True:
    print("\n=== GRCT - Gambian Research & Consultancy Technology ===")
    print("1. Add Respondent")
    print("2. View All Data")
    print("3. Analyse Data")
    print("4. Exit")
    choice = input("Choose 1-4: ")
    if choice == "1":
        add_respondent()
    elif choice == "2":
        view_data()
    elif choice == "3":
        analyse()
    elif choice == "4":
        print("Thank you! Data saved in data.csv")
        break
    else:
        print("Invalid choice, try again")