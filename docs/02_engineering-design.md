# Engineering Design Document


## Overview

[Provide a system-level explanation of:

- major components of your application and how they interact.
- data flow at a high level

A friend should be able to read this section and, at a glance, understand how the application works. ]
My app helps people with math by giving them randomly generated math problems that increase in difficulty as you progress. It does this by using a level system to determine the difficulty of each problem. for Example levels 1-2 would only be simple 2-3 digit addition while levels 5-6 would have harder 3-4 digit multiplication. The data flow begins when the user starts the app. you start at level one and the question generator creates a problem correlating to that level. the user answers the question which is than seen by the answer checker then the result is passed to the scoring and progression system, which is than used to determine your level and final score.
## System Diagrams

[This document must include one or more of the following:

- block diagram of your proposed functions and modules, including external libraries
- flowchart of logic for critical flows
- mockups of any program-driven user interfaces, if applicable]

## Technical Details


### Inputs

[What information will you take from the user? How will you take it (terminal, UI, file, ext)? What data types will you need to store user-entered information? ]
The information i will take from the user is the answer they input for each question and how many questions theyve answered  correctly in a row 
The information i take from the user is the answer they enter into the terminal for each math problem. the app will keep track of how many questions the user answered correctly in a row so that it can measure progress. The main data type for the users answers will be integers because the problems will all include fixed numbers.
#### Handling bad inputs

[How will your app handle bad user inputs?] 
it will tell them theyve answered incorrectly 
### Logic

[At a high level, describe the logic you will need to apply. What Python tools will you use to capture that logic? For loops, while loops, exceptions?] 
The app will use several typles of logic to run. A while loop will be used to keep the app running and presenting questions to the user until the game ends. conditional statements like (if, elif, and else,) will be used to determine which level the user is on, generate the correct math problem. 
### Functions

[How will you break your flow of logic up into functions? Write some psuedo code for your `main()` function to show how your app will coordinate its duties.]

``` python
def main():
    """
    Set level to 1
    Set correct_streak to 0

    While the game is running:
        Generate a math question based on the current level
        Display the question to the user
        Get the user's answer

        If the answer is correct:
            Increase correct_streak
            Display "Correct!"

            If correct_streak reaches level requirement:
                Increase level
                Display level up message

        Else:
            Reset correct_streak to 0
            Display "Incorrect"

    Display goodbye message
    """
    pass

### Libraries

[How can you leverage external libraries to:

- take advantage of functionality already written and tested by others?
- improve the performance, user experience, or features in your application?

All apps should leverage libraries. ]
using numpy can improve the performance of calculations because its provides mathmatical functions that are useful especially if i decide to add more advanced math in the future 
### Output

[What exactly will you output to the user? Options could be:

- printing a report to the terminal at the end of a program
- repeatedly giving users updates on an iterative process
- creating a file based on user-entered data
while the tutor is running it outputs math problems and once it ends it puts out a report on how you did.
If applicable, show an example output below:]

```What is 13 + 6? 19
Correct!
Current streak: 1

```What is 17 + 8? 24
Wrong! The correct answer was 25.
You answered 12 question(s) correctly in a row.
What is 17 - 13? 4
✅ Correct! Streak: 1
What is 14 - 18? -4
✅ Correct! Streak: 2
What is 2 * 2? 4
✅ Correct! Streak: 3
What is 6 - 5? 1
✅ Correct! Streak: 4
What is 9 / 1? 9
✅ Correct! Streak: 5
What is 2 - 13? -11
✅ Correct! Streak: 6
What is 4 + 3? 7
✅ Correct! Streak: 7
What is 7 * 6? 42
✅ Correct! Streak: 8
What is 17 + 7? 24
✅ Correct! Streak: 9
What is 1 * 3? 3
✅ Correct! Streak: 10
What is 11 - 13? 2
❌ Wrong!
The correct answer was -2.
Final streak: 10