from pathlib import Path
import subprocess
import sys
#numbers is a parameter that acts like a list
def calculate_average(numbers):
    """Return the average of a list of numbers, or 0 if the list is empty."""
#This checks whether the list is empty [], empty is treated as false so 'not numbers' allows it to be true;0 is returned so we do not receive an error due to / by the length of an empty list
    if not numbers:
       return 0
#total variable starts at 0, the for loop goes to each number in the list and adds it to total
    total = 0
    for number in numbers:
        total += number
    
    return total / len(numbers)
#finds largest & smallest values with a loop; if the list is empty, there is no max/min, None means no value exists; "both" min & max value begin with the 1st # in the list; [0] 1st item is used to initialize
def find_max_and_min(numbers):
    """Return a tuple containing the maximum and minimum values in a list."""
    if not numbers:
        return (None, None)
    max_value = numbers[0]
    min_value = numbers[0]

    for number in numbers[1:]:
        if number > max_value:
            max_value = number
        if number < min_value:
            min_value = number

    return (max_value, min_value)

# If the item matches the value the count increases by 1 eg:(item 5, target 5 = count 1)(item 8, target 5, count stays 1))(item 5, target 5, count = 2)
def count_occurances(items, target):
    """Return the number of times a target value appears in a list."""
    count = 0
    for item in items:
        if item == target:
            count += 1
    return count
#the text is prepared for comparison, spaces are removed, all letters convert to lowercase, ::-1 reverses the string
def is_palindrome(text):
    """Return True if text is a palindrome, ignoring spaces and letter case."""
    cleaned_text = text.replace(" ", "").lower()
    return cleaned_text == cleaned_text[::-1]
#creates a report as a string, returns it instead of printing it; calls the above function,
def create_report(title, scores):
    """Return a formatted score report using the average, maximum, and minimum"""
    average = calculate_average(scores)
    max_value, min_value = find_max_and_min(scores)
#creates 1 formatted string; adds the report title & then moves to the next line; len used here matches the len of the title; return report sends the completed report back to the code that called the function
    report = (
        f"{title}\n"
        f"{'-' * len(title)}\n"
        f"Scores: {scores}\n"
        f"Average: {average:.2f}\n"
        f"Maximum: {max_value}\n"
        f"Minimum: {min_value}"
    )

    return report
#Test section
if __name__=="__main__":
    
#Test list to test each function
    test_scores = [85, 92, 78, 95, 88, 70, 93]
#calls each function & prints the return value
    print(f"Average: {calculate_average(test_scores)}")

    print(f"Max/Min: {find_max_and_min(test_scores)}")

    print(f"Count of 85: {count_occurances(test_scores, 85)}")

    print(f"'racecar' palindrome: {is_palindrome('racecar')}")
    print(f"'hello' palindrome: {is_palindrome('hello')}")
#prints a blank line
    print()

    print(create_report("Class Scores", test_scores))
