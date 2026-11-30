# Challenge:
# Implement two classic data structures using Python lists, exposed through a menu:
# • Stack (Last-In-First-Out): push, pop, peek
# • Queue (First-In-First-Out): enqueue, dequeue, peek

# The program should keep running and maintain its state until the user chooses to exit. Handle empty-structure cases gracefully (e.g. popping from an empty stack).

# Example:
# 1) Push  2) Pop  3) Peek  4) Switch  5) Exit
# > push 10
# > push 20
# > peek    -> Top: 20
# > pop     -> Removed: 20
# > pop     -> Removed: 10
# > pop     -> Stack is empty!

# Solution:
stack = [10, 20, 30]
queue = [30, 20, 10]

running = True

while running:
  print(f"\nChoose your Data Structure:")
  user_opt = int(input("1) STACK  2) QUEUE\n"))

  if user_opt == 1:

    while True:
      print(f"\nCurrent Stack: {stack}")
      print(f"\nChoose your operation:")
      stack_opr = int(input(f"1) Push  2) Pop  3) Peek  4) Switch  5) Exit\n"))

      if stack_opr == 1:
        value = int(input(f"Enter your value:"))
        stack.append(value)
        print(f"Value added: {value}")
        print(f"Updated Stack: {stack}")
      elif stack_opr == 2:
        if len(stack) == 0:
          print("Stack is empty.")
        else:
          removed = stack.pop()
          print("Removed:", removed)
          print("Updated Stack:", stack)
      elif stack_opr == 3:
        if len(stack) == 0:
          print("Stack is empty.")
        else:
          print(f"Top: {stack[-1]}")
      elif stack_opr == 4:
        print(f"Switching Data Structure...")
        break
      elif stack_opr == 5:
        print(f"Exiting Program...")
        running = False
        break
      else:
        print(f"Enter a valid Data Structure!")

  elif user_opt == 2:

    while True:
      print(f"\nCurrent Queue: {queue}")
      print(f"\nChoose your operation:")
      queue_opr = int(input(f"1) Enqueue  2) Dequeue  3) Peek  4) Switch  5) Exit\n"))

      if queue_opr == 1:
        value = int(input(f"Enter your value:"))
        queue.append(value)
        print(f"Value added: {value}")
        print(f"Updated Queue: {queue}")
      elif queue_opr == 2:
        if len(queue) == 0:
          print("Queue is empty.")
        else:
          removed = queue.pop(0)
          print("Removed:", removed)
          print("Updated Queue:", queue)
      elif queue_opr == 3:
        if len(queue) == 0:
          print("Queue is empty.")
        else:
          print(f"Top: {queue[0]}")
      elif queue_opr == 4:
        print(f"Switching Data Structure...")
        break
      elif queue_opr == 5:
        print(f"Exiting Program...")
        running = False
        break
      else:
        print(f"Enter a valid Data Structure!")
