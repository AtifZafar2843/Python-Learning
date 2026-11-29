# 09. Lists & Tuples

This folder covers ordered collections in Python: manipulating lists with CRUD operations, sorting behaviors, multidimensional nested lists, tuple immutability, sequence unpacking, avoiding the aliasing trap, and modeling foundational data structures like Stacks and Queues.

---

## 📌 Topics Overview

### 1. List CRUD Operations
Lists are ordered, mutable sequences that support full CRUD (Create, Read, Update, Delete) workflows:
- **Create:** `items = [10, 20, 30]` or `items = []`
- **Read:** Indexing `items[0]` or slicing `items[1:3]`
- **Update:** Direct item reassignment `items[1] = 99`
- **Add / Insert:**
  - `items.append(40)` (adds to the end)
  - `items.insert(0, 5)` (inserts at specific index)
- **Delete / Remove:**
  - `items.pop()` (removes and returns the last item)
  - `items.pop(0)` (removes and returns item at index 0)
  - `items.remove(value)` (removes first occurrence of a value)
  - `del items[index]` (deletes item by index)

### 2. Indexing & Slicing
- Support positive (left-to-right) and negative (right-to-left) indexing.
- Slicing syntax `list[start:stop:step]` extracts sublists:
  ```python
  nums = [10, 20, 30, 40, 50]
  nums[:3]   # [10, 20, 30] (First 3 elements)
  nums[-3:]  # [30, 40, 50] (Last 3 elements)
  nums[::-1] # [50, 40, 30, 20, 10] (Reversed copy)
  ```

### 3. Sorting: `.sort()` vs. `sorted()`
- **`.sort()` (In-place):** Modifies the existing list directly and returns `None`. The original order is permanently changed:
  ```python
  nums.sort()  # Modifies nums directly
  ```
- **`sorted()` (Built-in Function):** Returns a brand new sorted list, leaving the original list untouched:
  ```python
  new_list = sorted(nums, reverse=True)  # nums remains unchanged
  ```
- **Custom Sort Keys:** Both support a `key` parameter (e.g., `key=lambda x: x[1]`) for custom sorting logic.

### 4. List of Lists (2D / Multidimensional Data)
- Lists can hold other lists to model tables, matrices, or records:
  ```python
  records = [["Atif", 95], ["Sara", 88]]
  records[0][0]  # 'Atif'
  records[0][1]  # 95
  ```

### 5. Tuples & Immutability
- Tuples are defined with parentheses `(1, 2, 3)` or comma-separated values.
- **Immutable:** Once created, items cannot be added, removed, or modified.
- Ideal for fixed records, coordinates, and dictionary keys because of safety and performance.

### 6. Sequence Unpacking
- Assigning collection elements directly into distinct variables in a single line:
  ```python
  student = ["Priya", 92]
  name, marks = student  # name = "Priya", marks = 92
  ```

### 7. The Aliasing Trap (Reference vs. Copy)
- In Python, writing `b = a` does **not** create a new list; it creates a new reference (alias) pointing to the same object in memory!
  ```python
  a = [1, 2, 3]
  b = a
  b.append(4)
  print(a)  # [1, 2, 3, 4] -> 'a' was modified unintentionally!
  ```
- **Fix:** Always create an independent copy using `.copy()` or list slicing `a[:]`:
  ```python
  b = a.copy()
  ```

---

## 🎯 Challenges & Solutions

### 🔹 Challenge 1: Custom Statistical Analyzer (`challenge1.py`)
- **Objective:** Read 5 numbers into a list. Without using Python's built-in `sum()`, `min()`, or `max()`, calculate:
  1. Sorted list (ascending).
  2. Reversed list.
  3. Sum and average.
  4. Maximum and minimum values using custom iterative loops.
- **My Solution:**
  ```python
  numbers = []
  for i in range(1, 6):
      num = int(input(f"Enter number {i}:"))
      numbers.append(num)

  sorted_numbers = sorted(numbers)
  copied_numbers = numbers.copy()  # Avoid aliasing trap!
  copied_numbers.reverse()

  sum = 0
  minimum_number = numbers[0]
  maximum_number = numbers[0]

  for num in numbers:
      sum += num

  for num in numbers:
      if num > maximum_number:
          maximum_number = num

  for num in numbers:
      if num < minimum_number:
          minimum_number = num

  print(f"Numbers: {numbers}")
  print(f"Sorted: {sorted_numbers}")
  print(f"Reversed: {copied_numbers}")
  print(f"Sum: {sum}")
  print(f"Average: {sum / len(numbers)}")
  print(f"Max: {maximum_number}, Min: {minimum_number}")
  ```
