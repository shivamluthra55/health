# #1. Define Variables and Check Types
# data_types = {
#     "Integer": 42,
#     "Float": 9.81,
#     "Complex": 1 + 2j,
#     "String": "Python is powerful!",
#     "Boolean": False,
#     "List": ["apple", "banana", "cherry"],
#     "Tuple": ("red", "green", "blue"),
#     "Set": {"sun", "moon", "stars"},
#     "Dictionary": {"language": "Python", "version": 3.11},
#     "NoneType": None
# }

# # Print types
# for name, value in data_types.items():
#     print(f"{name} → Value: {value}, Type: {type(value)}")
# print()



# #2. Type Conversions
# converted = {
#     "int to float": float(7),
#     "float to int": int(5.99),
#     "str to int": int("456"),
#     "int to str": str(123),
#     "list to tuple": tuple([10, 20, 30]),
#     "set to list": list({"x", "y", "z"})
# }

# # Display conversions
# for desc, val in converted.items():
#     print(f"{desc}: {val} (Type: {type(val)})")
# print()



# #3. Arithmetic Operations
# x, y = 12, 5
# print(f"{x} + {y} = {x + y}")
# print(f"{x} - {y} = {x - y}")
# print(f"{x} * {y} = {x * y}")
# print(f"{x} / {y} = {x / y}")
# print(f"{x} // {y} = {x // y}")
# print(f"{x} % {y} = {x % y}")
# print(f"{x} ** {y} = {x ** y}\n")



# #4. Comparison Operators
# a, b = 100, 50
# print(f"{a} == {b}: {a == b}")
# print(f"{a} != {b}: {a != b}")
# print(f"{a} > {b}: {a > b}")
# print(f"{a} < {b}: {a < b}")
# print(f"{a} >= {b}: {a >= b}")
# print(f"{a} <= {b}: {a <= b}\n")



# #5. Logical Operators
# truth, lie = True, False
# print(f"truth and lie: {truth and lie}")
# print(f"truth or lie: {truth or lie}")
# print(f"not truth: {not truth}\n")



# #6. Assignment Operators
# num = 10
# print(f"Initial value: {num}")
# num += 3
# print(f"After += 3: {num}")
# num -= 2
# print(f"After -= 2: {num}")
# num *= 4
# print(f"After *= 4: {num}")
# num /= 5
# print(f"After /= 5: {num}")
# num %= 3
# print(f"After %= 3: {num}")
# num **= 2
# print(f"After **= 2: {num}")



# def compute_fare(base_fare, passenger_age, weekend_flag):
#     # Initialize fare and discount
#     fare = base_fare
#     discount = 0

#     # Age-based discount
#     if passenger_age < 5:
#         discount += 100
#     elif 5 <= passenger_age <= 12:
#         discount += 50
#     elif passenger_age >= 65:
#         discount += 30
#     else:
#         discount += 0

#     # Weekend discount using match-case
#     match weekend_flag:
#         case True:
#             discount += 10  # Extra weekend discount
#         case False:
#             pass

#     # Final fare calculation
#     final_fare = fare * (1 - discount / 100)
#     final_fare = max(final_fare, 0)  # Ensure fare isn't negative

#     return final_fare

# # Base fare
# standard_fare = 100.0

# # Test Case 1
# age_a = 8
# weekend_a = False
# fare_a = compute_fare(standard_fare, age_a, weekend_a)
# print(f"Fare for age {age_a} on weekday: ${fare_a:.2f}")

# # Test Case 2
# age_b = 30
# weekend_b = True
# fare_b = compute_fare(standard_fare, age_b, weekend_b)
# print(f"Fare for age {age_b} on weekend: ${fare_b:.2f}")

# # Test Case 3
# age_c = 70
# weekend_c = False
# fare_c = compute_fare(standard_fare, age_c, weekend_c)
# print(f"Fare for age {age_c} on weekday: ${fare_c:.2f}")

# # Test Case 4
# age_d = 3
# weekend_d = True
# fare_d = compute_fare(standard_fare, age_d, weekend_d)
# print(f"Fare for age {age_d} on weekend: ${fare_d:.2f}")


