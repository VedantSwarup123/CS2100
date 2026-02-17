from abc import ABC, abstractmethod

"""
Please implement the Clothing abstract base class according to the comments describing its functionality.
It will have abstract aspects which are implemented by concrete subclasses.

Then, create two classes which implement the Clothing interface.
Examples include Shirt, Pants, and Scarf.
"""

class Clothing(ABC):
    # Interface for Clothing. All of its methods should be abstract. It is the base class for all types of clothing.
    @property
    @abstractmethod
    def color(self) -> str:
        # Abstract property that must be implemented by concrete subclasses
        pass

    @property
    @abstractmethod
    def material(self) -> str:
        # Abstract property that must be implemented by concrete subclasses
        pass

class Shirt(Clothing):
    def __init__(self, color:str, material:str)->None: 
            self._color = color
            self._material = material

    @property
    def color(self) -> str:
        return self._color

    @property
    def material(self) -> str:
        return self._material
    def __str__(self) -> str:
        return f"{self.color} {self.material} {self.__class__.__name__.lower()}"

            
            
class Pants(Clothing):
    def __init__(self, color:str, material:str)->None:
            self._color = color
            self._material = material

    @property
    def color(self) -> str:
        return self._color

    @property
    def material(self) -> str:
        return self._material
    def __str__(self) -> str:
        return f"{self.color} {self.material} {self.__class__.__name__.lower()}"

     
            




