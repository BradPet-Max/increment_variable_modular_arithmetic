
# 1.1 - Round all numbers in a list to the nearest 10

def round_to_tens(numbers):
    """
    Takes a list of numbers and returns a new list with all values
    rounded to the nearest 10, using a while loop.
    """
    rounded = []
    i = 0

    while i < len(numbers):
        rounded.append(round(numbers[i], -1))  # -1 rounds to nearest 10
        i += 1

    return rounded


# --- Example usage ---
print("1.1 - round_to_tens()")
sample = [13, 27, 45, 82, 95, 3, 66, 151]
print(f"  Input  : {sample}")
print(f"  Output : {round_to_tens(sample)}")



# 1.2 - Increment numbers < 40 by 2, return (new_list, count_under_50)

def increment_list(numbers):
    """
    Takes a list of numbers. Uses a while loop to increment values
    that are less than 40 by 2.
    Returns a tuple (new_list, n) where:
        - new_list is the updated list
        - n is the count of elements in new_list that are less than 50
    """
    updated = []
    i = 0

    # Increment numbers less than 40 by 2
    while i < len(numbers):
        if numbers[i] < 40:
            updated.append(numbers[i] + 2)
        else:
            updated.append(numbers[i])
        i += 1

    # Count elements less than 50 in the updated list
    count = 0
    j = 0
    while j < len(updated):
        if updated[j] < 50:
            count += 1
        j += 1

    return (updated, count)


# --- Example usage ---
print("\n1.2 - increment_list()")
sample2 = [35, 42, 28, 60, 39, 51, 15, 48]
result  = increment_list(sample2)
print(f"  Input         : {sample2}")
print(f"  Updated list  : {result[0]}")
print(f"  Count under 50: {result[1]}")

sample3 = [10, 20, 30, 40, 50, 60]
result2 = increment_list(sample3)
print(f"\n  Input         : {sample3}")
print(f"  Updated list  : {result2[0]}")
print(f"  Count under 50: {result2[1]}")