# def calculate_travel_fare(base_fare, age, is_weekend):
#     fare = base_fare
#     discount_percentage = 0

#     # Age-based discount
#     if age < 5:
#         discount_percentage += 100  
#     elif 5 <= age <= 12:
#         discount_percentage += 50  
#     elif age >= 65:
#         discount_percentage += 30  
#     else:
#         discount_percentage += 0  

#     # Weekend discount using match-case
#     match is_weekend:
#         case True:
#             discount_percentage += 10
#         case False:
#             pass  

#     final_fare = fare * (1 - (discount_percentage / 100))
#     final_fare = max(final_fare, 0)

#     return final_fare

# base_fare = 120.0  # Changed base fare

# # Scenario 1
# age1 = 10
# is_weekend1 = True
# fare1 = calculate_travel_fare(base_fare, age1, is_weekend1)
# print(f"Fare for a {age1}-year-old on a weekend: ${fare1:.2f}")

# # Scenario 2
# age2 = 45
# is_weekend2 = False
# fare2 = calculate_travel_fare(base_fare, age2, is_weekend2)
# print(f"Fare for a {age2}-year-old on a weekday: ${fare2:.2f}")

# # Scenario 3
# age3 = 67
# is_weekend3 = True
# fare3 = calculate_travel_fare(base_fare, age3, is_weekend3)
# print(f"Fare for a {age3}-year-old on a weekend: ${fare3:.2f}")

# # Scenario 4
# age4 = 4
# is_weekend4 = False
# fare4 = calculate_travel_fare(base_fare, age4, is_weekend4)
# print(f"Fare for a {age4}-year-old on a weekday: ${fare4:.2f}")

# # Using a for loop
# num = 9
# print(f"Multiplication table for {num} (for loop):")
# for i in range(1, 11):
#     print(f"{num} * {i} = {num * i}")

# # Using a while loop
# num = 6
# i = 1
# print(f"\nMultiplication table for {num} (while loop):")
# while i <= 10:
#     print(f"{num} * {i} = {num * i}")
#     i += 1

# # Summing even numbers up to a limit, stopping early with break
# limit = 25
# current_sum = 0
# print(f"\nSumming even numbers up to {limit} (with break):")
# for i in range(1, limit + 1):
#     if i % 2 != 0:
#         continue
#     if current_sum + i > 40:
#         print("Sum exceeded 40. Breaking loop.")
#         break
#     current_sum += i
#     print(f"Adding {i}, current sum: {current_sum}")
# print(f"Final sum: {current_sum}")

# # Summing even numbers, skipping a specific number with continue
# current_sum = 0
# skip_value = 14
# print(f"\nSumming even numbers up to {limit} (skipping {skip_value}):")
# for i in range(1, limit + 1):
#     if i == skip_value:
#         print(f"Skipping {skip_value}.")
#         continue
#     if i % 2 == 0:
#         current_sum += i
# print(f"Final sum (excluding {skip_value}): {current_sum}")

# # Printing a right-angled triangle pattern
# rows = 6
# print("\nRight-angled triangle pattern:")
# for i in range(1, rows + 1):
#     for j in range(i):
#         print("* ", end="")
#     print()

# # Printing an inverted right-angled triangle pattern
# rows = 6
# print("Inverted right-angled triangle pattern:")
# for i in range(rows, 0, -1):
#     for j in range(i):
#         print("* ", end="")
#     print()

# Program 5:
# Objective of program: Create functions using math and random modules, implement recursion, and demonstrate lambda with map and filter.
# Solution:

# import math
# import random

# # Functions using math and random modules
# def calculate_hypotenuse(a, b):
#     """Calculates the hypotenuse of a right-angled triangle."""
#     return math.sqrt(a**2 + b**2)

# def generate_random_number(start, end):
#     """Generates a random integer within a specified range."""
#     return random.randint(start, end)

# # Recursion
# def factorial(n):
#     """Calculates the factorial of a non-negative integer using recursion."""
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n - 1)

