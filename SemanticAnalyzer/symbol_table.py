class SymbolTable:
    def __init__(self):
        self.symbol_table = {}

    def declare(self, varname, data_type):
        if varname not in self.symbol_table:
            self.symbol_table[varname] = data_type
        else:
            print(f"Semantic Error: {varname} already declared")

    def resolve(self, varname):
        if varname in self.symbol_table:
            return self.symbol_table[varname]
        else:
            return "Semantic Error: variable not found"
        
globalTable = SymbolTable()

globalTable.declare("x", "int")
globalTable.declare("y", "float")
globalTable.declare("x", "float") 
print(globalTable.symbol_table)

print(globalTable.resolve("x"))
print(globalTable.resolve("y"))
print(globalTable.resolve("z"))


