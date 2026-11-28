# Initial list of student scores
scores = [88, 45, 92, 67, 73, 95, 81, 56, 78, 100, 62, 85, 90, 38, 71]

# Initialize tracking variables before processing the initial scores
grade_counts = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
passing_count = 0
failing_count = 0
score_sum = 0
highest_score = scores[0]
lowest_score = scores[0]

# Compute totals, min/max, pass/fail counts, and grade distribution in one pass
for score in scores:
    score_sum += score

    if score > highest_score:
        highest_score = score
    if score < lowest_score:
        lowest_score = score

    if score >= 90:
        grade_counts["A"] += 1
        passing_count += 1
    elif score >= 80:
        grade_counts["B"] += 1
        passing_count += 1
    elif score >= 70:
        grade_counts["C"] += 1
        passing_count += 1
    elif score >= 60:
        grade_counts["D"] += 1
        passing_count += 1
    else:
        grade_counts["F"] += 1
        failing_count += 1

total_scores = len(scores)
average_score = score_sum / total_scores
passing_pct = (passing_count / total_scores) * 100
failing_pct = (failing_count / total_scores) * 100

# Display formatted summary statistics and letter grade breakdown
print("=== Grade Analyzer ===")
print(f"Total scores: {total_scores}")
print(f"Average: {average_score:.1f}")
print(f"Highest: {highest_score}")
print(f"Lowest: {lowest_score}")
print(f"Passing: {passing_count} ({passing_pct:.1f}%)")
print(f"Failing: {failing_count} ({failing_pct:.1f}%)")

print("\nGrade Distribution:")
for letter in ["A", "B", "C", "D", "F"]:
    print(f"{letter}: {grade_counts[letter]} students")

# Allow adding extra scores until the user enters 'done' (case-insensitive)
print("\n--- Add More Scores ---")
running_sum = score_sum

while True:
    user_input = input("Enter a score (or 'done' to finish): ").strip()

    if user_input.lower() == "done":
        break

    try:
        new_score = float(user_input)
        # Keep valid exam scores within the standard 0-100 range
        if not 0 <= new_score <= 100:
            print("Invalid score. Please enter a number between 0 and 100.")
            continue

        scores.append(new_score)
        running_sum += new_score
        updated_avg = running_sum / len(scores)
        print(f"Updated average: {updated_avg:.1f}")
    except ValueError:
        print("Invalid input. Please enter a numeric score or 'done'.")

final_avg = running_sum / len(scores)
print(f"\nFinal average: {final_avg:.1f}")