# # Lambda with map and filter
# def demonstrate_lambda_map_filter():
#     numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#     # Using lambda with map to square each number
#     squared_numbers = list(map(lambda x: x * x, numbers))
#     print(f"Original numbers: {numbers}")
#     print(f"Squared numbers : {squared_numbers}")

#     # Using lambda with filter to get even numbers
#     even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
#     print(f"Even numbers : {even_numbers}")

# # Demonstrating the functions
# print(f"Hypotenuse of a triangle with sides 3 and 4: {calculate_hypotenuse(3, 4)}")
# print(f"Random number between 1 and 10: {generate_random_number(1, 10)}")
# print(f"Factorial of 5: {factorial(5)}")
# demonstrate_lambda_map_filter()

# # 1. List Creation
# grocery_list = ["rice", "butter", "jam", "grapes"]
# print(f"Initial grocery list: {grocery_list}")

# # 2. Indexing
# print(f"First item: {grocery_list[0]}")
# print(f"Last item: {grocery_list[-1]}")

# # 3. Slicing
# print(f"Items from index 1 to 3 (exclusive): {grocery_list[1:3]}")
# print(f"All items except the first: {grocery_list[1:]}")

# # 4. Append
# grocery_list.append("paneer")
# print(f"After appending 'paneer': {grocery_list}")

# # 5. Extend
# extra_items = ["tomatoes", "spinach"]
# grocery_list.extend(extra_items)
# print(f"After extending with extra items: {grocery_list}")

# # 6. Insert
# grocery_list.insert(2, "curd")
# print(f"After inserting 'curd' at index 2: {grocery_list}")

# # 7. Index
# try:
#     index_of_jam = grocery_list.index("jam")
#     print(f"Index of 'jam': {index_of_jam}")
# except ValueError:
#     print("'jam' not found in the list.")

# # 8. Count
# grocery_list.append("rice")
# count_of_rice = grocery_list.count("rice")
# print(f"Count of 'rice': {count_of_rice}")

# # 9. Sort
# grocery_list.sort()
# print(f"Sorted grocery list: {grocery_list}")

# # 10. Reverse
# grocery_list.reverse()
# print(f"Reversed grocery list: {grocery_list}")

# # 11. Pop
# removed_item = grocery_list.pop()
# print(f"Removed item using pop(): {removed_item}")
# print(f"Grocery list after pop(): {grocery_list}")

# removed_specific_item = grocery_list.pop(2)
# print(f"Removed item at index 2 using pop(): {removed_specific_item}")
# print(f"Grocery list after popping at index 2: {grocery_list}")

# # 12. Nested Lists
# shopping_cart = [
#     ["dairy", ["butter", "curd", "paneer"]],
#     ["vegetables", ["grapes", "tomatoes", "spinach"]],
#     ["grains", ["rice"]]
# ]
# print(f"Nested shopping cart: {shopping_cart}")
# print(f"Dairy items in nested list: {shopping_cart[0][1]}")\

# 1. Updated 2D list of student marks
# student_marks = [
#     [75, 88, 92, 85],
#     [80, 79, 84, 90],
#     [68, 74, 70, 72],
#     [95, 89, 93, 96]
# ]
# print(f"Original 2D list: {student_marks}")

# # 2. Compute totals and averages for each student (row-wise)
# student_totals = []
# student_averages = []

# for marks_list in student_marks:
#     total = sum(marks_list)
#     average = total / len(marks_list)
#     student_totals.append(total)
#     student_averages.append(round(average, 2))

# print(f"Student Totals: {student_totals}")
# print(f"Student Averages: {student_averages}")

# # 3. Transpose the list
# transposed_marks = list(map(list, zip(*student_marks)))
# print(f"Transposed 2D list: {transposed_marks}")

# # 4. Compute totals and averages for each subject (column-wise)
# subject_averages = []

# for subject_marks in transposed_marks:
#     total = sum(subject_marks)
#     average = total / len(subject_marks)
#     subject_averages.append(round(average, 2))

# print(f"Subject Averages: {subject_averages}")

# def text_analyzer(text):
#     analysis_results = {}

