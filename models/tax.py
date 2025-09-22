class Tax():
    def __init__(self, tax: float):
        self._tax:float = tax
        
    @property
    def tax(self):
        return self._tax
    
    @tax.setter
    def tax(self, tax):
        self._tax = tax
    
    def calc_taxes(self, value):
        return value + ( self.tax / 100)