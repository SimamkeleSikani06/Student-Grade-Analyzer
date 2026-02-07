import sys
import csv
import statistics

def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python grades.py input.csv")
    
    students = []
    try:
        with open(sys.argv[1], "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    grade = int(row["grade"])
                except ValueError:
                    print(f"Invalid grade for {row['name']}, skipping")
                    continue
                students.append({"name": row["name"], "grade": grade})
    except FileNotFoundError:
        sys.exit("File not found")
    
    if not students:
        print("No valid data")
        return
    
    # Calculate average
    grades = [s["grade"] for s in students]
    avg = statistics.mean(grades)
    print(f"Average grade: {avg:.2f}")
    
    # Sort and print by name
    for student in sorted(students, key=lambda s: s["name"]):
        print(f"{student['name']}: {student['grade']}")
    
    # Parity check for fun (even/odd grades)
    for student in students:
        if student["grade"] % 2 == 0:
            print(f"{student['name']} has even grade")
        else:
            print(f"{student['name']} has odd grade")

if __name__ == "__main__":
    main()