#     # Case conversion
#     analysis_results['capitalized_text'] = text.strip().capitalize()
#     analysis_results['lowercase_text'] = text.lower()
#     analysis_results['uppercase_text'] = text.upper()

#     # Stripping whitespace
#     analysis_results['stripped_text'] = text.strip()

#     # Replacing substrings
#     analysis_results['replaced_text'] = text.replace("JavaScript", "Python")

#     # Finding and indexing substrings
#     analysis_results['find_demo_index'] = text.find("demo")
#     try:
#         analysis_results['index_tool_index'] = text.index("tool")
#     except ValueError:
#         analysis_results['index_tool_index'] = "Not found (ValueError)"

#     # Counting occurrences
#     analysis_results['count_the_word'] = text.lower().count("the")
#     analysis_results['count_e_char'] = text.count("e")

#     # Checking prefixes and suffixes
#     analysis_results['starts_with_welcome'] = text.startswith("Welcome")
#     analysis_results['ends_with_exclamation'] = text.endswith("!")

#     # Splitting the text
#     analysis_results['split_by_space'] = text.split(" ")
#     analysis_results['split_by_comma'] = text.split(",")

#     return analysis_results

# # Example usage:
# sample_text = "   Welcome, this is a demo text for a JavaScript-based text tool created by Shivam!   "
# results = text_analyzer(sample_text)

# for key, value in results.items():
#     print(f"{key}: {value}")

# from datetime import date

# class AttendanceTracker:
#     def __init__(self, registered_students):
#         """
#         Initializes the attendance tracker.
#         :param registered_students: A list of names of all registered students.
#         """
#         self.registered_students = set(registered_students)
#         self.attendance_records = {}  # Key: date (tuple), Value: set of present students

#     def mark_attendance(self, attendance_date, present_students):
#         date_tuple = (attendance_date.year, attendance_date.month, attendance_date.day)
#         present_set = set(present_students)

#         valid_present_students = present_set.intersection(self.registered_students)
#         self.attendance_records[date_tuple] = valid_present_students
#         print(f"Attendance marked for {attendance_date}: {valid_present_students}")

#     def get_absent_students(self, attendance_date):
#         date_tuple = (attendance_date.year, attendance_date.month, attendance_date.day)
#         if date_tuple in self.attendance_records:
#             present_on_date = self.attendance_records[date_tuple]
#             absent_students = self.registered_students.difference(present_on_date)
#             return absent_students
#         else:
#             return self.registered_students

#     def get_perfect_attendance(self):
#         if not self.attendance_records:
#             return set()

#         perfect_attendees = self.registered_students.copy()
#         for date_tuple, present_students in self.attendance_records.items():
#             perfect_attendees.intersection_update(present_students)
#         return perfect_attendees

#     def get_attendance_summary(self):
#         student_attendance_count = {student: 0 for student in self.registered_students}

#         for date_tuple, present_students in self.attendance_records.items():
#             for student in present_students:
#                 student_attendance_count[student] += 1

#         print("\nAttendance Summary:")
#         for student, count in student_attendance_count.items():
#             print(f"{student}: Attended {count} time(s)")

# # Example Usage
# if __name__ == "__main__":
#     registered = ["Shivam", "me", "Singh", "Ravi"]
#     tracker = AttendanceTracker(registered)

#     # Mark attendance for different dates
#     tracker.mark_attendance(date(2025, 11, 15), ["Shivam", "Ravi", "guest"])
#     tracker.mark_attendance(date(2025, 11, 16), ["me", "Singh", "Shivam"])
#     tracker.mark_attendance(date(2025, 11, 17), ["Shivam", "me", "Singh", "Ravi"])

#     # Get absent students on a specific date
#     absent_today = tracker.get_absent_students(date(2025, 11, 16))
#     print(f"\nAbsent on 2025-11-16: {absent_today}")

#     # Get perfect attendance
#     perfect_attendees = tracker.get_perfect_attendance()
#     print(f"Students with perfect attendance: {perfect_attendees}")

