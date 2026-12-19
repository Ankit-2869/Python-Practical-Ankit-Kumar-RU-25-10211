# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline

import csv
from html import escape
import json
from pathlib import Path
from statistics import mean
import xml.etree.ElementTree as ET

FOLDER = Path(__file__).resolve().parent
CSV_FILE = FOLDER / 'student_records.csv'
FIELDS = ['ID', 'Name', 'Branch', 'Score', 'Status']
THRESHOLD = 60
SAMPLE = [
    ('S001', 'Asha', 'CSE', 82, 'Pass'),
    ('S002', 'Ravi', 'ECE', 59, 'Pass'),
    ('S003', 'Neha', 'CSE', 92, 'Pass'),
    ('S004', 'Aman', 'ME', 73, 'Pass'),
    ('S005', 'Isha', 'ECE', 60, 'Pass'),
    ('S006', 'Zoya', 'CSE', 88, 'Pass'),
    ('S007', 'Rohan', 'ME', 39, 'Fail'),
    ('S008', 'Mira', 'ECE', 78, 'Pass'),
    ('S009', 'Kabir', 'ME', 65, 'Pass'),
    ('S010', 'Sana', 'CSE', 55, 'Pass'),
]


def create_sample_csv():
    with CSV_FILE.open('w', encoding='utf-8', newline='') as source:
        writer = csv.writer(source)
        writer.writerow(FIELDS)
        writer.writerows(SAMPLE)


def read_records():
    records = []
    with CSV_FILE.open('r', encoding='utf-8', newline='') as source:
        for row in csv.DictReader(source):
            row = {field: row[field].strip() for field in FIELDS}
            row['Score'] = int(row['Score'])
            records.append(row)
    return records


def make_summary(records):
    scores = [record['Score'] for record in records]
    counts = {}
    for record in records:
        branch = record['Branch']
        counts[branch] = counts.get(branch, 0) + 1
    return {'mean': round(mean(scores), 2), 'min': min(scores),
            'max': max(scores), 'count_by_branch': counts}


def write_xml(summary, clean_records):
    root = ET.Element('report', threshold=str(THRESHOLD))
    statistics = ET.SubElement(root, 'summary')
    for metric in ('mean', 'min', 'max'):
        ET.SubElement(statistics, metric).text = str(summary[metric])
    branches = ET.SubElement(statistics, 'count_by_branch')
    for branch, count in summary['count_by_branch'].items():
        ET.SubElement(branches, 'branch', name=branch).text = str(count)
    students = ET.SubElement(root, 'records')
    for record in clean_records:
        student = ET.SubElement(students, 'student')
        for field in FIELDS:
            ET.SubElement(student, field).text = str(record[field])
    tree = ET.ElementTree(root)
    ET.indent(tree, space='  ')
    tree.write(FOLDER / 'cleaned_students.xml', encoding='utf-8', xml_declaration=True)


def write_html(summary, clean_records):
    columns = ''.join(f'<th scope="col">{escape(field)}</th>' for field in FIELDS)
    rows = []
    for record in clean_records:
        cells = ''.join(f'<td>{escape(str(record[field]))}</td>' for field in FIELDS)
        rows.append('<tr>' + cells + '</tr>')
    branches = ', '.join(f'{escape(name)}: {count}'
                         for name, count in summary['count_by_branch'].items())
    page = f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Student Score Report</title>
<style>
body {{ font: 16px system-ui; margin: 2rem; color: #17223b; }}
table {{ border-collapse: collapse; }}
th, td {{ padding: .65rem; border: 1px solid #c5ccdf; text-align: left; }}
th {{ background: #334e83; color: white; }}
tbody tr:nth-child(even) {{ background: #edf1fb; }}
</style></head>
<body><h1>Student Score Report</h1>
<p>All records: mean {summary['mean']:.2f}, min {summary['min']}, max {summary['max']}.</p>
<p>Count by branch: {branches}.</p>
<table><caption>Cleaned records with score at least {THRESHOLD}</caption>
<thead><tr>{columns}</tr></thead><tbody>{''.join(rows)}</tbody></table>
</body></html>'''
    (FOLDER / 'cleaned_students.html').write_text(page + '\n', encoding='utf-8')


def main():
    if not CSV_FILE.exists():
        create_sample_csv()
    records = read_records()
    if not records:
        print('No records in the CSV; nothing exported.')
        return
    summary = make_summary(records)
    clean_records = [record for record in records if record['Score'] >= THRESHOLD]
    output = {'threshold': THRESHOLD, 'summary': summary, 'records': clean_records}
    with (FOLDER / 'cleaned_students.json').open('w', encoding='utf-8') as destination:
        json.dump(output, destination, indent=2, ensure_ascii=False)
        destination.write('\n')
    write_xml(summary, clean_records)
    write_html(summary, clean_records)
    print(f'Read {len(records)} records; exported {len(clean_records)} with score >= {THRESHOLD}.')
    print(f"Mean: {summary['mean']:.2f}; minimum: {summary['min']}; maximum: {summary['max']}")
    print('Count by branch:', summary['count_by_branch'])
    print('Saved cleaned_students.json, cleaned_students.xml, and cleaned_students.html.')


if __name__ == '__main__':
    main()
