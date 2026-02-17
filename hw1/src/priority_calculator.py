"""
HW 1: Housing Priority Calculator - Priority Calculator Module

This module contains the HousingPriorityCalculator class 
responsible for calculating priority scores.

Implement each method as described in the handout.
"""

class HousingPriorityCalculator:
    """Class responsible for calculating priority scores based on student information."""

    def points_for_class_year(self, year: int) -> int:
        if year==1:
            return 10
        elif year==2:
            return 25
        elif year==3:
            return 40
        elif year==4:
            return 70
        else:
            #this shouldnt happen but I put this here just in case
            return 0
        """
        Given an integer `year`, return points based on your scoring system.

        Here, you may assume year is an integer from 1 to 4, since we already 
        validated input in the question asker. 

        Example scoring systems:
        - Linear: Freshman=1, Sophomore=2, Junior=3, Senior=4
        - Exponential: Freshman=2, Sophomore=4, Junior=8, Senior=16
        - Custom: Design your own fair system

        Document your chosen system in SUMMARY.md!
        
        Implement logic to calculate points based on class year
        """
       

    def points_for_graduation(self, is_graduating: bool) -> int:

        """ 
        Return points based on graduation status.

        Typical approach: graduating students get bonus points (e.g., 5),
        non-graduating students get 0. But you can design your own system.
        
        Implement logic for calculating points for a graduating student
        """
        if is_graduating:
         return 30
        else:
         return 0

    def points_for_credits(self, num_credits: int) -> int:
        return num_credits
        """
        Compute points based on credits earned.

        Example systems:
        - 1 point per credit
        - 0.5 points per credit
        - Tiered system: 0-30 credits = 1pt each, 31+ = 2pts each
        - Maximum cap: up to 50 credits count

        Here, you may assume num_credits is a non-negative integer,
        since we already validated input in the question asker.

        Document your system in SUMMARY.md!
        
        Implement points system for credits.
        """
        pass

    def points_for_additional_questions(self, responses: dict[str, bool]) -> int:
        """
        Given the dict from ask_additional_questions(), assign points.

        Example:
        - 'old23': True → 2 points, False → 0 points
        - 'honors': True → 3 points, False → 0 points
        - Total for {'old23': True, 'honors': False} = 2 + 0 = 2 points

        Design your own questions and point values!
        
        Implement scoring logic.
        """
        total=0
        if responses["older_than_23"]:
            total += 10

        if responses["honors"]:
            total += 15
    
        return total

    def calculate_total_score(
        self,
        year: int,
        is_graduating: bool,
        num_credits: int,
        additional_responses: dict[str, bool],
    ) -> int:
        total = (
        self.points_for_class_year(year)
        + self.points_for_graduation(is_graduating)
        + self.points_for_credits(num_credits)
        + self.points_for_additional_questions(additional_responses)
    )
        return total


        