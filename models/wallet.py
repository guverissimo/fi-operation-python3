from decimal import Decimal
from models.operation import Operation
from enums.operation_enum import OperationEnum


class Wallet():
    def __init__(self):
        self._balance:Decimal = Decimal("0")
        self._history:list[Operation] = []
        self._assets = {}
        self._tax = Decimal(10)
        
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
            total = operation.unit_cost * operation.quantity
            fee = total * (self._tax / 100)
            self._balance -= total + fee
            print()
            print(f"Operation Buy:\n Unit Value: {operation.unit_cost}\n Quantity: {operation.quantity}\n Value: {total} | Tax: {self._tax}% | Total {total + fee} ")
            print()
        elif operation.type == OperationEnum.SELL:
            total = operation.unit_cost * operation.quantity
            fee = total * (self._tax / 100)
            self._balance += total - fee
            print()
            print(f"Operation Sell:\n Unit Value: {operation.unit_cost}\n Quantity: {operation.quantity}\n Value: {total} | Tax: {self._tax}% | Total {total - fee} ")
            print()
    def __str__(self):
        return f'Balance: {self.balance}\nHistory: {[str(op) for op in self._history]}'
            
        