- **What I Learned & How I Solved It:**
  - Safely used `numbers.copy()` before applying `.reverse()` to avoid unintentionally reversing the original source list.
  - Implemented core algorithmic accumulation and comparison loops to compute total sum, max, and min from scratch.

---

### 🔹 Challenge 2: Student Leaderboard & Class Analytics (`challenge2.py`)
- **Objective:** Manage a dynamic List of Lists `[[name, marks], ...]` representing $n$ students:
  1. Rank and sort students from highest to lowest marks using a custom lambda key.
  2. Display a ranked leaderboard with aligned columns.
  3. Extract Top 3 and Bottom 3 students using list slicing.
  4. Compute class average and group students into Above Average and Below Average categories.
- **My Solution:**
  ```python
  def generate_leaderboard(students: list[list]):
      if not students:
          print("No student data available.")
          return

      # Sort list of lists by marks (index 1) descending
      leaderboard = sorted(students, key=lambda s: s[1], reverse=True)

      print("\nLeaderBoard:")
      for rank, student in enumerate(leaderboard, start=1):
          name, marks = student
          print(f"{rank}. {name:<8} - {marks}")

      top_3 = [student[0] for student in leaderboard[:3]]
      bottom_3 = [student[0] for student in leaderboard[-3:]]

      print(f"\nTop 3: {', '.join(top_3)}")
      print(f"Bottom 3: {', '.join(bottom_3)}")

      total_marks = sum(student[1] for student in students)
      class_avg = total_marks / len(students)
      print(f"\nClass average: {class_avg:.1f}")

      above_avg = [s[0] for s in leaderboard if s[1] > class_avg]
      below_avg = [s[0] for s in leaderboard if s[1] < class_avg]

      print(f"Above average: {', '.join(above_avg) if above_avg else 'None'}")
      print(f"Below average: {', '.join(below_avg) if below_avg else 'None'}")
  ```
- **What I Learned & How I Solved It:**
  - Used `sorted(..., key=lambda s: s[1], reverse=True)` to sort complex nested structures without mutating raw input data.
  - Used `enumerate(..., start=1)` for 1-based ranks and formatted padding (`{name:<8}`) for uniform columns.
  - Extracted sub-cohorts cleanly using slicing (`[:3]` and `[-3:]`) and string joining (`', '.join()`).

---

### 🔹 Challenge 3: Interactive Stack & Queue Simulator (`challenge3.py`)
- **Objective:** Implement an interactive CLI application modeling two fundamental data structures using Python lists:
  - **Stack (LIFO - Last In, First Out):** Push (`append`), Pop (`pop`), Peek (`[-1]`).
  - **Queue (FIFO - First In, First Out):** Enqueue (`append`), Dequeue (`pop(0)`), Peek (`[0]`).
  - Support switching between data structures and safe exiting with empty collection validation.
- **My Solution:**
  ```python
  stack = [10, 20, 30]
  queue = [30, 20, 10]
  running = True

  while running:
      user_opt = int(input("\nChoose Data Structure:\n1) STACK  2) QUEUE  3) EXIT\n"))

      if user_opt == 1:
          while True:
              print(f"\nCurrent Stack: {stack}")
              opr = int(input("1) Push  2) Pop  3) Peek  4) Switch  5) Exit\n"))
              if opr == 1:
                  val = int(input("Enter value: "))
                  stack.append(val)
              elif opr == 2:
                  print("Stack is empty." if not stack else f"Removed: {stack.pop()}")
              elif opr == 3:
                  print("Stack is empty." if not stack else f"Top: {stack[-1]}")
              elif opr == 4:
                  break
              elif opr == 5:
                  running = False
                  break

      elif user_opt == 2:
          while True:
              print(f"\nCurrent Queue: {queue}")
              opr = int(input("1) Enqueue  2) Dequeue  3) Peek  4) Switch  5) Exit\n"))
              if opr == 1:
                  val = int(input("Enter value: "))
                  queue.append(val)
              elif opr == 2:
                  print("Queue is empty." if not queue else f"Removed: {queue.pop(0)}")
              elif opr == 3:
                  print("Queue is empty." if not queue else f"Front: {queue[0]}")
              elif opr == 4:
                  break
              elif opr == 5:
                  running = False
                  break
  ```
- **What I Learned & How I Solved It:**
  - Mapped real computer science data structure mechanics directly to Python list operations:
    - **LIFO Stack:** Insertion and deletion happen at the same end (`.append()` and `.pop()`).
    - **FIFO Queue:** Insertion happens at the tail (`.append()`) while extraction happens at the head (`.pop(0)`).
  - Implemented boundary checks (`len() == 0`) to prevent runtime `IndexError` when popping or peeking empty structures.
