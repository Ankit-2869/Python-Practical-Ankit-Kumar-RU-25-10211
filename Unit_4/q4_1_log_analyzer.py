# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

FOLDER = Path(__file__).resolve().parent
LOG_FILE = FOLDER / 'server.log'
REPORT_FILE = FOLDER / 'report.txt'
AUDIT_FILE = FOLDER / 'audit.txt'
LEVELS = ('INFO', 'WARNING', 'ERROR')
EVENTS = [
    ('INFO', 'Server started successfully'),
    ('INFO', 'Database connection opened'),
    ('WARNING', 'Disk usage is high'),
    ('INFO', 'User session started'),
    ('ERROR', 'Database connection timed out'),
    ('INFO', 'Database connection restored'),
    ('WARNING', 'Cache usage is high'),
    ('INFO', 'User request completed'),
    ('ERROR', 'User request failed'),
    ('INFO', 'User session ended'),
]


def create_sample_log():
    with LOG_FILE.open('w', encoding='utf-8') as log:
        for minute in range(20):
            level, message = EVENTS[minute % len(EVENTS)]
            log.write(f'2026-12-20 09:{minute:02d}:00 {level} {message}\n')


def main():
    if not LOG_FILE.exists():
        create_sample_log()
    with LOG_FILE.open('r', encoding='utf-8') as log:
        contents = log.read()

    lines = contents.splitlines()
    words = re.findall(r'\b[A-Za-z]+\b', contents.lower())
    levels = Counter()
    for line in lines:
        fields = line.split(maxsplit=3)
        if len(fields) >= 3 and fields[2] in LEVELS:
            levels[fields[2]] += 1

    report = [
        'SERVER LOG ANALYSIS',
        '-------------------',
        f'Total lines: {len(lines)}',
        f'Total words (alphabetic): {len(words)}',
        f'Total characters (including line breaks): {len(contents)}',
        '',
        'Severity counts:',
    ]
    for level in LEVELS:
        report.append(f'{level}: {levels[level]}')
    report.append('\nMost frequent words:')
    for word, count in Counter(words).most_common(5):
        report.append(f'{word}: {count}')

    with REPORT_FILE.open('w', encoding='utf-8') as output:
        output.write('\n'.join(report) + '\n')
    with AUDIT_FILE.open('a', encoding='utf-8') as audit:
        audit.write(f'{datetime.now().isoformat(timespec="seconds")} - Analyzed {len(lines)} lines\n')
    print('\n'.join(report))
    print('\nSaved report.txt; appended audit.txt.')


if __name__ == '__main__':
    main()
