import sys
sys.path.append(".") # Fill in this path
from src.q1 import Clothing
from src.q1 import Shirt
from src.q1 import Pants


"""
Cotton clothes shrink in the dryer.
Please implement the dry() function below according to the comments. You will need to write documentation.
Don't forget the path above.
"""

def dry(clothes: list[Clothing]) -> None:
    # Iterate through the clothes which are passed to the argument, and if any are 
    # made of cotton, it should print a message saying that it shrank that clothing item.
    # Tip: override __str__() in the Clothing classes.
    message_of_shrinkage = " "
    for c in clothes:
        if c.material == "cotton":
            message_of_shrinkage+=(f"{str(c)} shrank!,")
    print(message_of_shrinkage) 


def main() -> None:
    c1= Shirt("red", "cotton")
    c2= Pants("blue", "polyester")
    c3= Shirt("green", "cotton")
    dry([c1, c2, c3])

if __name__ == '__main__':
    main()
