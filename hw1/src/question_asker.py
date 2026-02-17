"""
HW 1: Housing Priority Calculator - Question Asker Module

This module contains the HousingQuestionAsker class responsible for gathering user input.

Step 1: Complete all required items in test_question_asker.py
Step 2: Run tests (they should fail) - this is expected!
Step 3: Implement methods below to make tests pass
Step 4: Run tests again to verify they pass
"""


class HousingQuestionAsker:
    """Class responsible for asking questions and gathering user input."""

    def ask_class_year(self) -> int:
        """Ask the student for their class year and return it as int.
        
        Requirements based on tests:
        - Prompt for class year (1=Freshman, 2=Sophomore, 3=Junior, 4=Senior)
        - Only accept integers 1-4
        - Handle invalid input gracefully (keep asking until valid)
        - Return the class year as an integer
        
        Your implementation should:
        1. Display a clear prompt
        2. Get user input
        3. Validate input (must be 1, 2, 3, or 4)
        4. Handle invalid input by asking again
        5. Return the valid integer
        """
        while True:
            try:
                year = int (input ("What is your class year? (ie for freshman type 1"))
                if year in [1,2,3,4]:
                    return year
                else:
                    print("Invalid input, try again")
            except ValueError:
                    print("Invalid input. Please enter a valid integer")
    
    def ask_graduation_status(self) -> bool:
        while True:
            try:
                grad =  input ("Have you graduated, y for yes n for no").strip().lower()
                if grad == "y":
                    return True
                elif grad == "n":
                     return False
                    
            except ValueError:
                    print("Invalid input. Please enter either y or n")
        """Ask if the student is graduating this semester.
        
        Requirements based on tests:
        - Prompt: "Are you graduating this semester? (y/n)"
        - Accept 'y', 'Y', 'n', 'N'
        - Return True for yes, False for no
        - Handle invalid input gracefully (keep asking until valid)
        
        NOTE: This method should ONLY be called for seniors (class year 4)
        The logic for when to call this is handled in hw1.py
        
        Your implementation should:
        1. Display a clear prompt
        2. Get user input
        3. Validate input (must be y/Y/n/N)
        4. Handle invalid input by asking again
        5. Return True for y/Y, False for n/N
        """
        

    def ask_credits_earned(self) -> int:
        """Ask for credits earned and return as int.
        
        Requirements based on tests:
        - Prompt: "How many credits have you earned?"
        - Accept any non-negative integer (0 or higher)
        - Handle invalid input gracefully (non-numbers, negative numbers)
        - Return the valid integer
        
        Your implementation should:
        1. Display a clear prompt
        2. Get user input
        3. Validate input (must be non-negative integer)
        4. Handle invalid input by asking again
        5. Return the valid integer
        """
        
        while True:
            try:
                credits = int(input("How many credits have you earned? "))
                if credits >= 0:  
                    return credits
                else:
                 print("Invalid input. Credits cannot be negative.")
            except ValueError:
                print("Invalid input. Please enter a valid positive integer.")

       

    def ask_additional_questions(self) -> dict[str, bool]:
        def ask_yes_no(prompt: str) -> bool:
            while True:
                response = input(prompt).strip().lower()
                if response == "y":
                    return True
                elif response == "n":
                    return False
                else:
                    print("Invalid input. Please enter 'y' or 'n'.")
        older_than_23 = ask_yes_no("Are you older than 23? (y/n): ")

        honors = ask_yes_no("Are you in the honors program? (y/n): ")

        return {"older_than_23": older_than_23, "honors": honors}