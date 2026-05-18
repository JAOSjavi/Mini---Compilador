class SymbolTable:
    def __init__(self):
        self._symbols = {}

    def declare(self, name, kind):
        if name in self._symbols:
            raise ValueError(f"'{name}' ya fue declarado previamente como {self._symbols[name]}.")
        self._symbols[name] = kind

    def exists(self, name):
        return name in self._symbols

    def kind_of(self, name):
        return self._symbols.get(name)

    def all_symbols(self):
        return dict(self._symbols)

'''
IR GENERATOR.PY
SEMANTICAVISITOR
'''