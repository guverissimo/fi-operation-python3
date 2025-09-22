from decimal import Decimal
from enums.operation_enum import OperationEnum

class Operation:
    def __init__(self, operation: OperationEnum, unit_cost: Decimal, quantity: int):
        if not isinstance(operation, OperationEnum):
            raise ValueError("operation must be an instance of OperationEnum")
        self._type = operation
        self._unit_cost = unit_cost
        self._quantity = quantity
        self._tax = 10

    @property
    def type(self):
        return self._type

    @property
    def unit_cost(self):
        return self._unit_cost

    @unit_cost.setter
    def unit_cost(self, value: Decimal):
        self._unit_cost = value

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value: int):
        self._quantity = value

    def __str__(self):
        return f"Operation={self._type.value}, Unit Cost={self._unit_cost}, Quantity={self._quantity}"

    def total(self):
        return self.quantity * self.unit_cost