#     # Get attendance summary
#     tracker.get_attendance_summary()

# import random

# # Step 1: Create a file with questions and answers
# with open("quiz_bank.txt", "w") as f:
#     f.write("What is the capital of France?|Paris\n")
#     f.write("What is 5 + 7?|12\n")
#     f.write("Who wrote Hamlet?|Shakespeare\n")
#     f.write("What is the boiling point of water in Celsius?|100\n")
#     f.write("Which planet is known as the Red Planet?|Mars\n")

# # Step 2: Read questions into memory
# with open("quiz_bank.txt", "r") as f:
#     questions = f.readlines()

# # Step 3: Shuffle questions
# random.shuffle(questions)

# # Step 4: Play the quiz and log results
# score = 0
# attempts = 0

# with open("quiz_log.txt", "w") as log:
#     for q in questions:
#         parts = q.strip().split("|")
#         question, answer = parts[0], parts[1]
#         user_input = input(f"{question} ")

#         attempts += 1
#         if user_input.strip().lower() == answer.lower():
#             score += 1
#             log.write(f"Q: {question} | Your Answer: {user_input} ✅\n")
#         else:
#             log.write(f"Q: {question} | Your Answer: {user_input} ❌ (Correct: {answer})\n")

#     log.write(f"\nTotal Score: {score}/{attempts}\n")

# # Step 5: Use seek to revisit the log
# print("\nReviewing your quiz log:")
# with open("quiz_log.txt", "r") as log:
#     log.seek(0)  # Move cursor to beginning
#     print(log.read())


# import random

# # Step 1: Write some questions to a file
# with open("easy_quiz.txt", "w") as f:
#     f.write("What color is the sky?|blue\n")
#     f.write("How many legs does a spider have?|8\n")
#     f.write("What is 2 + 2?|4\n")

# # Step 2: Read questions
# with open("easy_quiz.txt", "r") as f:
#     questions = f.readlines()

# # Step 3: Shuffle and play
# random.shuffle(questions)
# score = 0

# for q in questions:
#     question, answer = q.strip().split("|")
#     user_answer = input(f"{question} ")
#     if user_answer.lower() == answer.lower():
#         print("Correct!\n")
#         score += 1
#     else:
#         print(f"Wrong! The correct answer is {answer}\n")

# # Step 4: Save score to file
# with open("score.txt", "w") as f:
#     f.write(f"Your score: {score}/{len(questions)}")

# # Step 5: Use seek to read score again
# with open("score.txt", "r") as f:
#     f.seek(0)
#     print("📊 Final Result:")
#     print(f.read())


# # Base class: Product
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def __str__(self):
#         return f"{self.name} - ₹{self.price}"

#     def __eq__(self, other):
#         return self.name == other.name and self.price == other.price

# # Derived class: DiscountedProduct (method overriding)
# class DiscountedProduct(Product):
#     def __init__(self, name, price, discount_percent):
#         super().__init__(name, price)
#         self.discount_percent = discount_percent

#     def __str__(self):
#         discounted_price = self.price * (1 - self.discount_percent / 100)
#         return f"{self.name} (Discounted) - ₹{discounted_price:.2f}"

# # Basket class: Iterable and supports + operator
# class Basket:
#     def __init__(self):
#         self.items = []

#     def add(self, product):
#         self.items.append(product)

#     def __iter__(self):
#         return iter(self.items)

#     def __add__(self, other):
#         combined = Basket()
#         combined.items = self.items + other.items
#         return combined

#     def total_price(self):
#         return sum(p.price for p in self.items)

# # Example usage
# if __name__ == "__main__":
#     p1 = Product("Milk", 50)
#     p2 = DiscountedProduct("Bread", 40, 10)
#     p3 = Product("Eggs", 60)

#     basket1 = Basket()
#     basket1.add(p1)
#     basket1.add(p2)

#     basket2 = Basket()
#     basket2.add(p3)

#     combined_basket = basket1 + basket2

#     print("🛒 Combined Basket Items:")
#     for item in combined_basket:
#         print(item)

#     print(f"\nTotal Price (before discounts): ₹{combined_basket.total_price()}")

