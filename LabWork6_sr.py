# Task 1

def average_positive(numbers):

    try:
        if not isinstance(numbers, list):
            raise TypeError("Input data must be a list.")

        for element in numbers:
            if not isinstance(element, (int, float)):
                raise ValueError("The list must contain only numbers.")

        positives = [num for num in numbers if num > 0]

        if len(positives) == 0:
            return 0

        return sum(positives) / len(positives)

    except (TypeError, ValueError) as error:
        print(f"Error: {error}")
        return 0


result = average_positive([1, "x", 3])
print(result)


# Task 2

def flatten_list(data):

    try:
        if not isinstance(data, list):
            raise TypeError("Input data must be a list.")

        result = []

        for element in data:
            if isinstance(element, list):
                result.extend(flatten_list(element))  # recursion
            elif isinstance(element, (int, float)):
                result.append(element)
            else:
                raise ValueError("The list may contain only numbers or nested lists.")

        return result

    except (TypeError, ValueError) as error:
        print(f"Error: {error}")


print("Task 2")

result2 = flatten_list([1, [5, [9, 10], 2], -3, [4]])
print(result2)


# Task 3

class CustomStopIterator:
    def __init__(self, data):
        if not hasattr(data, "__iter__"):
            raise TypeError("The object is not iterable.")
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration

        element = self.data[self.index]
        self.index += 1

        if element == "STOP":
            raise StopIteration

        return element


print("Task 3")

iterator = CustomStopIterator(["apple", "banana", "STOP", "cherry"])
for item in iterator:
    print(item)


# Task 4

def even_number_generator(start, end):
    try:
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("Start and end values must be integers.")
        if start > end:
            raise ValueError("Start value must be less than or equal to the end value.")

        for number in range(start, end + 1):
            if number % 2 == 0:
                yield number

    except (TypeError, ValueError) as error:
        print(f"Error: {error}")
        return


print("Task 4")

for num in even_number_generator(7, 25):
    print(num)
