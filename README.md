# ELEC4-Python-Medrano

**Name:** Mark Allen Medrano

**Section:** IV-BSIT B

**Repository:** https://github.com/Aizz27/ELEC4-Python-Medrano

## Activities

**Set 1** (folder: SET 1)

- **P1:** Student Grade Calculator (functions)
- **P2:** Custom module: student_utils
- **P3:** Student Record Manager (lists and sets)
- **P4:** Safe Menu Program (exceptions)

**Set 2** (folder: SET 2)

- **P5:** Student Information File System (file I/O)
- **P6:** Recursion Toolkit
- **P7:** Student Management System (classes)
- **P8:** Inheritance and Polymorphism

## Project structure

    ELEC4-Python-Medrano/
      SET 1/
        P1_grade_calculator/
        P2_student_utils/
        P3_record_manager/
        P4_safe_menu/
        screenshots/
      SET 2/
        P5_file_system/
        P6_recursion_toolkit/
        P7_student_management/
        P8_inheritance_polymorphism/
        screenshots/

## Requirements

- Python 3 installed (check with `python --version`)
- Git installed (check with `git --version`)

## Get the code

**1. Clone the repository** (first time only):

    git clone https://github.com/Aizz27/ELEC4-Python-Medrano.git
    cd ELEC4-Python-Medrano

**2. Switch to the branch you want** (set-1 or set-2):

    git checkout set-2

If Git says the branch is not found:

    git fetch origin
    git checkout set-2

**3. Already cloned before? Get the latest changes:**

    git checkout set-2
    git pull origin set-2

**4. Check that it worked:**

    git branch

The `*` should be next to `set-2`.

**Note:** After the pull requests are merged, all the code is also on the `main` branch:

    git checkout main
    git pull origin main

## How to run

Open a terminal in the main project folder (ELEC4-Python-Medrano), then run the program you want.

**Set 1**

    python "SET 1/P1_grade_calculator/grade_calculator.py"

    cd "SET 1/P2_student_utils"
    python main.py
    cd ../..

    python "SET 1/P3_record_manager/record_manager.py"

    python "SET 1/P4_safe_menu/safe_menu.py"

**Set 2**

    python "SET 2/P5_file_system/student_file_system.py"

    python "SET 2/P6_recursion_toolkit/recursion_toolkit.py"

    python "SET 2/P7_student_management/student_management.py"

    python "SET 2/P8_inheritance_polymorphism/inheritance_polymorphism.py"

Programs P3 to P7 show a menu. Type the number of the option you want. The last option in each menu is Exit. P5 saves its data in `SET 2/P5_file_system/students.txt`.

## Screenshots

### Set 1

**P1: Student Grade Calculator**

Testing the three functions:

![P1 output 1](SET%201/screenshots/P1_output1.png)

Running the full program with my grades:

![P1 output 2](SET%201/screenshots/P1_output2.png)

**P2: Custom module student_utils**

Running main.py, which uses the student_utils module:

![P2 output](SET%201/screenshots/P2_output.png)

**P3: Student Record Manager**

Adding students (part 1):

![P3 output 1](SET%201/screenshots/P3_output1.png)

Adding students (part 2):

![P3 output 2](SET%201/screenshots/P3_output2.png)

Showing all students and the unique sections:

![P3 output 3](SET%201/screenshots/P3_output3.png)

**P4: Safe Menu Program**

Dividing two numbers, including the divide-by-zero error:

![P4 output 1](SET%201/screenshots/P4_output1.png)

Getting an item, entering an age, and opening a file that does not exist:

![P4 output 2](SET%201/screenshots/P4_output2.png)

### Set 2

**P5: Student Information File System**

Add a student and save it to the file:

![P5 output 1](SET%202/screenshots/P5_output1.png)

View all students:

![P5 output 2](SET%202/screenshots/P5_output2.png)

Search for a student:

![P5 output 3](SET%202/screenshots/P5_output3.png)

Delete a student and view the list again:

![P5 output 4](SET%202/screenshots/P5_output4%204.png)

**P6: Recursion Toolkit**

Factorial:

![P6 output 1](SET%202/screenshots/P6_output1.png)

Fibonacci:

![P6 output 2](SET%202/screenshots/P6_output2.png)

Sum of digits:

![P6 output 3](SET%202/screenshots/P6_output3.png)

Reverse a string:

![P6 output 4](SET%202/screenshots/P6_output4.png)

Palindrome checker:

![P6 output 5](SET%202/screenshots/P6_output5.png)

Power:

![P6 output 6](SET%202/screenshots/P6_output6.png)

**P7: Student Management System**

Add a student:

![P7 output 1](SET%202/screenshots/P7_output1.png)

Add a grade to a student:

![P7 output 2](SET%202/screenshots/P7_output2.png)

Show all students:

![P7 output 3](SET%202/screenshots/P7_output3.png)

Show one student:

![P7 output 4](SET%202/screenshots/P7_output4.png)

Remove a student and show all students again:

![P7 output 5](SET%202/screenshots/P7_output5.png)

**P8: Inheritance and Polymorphism**

![P8 output](SET%202/screenshots/P8_output.png)