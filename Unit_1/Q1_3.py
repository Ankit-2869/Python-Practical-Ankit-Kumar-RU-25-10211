# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 1 | Question: 1.3
"""Immutable gradebook, with four subjects marked out of 100."""

PASS_MARK = 40


def letter_grade(percentage):
    # Assumed grade cutoffs because the question does not specify them.
    if percentage >= 80:
        return 'A'
    if percentage >= 70:
        return 'B'
    if percentage >= 60:
        return 'C'
    if percentage >= 50:
        return 'D'
    return 'F'


def get_marks():
    while True:
        try:
            marks = tuple(map(float, input('Enter four marks, separated by spaces: ').split()))
            if len(marks) == 4 and all(0 <= mark <= 100 for mark in marks):
                return marks
        except ValueError:
            pass
        print('Please enter exactly four numbers from 0 to 100.')


def main():
    while True:
        try:
            n = int(input('Number of students: '))
            if n > 0:
                break
        except ValueError:
            pass
        print('Enter a positive whole number.')

    records = []
    for i in range(n):
        print(f'\nStudent {i + 1}')
        roll = input('Student ID: ').strip()
        name = input('Name: ').strip()
        records.append((roll, name, get_marks()))
    gradebook = tuple(records)

    subject_totals = [0.0] * 4
    passed_all = 0
    results = []
    print(f'\n{"ID":<12}{"Name":<18}{"Total":>8}{"%":>9}{"Grade":>8}')
    for roll, name, marks in gradebook:
        m1, m2, m3, m4 = marks
        total = m1 + m2 + m3 + m4
        percentage = total / 4
        results.append((percentage, roll, name))
        for index, mark in enumerate(marks):
            subject_totals[index] += mark
        if all(mark >= PASS_MARK for mark in marks):
            passed_all += 1
        print(f'{roll:<12}{name:<18}{total:>8.2f}{percentage:>9.2f}{letter_grade(percentage):>8}')

    ranking = sorted(results, key=lambda result: result[0], reverse=True)
    high, _, topper = ranking[0]
    low, _, lowest = ranking[-1]
    print(f'\nClass topper: {topper} ({high:.2f}%)')
    print(f'Lowest scorer: {lowest} ({low:.2f}%)')
    for index, total in enumerate(subject_totals, 1):
        print(f'Subject {index} average: {total / n:.2f}')
    print(f'Passed each subject (at least {PASS_MARK}): {passed_all}')
    print('Ranked student names:', tuple(result[2] for result in ranking))


if __name__ == '__main__':
    main()