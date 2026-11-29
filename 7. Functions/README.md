# 07. Functions

This folder explores modular programming in Python using functions: writing reusable blocks of logic, managing parameters and arguments, understanding local vs. global scope, and distinguishing between returning values versus printing them.

---

## 📌 Topics Overview

### 1. Defining Functions (`def`)
- Functions are defined using the `def` keyword followed by a descriptive name and parentheses `()`:
  ```python
  def greet(name):
      return f"Hello, {name}!"
  ```
- Promotes the **DRY** (Don't Repeat Yourself) principle by bundling reusable code into single callable units.

### 2. Parameters vs. Arguments
- **Parameters**: The variable names declared in the function definition (e.g., `radius` in `def circle_area(radius)`).
- **Arguments**: The actual data values passed into the function when it is called (e.g., `circle_area(5.0)`).
- Can be passed as **positional arguments** (order matters) or **keyword arguments** (e.g., `rect_area(width=10, length=20)`).

### 3. `return` vs. `print()`
- **`return`**: Hands back a computed result to the caller so it can be stored in a variable, passed to another function, or used in further calculations. A function exits immediately when `return` is executed.
- **`print()`**: Only displays text to the console screen for the human user. It returns `None` and cannot be used in downstream calculations.

### 4. Default Parameters
- Assign fallback values to parameters in the definition:
  ```python
  def power(base, exponent=2):
      return base ** exponent

  power(5)     # Returns 25 (uses default exponent=2)
  power(5, 3)  # Returns 125
  ```
- *Rule:* Default parameters must always follow non-default parameters.

### 5. Variable Scope (Local vs. Global)
- **Local Scope**: Variables created inside a function exist only while that function is executing. They cannot be accessed from outside.
- **Global Scope**: Variables defined outside functions are accessible everywhere for reading.
- To modify a global variable inside a function, the `global` keyword is needed (though returning values is generally preferred over modifying globals).

### 6. Dynamic Arguments (`*args` and `**kwargs`)
- **`*args`**: Accepts an arbitrary number of positional arguments as a `tuple`.
- **`**kwargs`**: Accepts an arbitrary number of keyword arguments as a `dict`.
  ```python
  def summarize(*args, **kwargs):
      print(args)    # Tuple of positional values
      print(kwargs)  # Dict of key-value pairs
  ```

---

## 🎯 Challenges & Solutions

### 🔹 Challenge 1: Geometric Shape Area Calculator (`challenge1.py`)
- **Objective:** Create three specialized functions that each **return** an area (without printing inside):
  - `circle_area(radius)` $\rightarrow \pi \times r^2$
  - `rectangle_area(length, width)` $\rightarrow l \times w$
  - `triangle_area(base, height)` $\rightarrow 0.5 \times b \times h$
  - Prompt user for shape choice and dimensions, invoke the appropriate function, and display the result.
- **My Solution:**
  ```python
  def circle_area(radius: float) -> float:
      PI = 3.14159
      return PI * radius * radius

  def rectangle_area(length: float, width: float) -> float:
      return length * width

  def triangle_area(base: float, height: float) -> float:
      return 0.5 * base * height

  shape = input("Shape (circle/rectangle/triangle): ").strip().lower()

  if shape == "circle":
      radius = float(input("Radius: "))
      print(f"Area: {circle_area(radius)}")
  elif shape == "rectangle":
      length = float(input("Length: "))
      width = float(input("Width: "))
      print(f"Area: {rectangle_area(length, width)}")
  elif shape == "triangle":
      base = float(input("Base: "))
      height = float(input("Height: "))
      print(f"Area: {triangle_area(base, height)}")
  else:
      print("Invalid shape selected.")
  ```
- **What I Learned & How I Solved It:**
  - Solidified the fundamental distinction between `return` and `print`: functions should perform calculations and return pure data; user interface display logic belongs in the main caller.
  - Used Python type annotations (`radius: float -> float`) for cleaner, self-documenting code.

---

### 🔹 Challenge 2: Student Report Card Generator (`challenge2.py`)
- **Objective:** Build a modular reporting pipeline with functions that pass values to each other:
  - `calculate_percentage(marks_list)` $\rightarrow$ Computes rounded percentage.
  - `get_grade(percentage)` $\rightarrow$ Returns letter grade (A/B/C/D/F).
  - `get_gpa(percentage)` $\rightarrow$ Converts percentage to a 10-point GPA scale.
  - `generate_report(name, marks_list)` $\rightarrow$ Orchestrates the pipeline and prints a clean report.
- **My Solution:**
  ```python
  def calculate_percentage(marks_list: list[float]) -> float:
      total_subject = len(marks_list)
      percentage = (sum(marks_list) / (total_subject * 100)) * 100
      return round(percentage, 2)

  def get_grade(percentage: float) -> str:
      if percentage >= 90:
          return "A"
      elif percentage >= 80:
          return "B"
      elif percentage >= 70:
          return "C"
      elif percentage >= 60:
          return "D"
      else:
          return "F"

  def get_gpa(percentage: float) -> float:
      return round(percentage / 10, 1)

  def generate_report(name: str, marks_list: list[float]) -> None:
      pct = calculate_percentage(marks_list)
      grade = get_grade(pct)
      gpa = get_gpa(pct)

      print("===== REPORT CARD =====")
      print(f"Name: {name}")
      print(f"Subjects: {len(marks_list)}")
      print(f"Percentage: {pct}%")
      print(f"Grade: {grade}")
      print(f"GPA: {gpa}")

  student_marks = [99, 96, 44, 88, 43]
  generate_report("Priya", student_marks)
  ```
- **What I Learned & How I Solved It:**
  - Implemented function composition: small, single-responsibility functions are easier to test, debug, and reuse.
  - Main reporting function acts as a coordinator, delegating specific calculations to sub-functions.

---

### 🔹 Challenge 3: Modular Text Analyzer (`challenge3.py`)
- **Objective:** Create a full text statistics suite where each analytical metric is computed by its own focused helper function:
  - Word count, character count (excluding spaces), sentence count, average word length, most common word, and longest word.
- **My Solution:**
  ```python
  import re
  from collections import Counter

  def word_count(text):
      return len(text.split())

  def char_count(text):
      return len(text.replace(" ", ""))

  def sentence_count(text):
      return len(re.findall(r'[.?!]+', text))

  def avg_word_length(text):
      words = text.split()
      total_letters = sum(len(word) for word in words)
      return round(total_letters / len(words), 1)

  def common_word_find(text):
      words = text.lower().split()
      counts = Counter(words)
      return counts.most_common(1)[0][0]

  def longest_word_find(text):
      words = text.split()
      longest_word = ""
      for word in words:
          if len(word) > len(longest_word):
              longest_word = word
      return longest_word

  def text_analyzer(text):
      print(f"Words Count: {word_count(text)}")
      print(f"Characters count: {char_count(text)}")
      print(f"Sentences Count: {sentence_count(text)}")
      print(f"Average word length: {avg_word_length(text)}")
      print(f"Most common word: {common_word_find(text)}")
      print(f"Longest word: {longest_word_find(text)}")
  ```
- **What I Learned & How I Solved It:**
  - Built an end-to-end analytical utility by combining string processing methods with standard library utilities (`re`, `collections.Counter`).
  - Learned how breaking down a large task into 6 modular functions makes complex string parsing clean and readable.
