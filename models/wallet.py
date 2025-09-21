from decimal import Decimal
from models.operation import Operation
from enums.operation_enum import OperationEnum


class Wallet():
    def __init__(self):
        self._balance:Decimal = Decimal("0")
        self._history:list[Operation] = []
    
    @property 
    def balance(self):
        return self._balance
    
    @balance.setter
    def balance(self, value: Decimal):
        self._balance += value
        
    @property
    def history(self):
        return self._history
    
    @history.setter
    def history(self, operation:Operation):
        self._history.append(operation)      
    
    def add_operation(self, operation:Operation):
        self._history.append(operation)
        if operation.type == OperationEnum.BUY:
            self._balance -= operation.unit_cost * operation.quantity
        elif operation.type == OperationEnum.SELL:
            self._balance += operation.unit_cost * operation.quantity

    def __str__(self):
        return f'Balance={self.balance}, History={[str(op) for op in self._history]}'
            
        