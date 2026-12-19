# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    pass


OPERATIONS = {
    '1': ('Addition', 2),
    '2': ('Subtraction', 2),
    '3': ('Multiplication', 2),
    '4': ('Division', 2),
    '5': ('Power', 2),
    '6': ('Square root', 1),
    '7': ('Natural logarithm', 1),
    '8': ('Sine (degrees)', 1),
    '9': ('Cosine (degrees)', 1),
    '10': ('Tangent (degrees)', 1),
}


def read_number(prompt):
    value = float(input(prompt))
    if not math.isfinite(value):
        raise ValueError('Enter a finite number.')
    return value


def calculate(choice, first, second=None):
    if choice == '1':
        result = first + second
    elif choice == '2':
        result = first - second
    elif choice == '3':
        result = first * second
    elif choice == '4':
        result = first / second
    elif choice == '5':
        result = math.pow(first, second)
    elif choice == '6':
        if first < 0:
            raise NegativeSqrtError('Square root requires a nonnegative number.')
        result = math.sqrt(first)
    elif choice == '7':
        result = math.log(first)
    elif choice == '8':
        result = math.sin(math.radians(first))
    elif choice == '9':
        result = math.cos(math.radians(first))
    elif choice == '10':
        radians = math.radians(first)
        if abs(math.cos(radians)) < 1e-12:
            raise ValueError('Tangent is undefined for this angle.')
        result = math.tan(radians)
    else:
        raise ValueError('Unknown operation.')
    if not math.isfinite(result):
        raise OverflowError('The result is outside the finite number range.')
    return result


def show_history(history):
    if not history:
        print('No successful calculations yet.')
    for index, entry in enumerate(history, 1):
        inputs = ', '.join(f'{value:g}' for value in entry['inputs'])
        print(f"{index}. {entry['operation']}({inputs}) = {entry['result']:.10g}")


def main():
    history = []
    while True:
        print('\nScientific Calculator')
        for key, (name, _) in OPERATIONS.items():
            print(f'{key}. {name}')
        choice = input('Choice (H for history, 0 to exit): ').strip().lower()
        if choice == '0':
            break
        if choice == 'h':
            show_history(history)
            continue
        if choice not in OPERATIONS:
            print('Invalid choice.')
            continue
        name, count = OPERATIONS[choice]
        status = 'failed'
        try:
            inputs = [read_number(f'Value {i + 1}: ') for i in range(count)]
            result = calculate(choice, *inputs)
        except NegativeSqrtError as error:
            print('Square root error:', error)
        except ZeroDivisionError:
            print('Division by zero is not allowed.')
        except OverflowError as error:
            print('Overflow error:', error)
        except ValueError as error:
            print('Input or domain error:', error)
        else:
            history.append({'operation': name, 'inputs': inputs, 'result': result})
            status = 'successful'
            print(f'Result: {result:.10g}')
        finally:
            print(f'Audit: {name} {status}; history contains {len(history)} valid calculation(s).')


if __name__ == '__main__':
    main()
