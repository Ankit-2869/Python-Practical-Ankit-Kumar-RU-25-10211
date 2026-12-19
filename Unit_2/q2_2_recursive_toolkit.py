# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations = 0


def fibonacci(count, first=0, second=1):
    if count == 0:
        return []
    return [first] + fibonacci(count - 1, second, first + second)


def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


def recursive_sum(values, index=0):
    if index == len(values):
        return 0
    return values[index] + recursive_sum(values, index + 1)


def binary_search(values, target, left=0, right=None):
    if right is None:
        right = len(values) - 1
    if left > right:
        return -1
    middle = (left + right) // 2
    if values[middle] == target:
        return middle
    if target < values[middle]:
        return binary_search(values, target, left, middle - 1)
    return binary_search(values, target, middle + 1, right)


def pipeline(values, discount_percent=10):
    cleaned = list(filter(lambda number: number >= 0, values))
    evens = list(filter(lambda number: number % 2 == 0, cleaned))
    discounted = list(map(lambda number: round(number * (1 - discount_percent / 100), 2), evens))
    squared = list(map(lambda number: number ** 2, evens))
    return cleaned, evens, discounted, squared


def record_operation(action):
    global operations
    local_increment = 1  # This exists only inside the function.
    operations += local_increment
    print(f'{action} completed. Total successful operations: {operations}')


def read_numbers():
    values = list(map(int, input('Space-separated integers: ').split()))
    if not values or len(values) > 100:
        raise ValueError('Enter between 1 and 100 integers.')
    return values


def read_count(prompt):
    number = int(input(prompt))
    if not 0 <= number <= 100:
        raise ValueError('Enter an integer from 0 to 100.')
    return number


def main():
    while True:
        print('\n1 Fibonacci | 2 Factorial | 3 List sum | 4 Binary search | 5 Data pipeline | 0 Exit')
        choice = input('Choice: ').strip()
        try:
            if choice == '0':
                print(f'Total successful operations: {operations}')
                break
            if choice == '1':
                print('Fibonacci:', fibonacci(read_count('How many terms? ')))
                record_operation('Fibonacci')
            elif choice == '2':
                print('Factorial:', factorial(read_count('Number: ')))
                record_operation('Factorial')
            elif choice == '3':
                print('Sum:', recursive_sum(read_numbers()))
                record_operation('List sum')
            elif choice == '4':
                values = sorted(read_numbers())
                target = int(input('Target: '))
                index = binary_search(values, target=target)
                print('Sorted list:', values)
                print(f'Found at index {index}.' if index >= 0 else 'Not found.')
                record_operation('Binary search')
            elif choice == '5':
                cleaned, evens, discounted, squared = pipeline(read_numbers(), discount_percent=10)
                print('After removing negatives:', cleaned)
                print('Even values:', evens)
                print('Even values after 10% discount:', discounted)
                print('Squares of even values:', squared)
                record_operation('Data pipeline')
            else:
                print('Invalid choice.')
        except ValueError as error:
            print('Input error:', error)


if __name__ == '__main__':
    main()
