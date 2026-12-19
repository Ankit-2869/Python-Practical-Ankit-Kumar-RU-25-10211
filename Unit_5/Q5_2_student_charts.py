# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

FOLDER = Path(__file__).resolve().parent
SUBJECTS = ['Python', 'Math', 'English', 'AIML', 'Statistics']
GRADES = ['A', 'B', 'C', 'D', 'F']


def grade(percent):
    # Sample cutoffs: A >= 90, B >= 80, C >= 70, D >= 60, otherwise F.
    for label, minimum in zip(GRADES, [90, 80, 70, 60, 0]):
        if percent >= minimum:
            return label


def save(fig, filename):
    fig.tight_layout()
    fig.savefig(FOLDER / filename, dpi=220, bbox_inches='tight')
    plt.close(fig)


def main():
    records = []
    for index in range(24):
        profile = 53 + (index % 5) * 10
        record = {'Student': f'Student {index + 1:02d}',
                  'Section': 'Red' if index < 12 else 'Blue'}
        for subject_index, subject in enumerate(SUBJECTS):
            mark = profile + (index * 3 + subject_index * 5) % 13 - 6
            record[subject] = max(0, min(100, mark))
        records.append(record)
    scores = pd.DataFrame(records)
    scores['Total'] = scores[SUBJECTS].sum(axis=1)
    scores['Percentage'] = scores['Total'] / len(SUBJECTS)
    scores['Grade'] = scores['Percentage'].map(grade)
    scores.to_csv(FOLDER / 'student_performance.csv', index=False)
    scores[SUBJECTS].mean().round(2).rename('Average').to_csv(FOLDER / 'subject_averages.csv', index_label='Subject')

    means = scores.groupby('Section')[SUBJECTS].mean().transpose()
    fig, ax = plt.subplots(figsize=(9, 5))
    means.plot.bar(ax=ax, color=['#3277a8', '#df704e'], rot=0)
    ax.set(title='Average Marks by Subject and Section', xlabel='Subject',
           ylabel='Marks out of 100', ylim=(0, 110))
    ax.legend(title='Section')
    ax.grid(axis='y', alpha=0.25)
    for bars in ax.containers:
        ax.bar_label(bars, fmt='%.1f', padding=2)
    save(fig, 'subject_average_bar.png')

    distribution = scores['Grade'].value_counts().reindex(GRADES, fill_value=0)
    largest_grade = distribution.idxmax()
    fig, ax = plt.subplots(figsize=(7, 5))
    wedges, _, _ = ax.pie(distribution, autopct='%.1f%%', startangle=90,
                          explode=[0.1 if label == largest_grade else 0 for label in GRADES],
                          colors=['#368a69', '#2878a5', '#ecbb4e', '#ef8556', '#b7546d'])
    ax.set_title('Grade Distribution')
    ax.legend(wedges, GRADES, title='Grade', loc='center left', bbox_to_anchor=(1, 0.5))
    save(fig, 'grade_distribution_pie.png')

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(scores['Percentage'], bins=range(0, 101, 10), color='#7066a8',
            edgecolor='white', label='Overall percentages')
    ax.set(title='Overall Percentage Distribution', xlabel='Percentage (%)', ylabel='Number of Students')
    ax.legend()
    ax.grid(axis='y', alpha=0.25)
    save(fig, 'percentage_histogram.png')
    print(f'Analyzed {len(scores)} students; saved CSVs and three chart PNGs.')


if __name__ == '__main__':
    main()
