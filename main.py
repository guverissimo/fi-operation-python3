from models.operation import Operation
from enums.operation_enum import OperationEnum
from models.wallet import Wallet

op = [
  { "asset": 'BTC', "operation": "buy", "unitCost": 10, "quantity": 100 },
  { "asset": 'BTC', "operation": "sell", "unitCost": 15, "quantity": 50 }
]

wallet = Wallet()

for item in op:
    operation = Operation(operation=OperationEnum(item['operation'].lower()), 
                          unit_cost=item['unitCost'], 
                          quantity=item['quantity'])
    wallet.add_operation(operation)
    
    
print(wallet.__str__())