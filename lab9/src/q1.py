"""
Please add methods to the Coordinates class to make it possible to compare Coordinates.
A Coordinates object is "smaller" if it is closer to Oakland, CA.
Test that the comparison works the way you want.
"""

import math


class Coordinates:
    """A class representing geographical coordinates."""

    oak_lat = 37.8044  # Oakland, CA
    oak_lon = -122.2712

    def __init__(self, latitude: float, longitude: float):
        """Initialize a Coordinates object with latitude and longitude."""
        self.latitude = latitude
        self.longitude = longitude

    def distance_to_oakland(self) -> float:
        """Calculate the Euclidean distance from this coordinate to Oakland, CA."""
        lat_diff = self.latitude - Coordinates.oak_lat
        lon_diff = self.longitude - Coordinates.oak_lon
        return math.sqrt(lat_diff ** 2 + lon_diff ** 2)

    def __lt__(self, other: "Coordinates") -> bool:
        """Return True if this coordinate is closer to Oakland than other."""
        return self.distance_to_oakland() < other.distance_to_oakland()

    def __le__(self, other: "Coordinates") -> bool:
        """Return True if this coordinate is closer or equal distance to Oakland than other."""
        return self.distance_to_oakland() <= other.distance_to_oakland()

    def __eq__(self, other: object) -> bool:
        """Return True if this coordinate is the same distance to Oakland as other."""
        if not isinstance(other, Coordinates):
            return False
        return self.distance_to_oakland() == other.distance_to_oakland()

    def __ne__(self, other: object) -> bool:
        """Return True if this coordinate is not the same distance to Oakland as other."""
        return not self.__eq__(other)

    def __gt__(self, other: "Coordinates") -> bool:
        """Return True if this coordinate is farther from Oakland than other."""
        return self.distance_to_oakland() > other.distance_to_oakland()

    def __ge__(self, other: "Coordinates") -> bool:
        """Return True if this coordinate is farther or equal distance to Oakland than other."""
        return self.distance_to_oakland() >= other.distance_to_oakland()

    def __repr__(self) -> str:
        """Return a string representation of this Coordinates object."""
        return f"Coordinates({self.latitude}, {self.longitude})"



if __name__ == "__main__":
    oakland = Coordinates(37.8044, -122.2712) 
    san_francisco = Coordinates(37.7749, -122.4194)  
    berkeley = Coordinates(37.8715, -122.2730)  
    los_angeles = Coordinates(34.0522, -118.2437)  

    print("Testing Coordinates comparison:")
    print(f"Oakland: {oakland}, distance to Oakland: {oakland.distance_to_oakland():.4f}")
    print(f"Berkeley: {berkeley}, distance to Oakland: {berkeley.distance_to_oakland():.4f}")
    print(f"San Francisco: {san_francisco}, distance to Oakland: {san_francisco.distance_to_oakland():.4f}")
    print(f"Los Angeles: {los_angeles}, distance to Oakland: {los_angeles.distance_to_oakland():.4f}")
    print()

    # Test comparisons
    print(f"Berkeley < San Francisco: {berkeley < san_francisco}") 
    print(f"Oakland < Berkeley: {oakland < berkeley}") 
    print(f"Los Angeles > San Francisco: {los_angeles > san_francisco}")  
    print(f"Oakland <= oakland: {oakland <= oakland}")  
