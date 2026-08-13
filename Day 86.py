def count_vowels(input_string):
    vowels = {'a', 'e', 'i', 'o', 'u'}

    input_string = input_string.lower()

    vowel_count = sum(1 for char in input_string if char in vowels)

    return vowel_count


input_string = input("Enter a string: ")
print(f"Number of vowels: {count_vowels(input_string)}")