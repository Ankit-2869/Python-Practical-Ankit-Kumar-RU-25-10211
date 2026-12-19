# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 1 | Question: 1.2
"""Text forensics and password-policy auditor."""

import re


def mask_contacts(text):
    email_pattern = r"\b([A-Za-z0-9_.+-]+)@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b"
    text = re.sub(email_pattern, lambda m: m[1][:1] + '***@' + m[2], text)
    return re.sub(r'(?<!\d)\d{10}(?!\d)', lambda m: '******' + m[0][-4:], text)


def main():
    paragraph = input('Enter a paragraph: ')
    password = input('Enter a sample password (not your real password): ')
    words = re.findall(r"\w+(?:'\w+)*", paragraph)
    sentences = [piece for piece in re.split(r'[.!?]+(?=\s|$)', paragraph) if piece.strip()]
    counts = dict.fromkeys(('uppercase', 'lowercase', 'digits', 'special symbols', 'spaces'), 0)
    for char in paragraph:
        if char.isupper():
            counts['uppercase'] += 1
        elif char.islower():
            counts['lowercase'] += 1
        elif char.isdigit():
            counts['digits'] += 1
        elif char.isspace():
            counts['spaces'] += 1
        else:
            counts['special symbols'] += 1

    palindromes = []
    for word in words:
        lower = word.casefold()
        if word.isalpha() and len(word) > 1 and lower == lower[::-1]:
            palindromes.append(word)

    print('\nWord count:', len(words))
    print('Sentence count:', len(sentences))
    for label, count in counts.items():
        print(f'{label.title()}: {count}')
    print('Palindrome words:', ', '.join(palindromes) or 'None')
    print('Reversed words:', ' '.join(word[::-1] for word in words) or 'None')
    print('Masked preview:', mask_contacts(paragraph))

    rules = [
        ('At least 10 characters', len(password) >= 10),
        ('Mixed case', any(c.isupper() for c in password) and any(c.islower() for c in password)),
        ('Contains a digit', any(c.isdigit() for c in password)),
        ('Contains a symbol', any(not c.isalnum() and not c.isspace() for c in password)),
        ('No spaces', not any(c.isspace() for c in password)),
    ]
    for label, passed in rules:
        print(f'{label}: {"Pass" if passed else "Fail"}')
    print(f'Strength score: {sum(passed for _, passed in rules)}/5')


if __name__ == '__main__':
    main()