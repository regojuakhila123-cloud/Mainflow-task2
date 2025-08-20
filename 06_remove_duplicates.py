def remove_duplicates(lst):
    unique = []
    for item in lst:
        if item not in unique:
            unique.append(item)
    return unique

# Example run
print("Unique [1,2,2,3,4,4]:", remove_duplicates([1,2,2,3,4,4]))
