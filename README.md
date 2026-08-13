# Day-86-Count-Vowels-Using-Sets

Day 86/100 - Python Program to Count Number of Vowels in a String using Sets

# Count the Number of Vowels using Sets

A program to dynamically calculate the total number of vowel characters within a user-provided string, utilizing Python sets for highly efficient membership testing and a generator expression for concise counting.

## 📝 Description

This program analyzes a string of text inputted by the user and extracts the total number of vowels it contains.

The core logic is housed within the `count_vowels(input_string)` function. To maximize efficiency and keep the code clean, it begins by defining a set containing all lowercase vowels: `vowels = {'a', 'e', 'i', 'o', 'u'}`. By using a mathematical set rather than a standard list or string, Python can perform $O(1)$ constant-time lookups to instantly check if a character is a vowel.

To ensure the counting is completely case-insensitive, the script forcefully converts the entire inputted string into lowercase letters using `input_string.lower()` before executing the search. Finally, instead of using a traditional multi-line `for` loop with a counter variable, it utilizes a highly optimized generator expression inside Python's built-in `sum()` function: `sum(1 for char in input_string if char in vowels)`. This systematically evaluates every character, generating a `1` for each match, and adds them all together to return the final count.

---

## 🎯 Problem Statement

### Input:

* **Input 1:** A string of text provided by the user via the terminal prompt.



### Output:

* A formatted string stating: "Number of vowels: [vowel_count]".



### Rules:

1. The program must accept a string input from the user.


2. The core logic must be encapsulated in a function named `count_vowels(input_string)`.


3. The function must define a set of lowercase vowels to check against (`{'a', 'e', 'i', 'o', 'u'}`).


4. The function must use the `.lower()` method on the input string to ensure case insensitivity.


5. The function must calculate the final tally using the `sum()` function paired with a generator expression.


6. The driver code must print the final count to the console using an f-string.



---

## 💡 Examples

### Example 1 (Standard Sentence)

**Input:**

```text
Hello World

```

**Output:**

```text
Number of vowels: 3

```

**Explanation:** The `.lower()` method converts the string to "hello world". The generator expression sequentially checks every character against the `vowels` set. It successfully identifies 'e', 'o', and 'o' as members of the set, tallying exactly 3.

### Example 2 (Mixed Case Vowels)

**Input:**

```text
Apple Orange

```

**Output:**

```text
Number of vowels: 5

```

**Explanation:** Because the program first normalizes the text to "apple orange" using `.lower()`, the originally uppercase 'A' and 'O' are successfully recognized and counted alongside the lowercase 'e', 'a', and 'e'.

### Example 3 (No Vowels)

**Input:**

```text
Rhythm

```

**Output:**

```text
Number of vowels: 0

```

**Explanation:** There are no standard vowels in the word "rhythm". The condition `if char in vowels` evaluates to `False` for every character, meaning the generator yields nothing, and the `sum()` function calculates a total of 0.

---

## 🚀 How to Use

1. **Clone this repository** (or save the script as "Day 86.py").

```bash
git clone https://github.com/adiaryaz/Day-86-Count-Vowels-Using-Sets.git
cd count-vowels-using-sets

```

2. **Run the program**:

```bash
python "Day 86.py"

```

Enter any word, sentence, or random string of characters when prompted to instantly discover exactly how many vowels it contains using an optimized set lookup!
