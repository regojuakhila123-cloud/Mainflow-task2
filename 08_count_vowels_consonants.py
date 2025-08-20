def count_vowels_consonants(s):
    vowels = set("aeiouAEIOU")
    v_count = c_count = 0
    for ch in s:
        if ch.isalpha():
            if ch in vowels:
                v_count += 1
            else:
                c_count += 1
    return v_count, c_count

# Example run
print("Counts in 'hello world':", count_vowels_consonants("hello world"))
