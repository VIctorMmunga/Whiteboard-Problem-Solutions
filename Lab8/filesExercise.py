# Name: victor MMunga
# Date: 10 -27-2025
# Lab: Files Exercise
# This script matches students to their scores, calculates totals,
# sum of scores, and average score, and outputs to grades.txt

def load_students(filename):
    students = {}
    with open(filename, 'r') as f:
        next(f)  
        for line in f:
            line = line.strip()
            if line:
                sid, name = line.split(',', 1)
                students[sid] = name
    return students
def load_scores(filename):
    scores = {}
    with open(filename, 'r') as f:
        next(f)  
        for line in f:
            line = line.strip()
            if line:
                sid, assignment, score = line.split(',')
                score = int(score.strip())
                if sid not in scores:
                    scores[sid] = []
                scores[sid].append(score)
    return scores
def calculate_grades(students, scores):
    grades = [["Student ID", "Name", "Total Scores", "Sum of All Scores", "Score Average"]]
    for sid, name in students.items():
        student_scores = scores.get(sid, [])
        total = len(student_scores)
        score_sum = sum(student_scores)
        avg = round(score_sum / total, 1) if total > 0 else 0.0
        grades.append([sid, name, str(total), str(score_sum), f"{avg:.1f}"])
    return grades
def save_grades(grades, filename="grades.txt"):
    with open(filename, 'w') as f:
        for i, row in enumerate(grades):
            line = ",".join(row)
            if i < len(grades) - 1:
                f.write(line + "\n")
            else:
                f.write(line)  
def main():
    students = load_students("students.txt")
    scores = load_scores("scores.txt")
    grades = calculate_grades(students, scores)
    save_grades(grades)
    print("grades.txt has been successfully created!")
if __name__ == "__main__":
    main()