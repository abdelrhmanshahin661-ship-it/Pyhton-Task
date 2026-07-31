Lightning McQueen's To-Do List

Project Description

Lightning McQueen's To-Do List is a simple Python console application inspired by the Disney Pixar movie *Cars*. The app helps users manage their daily tasks with a fun racing theme. Users can add tasks, view their to-do list, mark tasks as completed, remove tasks, and save the list to a text file before exiting.

---

 Features

- Add one or more tasks.
- View all tasks with their completion status.
- Mark tasks as completed.
- Delete tasks from the list.
- Save all tasks to a text file (`the list.txt`) when exiting the program.
- User-friendly menu with a Lightning McQueen theme.

---

 Requirements

To run this project, you need:

- Python 3.8 or later
- No external libraries are required.
- A terminal or command prompt.


---

 Challenges I Faced

While building this project, I faced a few challenges:

- Managing tasks with unique numbers using a dictionary.
- Tracking completed tasks by checking whether a task ends with `" (done)"`.
- Preventing errors when users enter invalid task numbers.
- Saving all tasks to a text file before the program exits.

---
 Challenges I Faced

While building this To-Do List application, I ran into a few challenges:

Managing tasks with unique numbers:
  At first, I wasn't sure how to keep each task associated with its own number. I solved this by using a Python dictionary where the key is the task number and the value is the task description.

Tracking completed tasks:
  I needed a way to know whether a task was completed. Instead of creating another data structure, I appended `" (done)"` to the task's text and used the `endswith()` method to check its status when displaying the list.

Handling invalid user input:
  Users might enter a task number that doesn't exist when marking or deleting a task. I solved this by checking whether the entered number exists in the dictionary before performing any action and displaying a friendly message if it doesn't.

Saving tasks before exiting:
  I wanted the tasks to be stored in a text file when the program closes. I solved this by writing all tasks to `the list.txt` before exiting and then closing the file properly.

## Author

Abdelrahman Shaheen