# # import tkinter as tk

# # def log_mood():
# #     name = name_entry.get()
# #     mood = mood_entry.get()
# #     if name and mood:
# #         message = f"Hey {name}, glad you're feeling {mood.lower()} today!"
# #     else:
# #         message = "Please enter both name and mood."
# #     result_label.config(text=message)

# # # Create main window
# # root = tk.Tk()
# # root.title("Daily Mood Logger")
# # root.geometry("350x200")

# # # Labels
# # tk.Label(root, text="Enter your name:").pack(pady=5)
# # name_entry = tk.Entry(root)
# # name_entry.pack()

# # tk.Label(root, text="How are you feeling today?").pack(pady=5)
# # mood_entry = tk.Entry(root)
# # mood_entry.pack()

# # # Button
# # submit_btn = tk.Button(root, text="Log Mood", command=log_mood)
# # submit_btn.pack(pady=10)

# # # Result Label
# # result_label = tk.Label(root, text="", fg="blue")
# # result_label.pack()

# # # Run the app
# # root.mainloop()


# # import tkinter as tk
# # from tkinter import messagebox

# # def save_note():
# #     content = text_area.get("1.0", tk.END).strip()
# #     if content:
# #         messagebox.showinfo("Saved", "Your note has been saved!")
# #         text_area.delete("1.0", tk.END)
# #     else:
# #         messagebox.showwarning("Empty", "Note is empty. Please write something.")

# # def clear_note():
# #     text_area.delete("1.0", tk.END)

# # def exit_app():
# #     root.quit()

# # # Main window
# # root = tk.Tk()
# # root.title("Note & Reminder Pad")
# # root.geometry("400x300")

# # # Menu bar
# # menu_bar = tk.Menu(root)
# # root.config(menu=menu_bar)

# # # File menu
# # file_menu = tk.Menu(menu_bar, tearoff=0)
# # menu_bar.add_cascade(label="File", menu=file_menu)
# # file_menu.add_command(label="Save Note", command=save_note)
# # file_menu.add_command(label="Clear", command=clear_note)
# # file_menu.add_separator()
# # file_menu.add_command(label="Exit", command=exit_app)

# # # Frame for label and text
# # frame = tk.Frame(root)
# # frame.pack(pady=10)

# # tk.Label(frame, text="Write your note below:").pack()

# # # Multi-line text input
# # text_area = tk.Text(root, height=10, width=40)
# # text_area.pack()

# # # Button frame
# # button_frame = tk.Frame(root)
# # button_frame.pack(pady=10)

# # tk.Button(button_frame, text="Save", command=save_note).pack(side=tk.LEFT, padx=5)
# # tk.Button(button_frame, text="Clear", command=clear_note).pack(side=tk.LEFT, padx=5)
# # tk.Button(button_frame, text="Exit", command=exit_app).pack(side=tk.LEFT, padx=5)

# # # Run the app
# # root.mainloop()



# import tkinter as tk
# import sqlite3

