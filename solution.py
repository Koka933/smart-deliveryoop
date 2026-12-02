"""
Smart Delivery Management System
OOP Assignment 01 - Complete Solution
"""

_UNSET = object()


class DeliveryAddress:
    """Represents a physical delivery address."""

    def __init__(self, city: str, street: str, building_number: int):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self) -> str:
        """Returns the complete address as a single formatted string."""
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    """Represents a delivery shipment with encapsulated properties."""

    def __init__(
        self,
        tracking_code: str,
        description: str,
        weight: float,
        delivery_fee: float,
        destination: DeliveryAddress,
    ):
        if not tracking_code or not tracking_code.strip():
            raise ValueError("Tracking code cannot be empty.")
        self.__tracking_code = tracking_code.strip()

        # Use property setters for validation
        self.Description = description
        self.Weight = weight

        if delivery_fee <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = float(delivery_fee)

        self.Destination = destination

    @property
    def TrackingCode(self) -> str:
        """Read-only tracking code."""
        return self.__tracking_code

    @property
    def Description(self) -> str:
        return self.__description

    @Description.setter
    def Description(self, value: str):
        if not value or not value.strip():
            raise ValueError("Description cannot be empty.")
        self.__description = value.strip()

    @property
    def Weight(self) -> float:
        return self.__weight

    @Weight.setter
    def Weight(self, value: float):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self.__weight = float(value)

    @property
    def DeliveryFee(self) -> float:
        """Public getter; can only be modified internally or via UpdateDeliveryFee."""
        return self.__delivery_fee

    def _set_delivery_fee(self, value: float):
        """Private setter for delivery fee."""
        if value > 0:
            self.__delivery_fee = float(value)

    @property
    def Destination(self) -> DeliveryAddress:
        return self.__destination

    @Destination.setter
    def Destination(self, value: DeliveryAddress):
        if not isinstance(value, DeliveryAddress):
            raise TypeError("Destination must be a DeliveryAddress instance.")
        self.__destination = value

    @property
    def EstimatedCost(self) -> float:
        """Calculated property: DeliveryFee + (Weight * 5)."""
        return self.__delivery_fee + (self.__weight * 5)

    def UpdateDeliveryFee(self, new_fee: float) -> bool:
        """Updates the delivery fee only when new_fee is greater than 0."""
        if new_fee > 0:
            self._set_delivery_fee(new_fee)
            return True
        return False

    def PrintShipment(self) -> None:
        """Prints all shipment information, including the estimated cost."""
        print("---")
        print(f"Tracking Code: {self.TrackingCode}")
        print(f"Description: {self.Description}")
        print(f"Weight: {self.Weight:g} KG")
        print(f"Delivery Fee: {self.DeliveryFee:g} EGP")
        print(f"Destination: {self.Destination.GetFullAddress()}")
        print(f"Estimated Cost: {self.EstimatedCost:g} EGP")


class DeliveryCenter:
    """Manages up to 10 shipments."""

    MAX_CAPACITY = 10

    def __init__(self):
        self.__shipments: list[Shipment | None] = [None] * self.MAX_CAPACITY

    def indexer(self, index: int, shipment=_UNSET):
        """
        Gets or replaces a shipment at the given index.
        - Getter: returns None if index is invalid.
        - Setter: does nothing if index is invalid.
        """
        if shipment is _UNSET:
            if 0 <= index < self.MAX_CAPACITY:
                return self.__shipments[index]
            return None
        else:
            if 0 <= index < self.MAX_CAPACITY:
                self.__shipments[index] = shipment

    def __getitem__(self, index: int):
        return self.indexer(index)

    def __setitem__(self, index: int, shipment: Shipment):
        self.indexer(index, shipment)

    def AddShipment(self, shipment: Shipment) -> bool:
        """
        Adds a shipment to the first available position.
        Returns True if added successfully, False if the center is full.
        """
        for i in range(self.MAX_CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


def read_positive_float(prompt: str) -> float:
    """Helper to read a valid positive float from the user."""
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Value must be greater than 0. Please try again.")
        except ValueError:
            print("Invalid number. Please try again.")


def read_int(prompt: str) -> int:
    """Helper to read a valid integer from the user."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid integer. Please try again.")


def read_non_empty_string(prompt: str) -> str:
    """Helper to read a non-empty string from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b & c. Read data for three shipments, create them, and add to DeliveryCenter
    num_shipments = 3
    for i in range(1, num_shipments + 1):
        print(f"\nEnter Shipment {i} Data")
        tracking_code = read_non_empty_string("Tracking Code: ")
        description = read_non_empty_string("Description: ")
        weight = read_positive_float("Weight: ")
        delivery_fee = read_positive_float("Delivery Fee: ")
        city = read_non_empty_string("City: ")
        street = read_non_empty_string("Street: ")
        building_number = read_int("Building Number: ")

        address = DeliveryAddress(city, street, building_number)
        shipment = Shipment(tracking_code, description, weight, delivery_fee, address)

        if center.AddShipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery center is full. Could not add shipment.")

    # d. Print the three shipments using the indexer method
    print("\nAll Shipments")
    for i in range(num_shipments):
        shipment = center.indexer(i)
        if shipment is not None:
            shipment.PrintShipment()

    # e & f. Ask user for a tracking code and search for it
    search_code = input("\nEnter a tracking code to search: ").strip()
    found_shipment = None
    for i in range(DeliveryCenter.MAX_CAPACITY):
        shipment = center.indexer(i)
        if shipment is not None and shipment.TrackingCode.lower() == search_code.lower():
            found_shipment = shipment
            break

    if found_shipment is not None:
        print(f"Shipment found: {found_shipment.TrackingCode}")
        print(found_shipment.Description)
        found_shipment.PrintShipment()
    else:
        print("Shipment not found.")

    # g. Demonstrate DeliveryAddress class copy behavior
    print("\n--- DeliveryAddress Copy Behavior Demo ---")
    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    address2 = address1  # Copies the reference to the same object
    address2.City = "Alexandria"
    address2.BuildingNumber = 42

    print(f"Original address1: {address1.GetFullAddress()}")
    print(f"Modified address2: {address2.GetFullAddress()}")


if __name__ == "__main__":
    main()
