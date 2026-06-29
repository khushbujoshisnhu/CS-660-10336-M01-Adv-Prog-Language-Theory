# CS 660: Week 5 Activity 
# Name: Khushbu Joshi

'''
  Imperative Programming Approach
'''

def imperative_solution(numbers):
    result = []
    # Imperative style uses step-by-step instructions
    for num in numbers:
        # Decision: check if number is odd
        if num % 2 != 0:
            # If odd, square it and add to result
            result.append(num ** 2)
    return result

'''
 Object-Oriented Programming Approach
'''

class NumberProcessor:
    # Constructor stores the list as object data
    def __init__(self, numbers):
        self.numbers = numbers

    def process_numbers(self):
        result = []
        # Object uses method to process its own data
        for num in self.numbers:
            # Decision: keep only odd numbers
            if num % 2 != 0:
                result.append(num ** 2)
        return result

'''
 Functional Programming Approach
'''

def functional_solution(numbers):
    # filter() keeps only odd numbers
    odd_numbers = filter(lambda x: x % 2 != 0, numbers)
    # map() squares each odd number
    squared_numbers = map(lambda x: x ** 2, odd_numbers)
    # convert result back to list
    return list(squared_numbers)

'''
	Main Program
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print("Original List:", numbers)
print()
print("Imperative Solution:")
print(imperative_solution(numbers))

print()
print("Object-Oriented Solution:")
processor = NumberProcessor(numbers)
print(processor.process_numbers())

print()
print("Functional Solution:")
print(functional_solution(numbers))