# # Connect to SQLite database (or create it)
# conn = sqlite3.connect("students.db")
# cursor = conn.cursor()
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS students (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         marks INTEGER NOT NULL
#     )
# """)
# conn.commit()

# # Functions for DB operations
# def insert_data():
#     name = name_entry.get()
#     marks = marks_entry.get()
#     if name and marks.isdigit():
#         cursor.execute("INSERT INTO students (name, marks) VALUES (?, ?)", (name, int(marks)))
#         conn.commit()
#         result_label.config(text="Inserted successfully!")
#     else:
#         result_label.config(text="Invalid input.")

# def update_data():
#     name = name_entry.get()
#     marks = marks_entry.get()
#     if name and marks.isdigit():
#         cursor.execute("UPDATE students SET marks = ? WHERE name = ?", (int(marks), name))
#         conn.commit()
#         result_label.config(text="Updated successfully!")
#     else:
#         result_label.config(text="Invalid input.")

# def delete_data():
#     name = name_entry.get()
#     if name:
#         cursor.execute("DELETE FROM students WHERE name = ?", (name,))
#         conn.commit()
#         result_label.config(text="Deleted successfully!")
#     else:
#         result_label.config(text="Enter a name to delete.")

# def select_data():
#     cursor.execute("SELECT * FROM students")
#     rows = cursor.fetchall()
#     result_label.config(text="\n".join([f"{r[1]}: {r[2]} marks" for r in rows]))

# # Tkinter GUI
# root = tk.Tk()
# root.title("Student DB Manager")
# root.geometry("350x300")

# tk.Label(root, text="Name:").pack()
# name_entry = tk.Entry(root)
# name_entry.pack()

# tk.Label(root, text="Marks:").pack()
# marks_entry = tk.Entry(root)
# marks_entry.pack()

# tk.Button(root, text="Insert", command=insert_data).pack(pady=5)
# tk.Button(root, text="Update", command=update_data).pack(pady=5)
# tk.Button(root, text="Delete", command=delete_data).pack(pady=5)
# tk.Button(root, text="Show All", command=select_data).pack(pady=5)

# result_label = tk.Label(root, text="", fg="blue")
# result_label.pack(pady=10)

# root.mainloop()
# conn.close()

# import tkinter as tk
# from tkinter import messagebox
# import sqlite3

# # -------------------- Contact Class --------------------
# class Contact:
#     def __init__(self, name, phone, email):
#         self.name = name
#         self.phone = phone
#         self.email = email

# # -------------------- Database Handler --------------------
# class ContactDatabase:
#     def __init__(self, db_name="contacts.db"):
#         self.conn = sqlite3.connect(db_name)
#         self.cursor = self.conn.cursor()
#         self.cursor.execute("""
#             CREATE TABLE IF NOT EXISTS contacts (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 name TEXT NOT NULL,
#                 phone TEXT NOT NULL,
#                 email TEXT NOT NULL
#             )
#         """)
#         self.conn.commit()

#     def add_contact(self, contact):
#         self.cursor.execute("INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
#                             (contact.name, contact.phone, contact.email))
#         self.conn.commit()

#     def update_contact(self, contact_id, contact):
#         self.cursor.execute("UPDATE contacts SET name=?, phone=?, email=? WHERE id=?",
#                             (contact.name, contact.phone, contact.email, contact_id))
#         self.conn.commit()

#     def delete_contact(self, contact_id):
#         self.cursor.execute("DELETE FROM contacts WHERE id=?", (contact_id,))
#         self.conn.commit()

#     def get_all_contacts(self):
#         self.cursor.execute("SELECT * FROM contacts")
#         return self.cursor.fetchall()

# # -------------------- GUI Class --------------------
# class ContactManagerApp:
#     def __init__(self, root):
#         self.db = ContactDatabase()
#         self.root = root
#         self.root.title("Contact Manager")
#         self.root.geometry("400x400")

#         self.name_var = tk.StringVar()
#         self.phone_var = tk.StringVar()
#         self.email_var = tk.StringVar()

#         self.selected_id = None

#         self.setup_ui()
#         self.refresh_contacts()

#     def setup_ui(self):
#         tk.Label(self.root, text="Name").pack()
#         tk.Entry(self.root, textvariable=self.name_var).pack()

#         tk.Label(self.root, text="Phone").pack()
#         tk.Entry(self.root, textvariable=self.phone_var).pack()

#         tk.Label(self.root, text="Email").pack()
#         tk.Entry(self.root, textvariable=self.email_var).pack()

#         tk.Button(self.root, text="Add Contact", command=self.add_contact).pack(pady=5)
#         tk.Button(self.root, text="Update Contact", command=self.update_contact).pack(pady=5)
#         tk.Button(self.root, text="Delete Contact", command=self.delete_contact).pack(pady=5)

#         self.contact_listbox = tk.Listbox(self.root, width=50)
#         self.contact_listbox.pack(pady=10)
#         self.contact_listbox.bind("<<ListboxSelect>>", self.on_select)

#     def add_contact(self):
#         contact = Contact(self.name_var.get(), self.phone_var.get(), self.email_var.get())
#         if contact.name and contact.phone and contact.email:
#             self.db.add_contact(contact)
#             self.clear_fields()
#             self.refresh_contacts()
#         else:
#             messagebox.showwarning("Input Error", "All fields are required.")

#     def update_contact(self):
#         if self.selected_id:
#             contact = Contact(self.name_var.get(), self.phone_var.get(), self.email_var.get())
#             self.db.update_contact(self.selected_id, contact)
#             self.clear_fields()
#             self.refresh_contacts()
#         else:
#             messagebox.showwarning("Selection Error", "Select a contact to update.")

#     def delete_contact(self):
#         if self.selected_id:
#             self.db.delete_contact(self.selected_id)
#             self.clear_fields()
#             self.refresh_contacts()
#         else:
#             messagebox.showwarning("Selection Error", "Select a contact to delete.")

#     def refresh_contacts(self):
#         self.contact_listbox.delete(0, tk.END)
#         for cid, name, phone, email in self.db.get_all_contacts():
#             self.contact_listbox.insert(tk.END, f"{cid}: {name} | {phone} | {email}")

#     def on_select(self, event):
#         selection = self.contact_listbox.curselection()
#         if selection:
#             index = selection[0]
#             contact_line = self.contact_listbox.get(index)
#             cid, rest = contact_line.split(":", 1)
#             name, phone, email = [x.strip() for x in rest.split("|")]
#             self.selected_id = int(cid)
#             self.name_var.set(name)
#             self.phone_var.set(phone)
#             self.email_var.set(email)

#     def clear_fields(self):
#         self.name_var.set("")
#         self.phone_var.set("")
#         self.email_var.set("")
#         self.selected_id = None

# # -------------------- Run App --------------------
# if __name__ == "__main__":
#     root = tk.Tk()
#     app = ContactManagerApp(root)
#     root.mainloop()

# Welcome message
# print("👋 Welcome to Python Programming!")

# # Check Python version
# import sys
# print("Python version:", sys.version)

# # Hardcoded values
# name = "Shivam"
# num1 = 25
# num2 = 5

# # Greeting
# print(f"Hello, {name}! Let's do some math with {num1} and {num2}.")

# # Arithmetic operations
# print(f"Addition: {num1 + num2}")
# print(f"Subtraction: {num1 - num2}")
# print(f"Multiplication: {num1 * num2}")
# print(f"Division: {num1 / num2}")
# class student:
#     group="G9"
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
    
# s1=student("gagan",45)
# s2=student("jagbir",78)
# print(s1.name)
# print(s1.marks)
# print(s2.name)
# print(s2.marks)
# print(s1.group)
# print(s2.group)
# s2.group="G10"
# print(s1.group)
# print(s2.group)
# student.group="G11"
# print(s1.group)
# print(s2.group)

# class nike:
#     def __init__(self,name,id,salary):
#         self.name=name
#         self.id=id
#         self.salary=salary
#     def display(self):
#         print(self.name)
#         print(self.id)
#         print(self.salary)

# s3=nike("ak","peon","5000")        
# s1=nike("ragbir","manager","34000") 
# s2=nike("bagbir","assistant","43000")  
# print(s1.name)
# print(s1.id)
# print(s1.salary)
# print(s2.name)
# print(s2.id)
# print(s2.salary)
# s3.display()

# class parent1():
#     def show(self):
#         print("Chitkara University, Punjab")

# class parent2():
#    def display(self):
#        print("Chitkara University, HP") 

# class Child(parent1,parent2):
#     def a(self):
#         return "Dept. of CSE, CUIET"

# obj= Child()
# (obj.show())
# (obj.display())
# print(obj.a())

# a=[1,2,3,4,5,3,7,8]
# max=a[0]
# for num in a:
#     max=num
# print(max)

# b=[1,2,3,4,3,2,4,5,6,7]
# sum=0
# for num in b:
#     sum+=num
# print(sum)


# b=[1,2,3,4,5,6,5,4,7,8]
# x=8
# if x in b:
#     print("found")
# else:
#     print("not found")    
