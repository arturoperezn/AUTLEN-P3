# Integrantes: Bea Gallo y Arturo Perez Noves. Grupo 1322, pareja 15.
from __future__ import annotations

from typing import AbstractSet, Collection, Optional, Dict, List

class RepeatedCellError(Exception):
    """Exception for repeated cells in LL(1) tables."""

class SyntaxError(Exception):
    """Exception for parsing errors."""

class Grammar:
    """
    Class that represents a grammar.

    Args:
        terminals: Terminal symbols of the grammar.
        non_terminals: Non terminal symbols of the grammar.
        productions: Dictionary with the production rules for each non terminal
          symbol of the grammar.
        axiom: Axiom of the grammar.

    """

    def __init__(
        self,
        terminals: AbstractSet[str],
        non_terminals: AbstractSet[str],
        productions: Dict[str, List[str]],
        axiom: str,
    ) -> None:
        if terminals & non_terminals:
            raise ValueError(
                "Intersection between terminals and non terminals "
                "must be empty.",
            )

        if axiom not in non_terminals:
            raise ValueError(
                "Axiom must be included in the set of non terminals.",
            )

        if non_terminals != set(productions.keys()):
            raise ValueError(
                f"Set of non-terminals and productions keys should be equal."
            )
        
        for nt, rhs in productions.items():
            if not rhs:
                raise ValueError(
                    f"No production rules for non terminal symbol {nt} "
                )
            for r in rhs:
                for s in r:
                    if (
                        s not in non_terminals
                        and s not in terminals
                    ):
                        raise ValueError(
                            f"Invalid symbol {s}.",
                        )

        self.terminals = terminals
        self.non_terminals = non_terminals
        self.productions = productions
        self.axiom = axiom
        self._first = None
        self._follow = None

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"terminals={self.terminals!r}, "
            f"non_terminals={self.non_terminals!r}, "
            f"axiom={self.axiom!r}, "
            f"productions={self.productions!r})"
        )


    def compute_first(self, sentence: str) -> AbstractSet[str]:
        """
        Method to compute the first set of a string.

        Args:
            str: string whose first set is to be computed.

        Returns:
            First set of str.
        """

        if any(s not in self.terminals | self.non_terminals for s in sentence):
            raise ValueError("La cadena contiene símbolos ajenos a la gramática")
        self._compute_first_sets()
        return self._first_of(sentence)

    def _first_of(self, sentence):
        """FIRST de una cadena a partir de los conjuntos actuales."""
        result = set()
        for symbol in sentence:
            first = {symbol} if symbol in self.terminals else self._first[symbol]
            result.update(first - {""})
            if "" not in first:
                break
        else:
            result.add("")
        return result

    def _compute_first_sets(self):
        if self._first is not None:
            return
        self._first = {nt: set() for nt in self.non_terminals}
        changed = True
        while changed:
            changed = False
            for nt, alternatives in self.productions.items():
                for rhs in alternatives:
                    before = len(self._first[nt])
                    self._first[nt].update(self._first_of(rhs))
                    changed |= len(self._first[nt]) != before


    def compute_follow(self, symbol: str) -> AbstractSet[str]:
        """
        Method to compute the follow set of a non-terminal symbol.

        Args:
            symbol: non-terminal whose follow set is to be computed.

        Returns:
            Follow set of symbol.
        """

        if symbol not in self.non_terminals:
            raise ValueError("Se esperaba un no terminal")
        self._compute_follow_sets()
        return set(self._follow[symbol])

    def _compute_follow_sets(self):
        if self._follow is not None:
            return
        self._compute_first_sets()
        self._follow = {nt: set() for nt in self.non_terminals}
        self._follow[self.axiom].add("$")
        changed = True
        while changed:
            changed = False
            for nt, alternatives in self.productions.items():
                for rhs in alternatives:
                    for i, symbol in enumerate(rhs):
                        if symbol not in self.non_terminals:
                            continue
                        first = self._first_of(rhs[i + 1:])
                        before = len(self._follow[symbol])
                        self._follow[symbol].update(first - {""})
                        if "" in first:
                            self._follow[symbol].update(self._follow[nt])
                        changed |= len(self._follow[symbol]) != before


    def get_ll1_table(self) -> Optional[LL1Table]:
        """
        Method to compute the LL(1) table.

        Returns:
            LL(1) table for the grammar, or None if the grammar is not LL(1).
        """

        self._compute_follow_sets()
        table = LL1Table(self.non_terminals, self.terminals | {"$"})
        try:
            for nt, alternatives in self.productions.items():
                for rhs in alternatives:
                    first = self._first_of(rhs)
                    lookaheads = first - {""}
                    if "" in first:
                        lookaheads |= self._follow[nt]
                    for terminal in lookaheads:
                        table.add_cell(nt, terminal, rhs)
        except RepeatedCellError:
            return None
        return table


    def is_ll1(self) -> bool:
        return self.get_ll1_table() is not None


class LL1Table:
    """
    LL1 table. Initially all cells are set to None (empty). Table cells
    must be filled by calling the method add_cell.

    Args:
        non_terminals: Set of non terminal symbols.
        terminals: Set of terminal symbols.

    """

    def __init__(
        self,
        non_terminals: AbstractSet[str],
        terminals: AbstractSet[str],
    ) -> None:

        if terminals & non_terminals:
            raise ValueError(
                "Intersection between terminals and non terminals "
                "must be empty.",
            )

        self.terminals: AbstractSet[str] = terminals
        self.non_terminals: AbstractSet[str] = non_terminals
        self.cells: Dict[str, Dict[str, Optional[str]]] = {nt: {t: None for t in terminals} for nt in non_terminals}

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"terminals={self.terminals!r}, "
            f"non_terminals={self.non_terminals!r}, "
            f"cells={self.cells!r})"
        )

    def add_cell(self, non_terminal: str, terminal: str, cell_body: str) -> None:
        """
        Adds a cell to an LL(1) table.

        Args:
            non_terminal: Non termial symbol (row)
            terminal: Terminal symbol (column)
            cell_body: content of the cell 

        Raises:
            RepeatedCellError: if trying to add a cell already filled.
        """
        if non_terminal not in self.non_terminals:
            raise ValueError(
                "Trying to add cell for non terminal symbol not included "
                "in table.",
            )
        if terminal not in self.terminals:
            raise ValueError(
                "Trying to add cell for terminal symbol not included "
                "in table.",
            )
        if not all(x in self.terminals | self.non_terminals for x in cell_body):
            raise ValueError(
                "Trying to add cell whose body contains elements that are "
                "not either terminals nor non terminals.",
            )            
        if self.cells[non_terminal][terminal] is not None:
            raise RepeatedCellError(
                f"Repeated cell ({non_terminal}, {terminal}).")
        else:
            self.cells[non_terminal][terminal] = cell_body

    def analyze(self, input_string: str, start: str) -> ParseTree:
        """
        Method to analyze a string using the LL(1) table.

        Args:
            input_string: string to analyze.
            start: initial symbol.

        Returns:
            Complete derivation tree. Epsilon leaves have root ""; the end marker
            "$" is not a tree node. input_string includes one trailing "$".

        Raises:
            SyntaxError: if the input string is not syntactically correct.
        """

        if start not in self.non_terminals:
            raise ValueError("El símbolo inicial debe ser un no terminal")
        if (not input_string.endswith("$") or input_string.count("$") != 1
                or any(s not in self.terminals for s in input_string)):
            raise SyntaxError("Entrada inválida: se requiere un único $ al final")

        root = ParseTree(start)
        stack = [("$", None), (start, root)]
        position = 0
        while stack:
            symbol, node = stack.pop()
            if position >= len(input_string):
                raise SyntaxError("Fin de entrada inesperado")
            lookahead = input_string[position]
            if symbol in self.non_terminals:
                rhs = self.cells[symbol][lookahead]
                if rhs is None:
                    raise SyntaxError(f"Sin producción para ({symbol}, {lookahead})")
                children = [ParseTree(s) for s in rhs] if rhs else [ParseTree("")]
                node.add_children(children)
                if rhs:
                    stack.extend((child.root, child) for child in reversed(children))
            elif symbol == lookahead:
                position += 1
            else:
                raise SyntaxError(f"Se esperaba {symbol}, encontrado {lookahead}")
        if position != len(input_string):
            raise SyntaxError("Queda entrada sin consumir")
        return root
    
    
class ParseTree():
    """
    Parse Tree.

    Args:
        root: root node of the tree.
        children: list of children, which are also ParseTree objects.
    """
    def __init__(self, root: str, children: Optional[Collection[ParseTree]] = None) -> None:
        self.root = root
        self.children = list(children) if children is not None else []

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}({self.root!r}: {self.children})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, type(self)):
            return NotImplemented
        return (
            self.root == other.root
            and len(self.children) == len(other.children)
            and all([x.__eq__(y) for x, y in zip(self.children, other.children)])
        )

    def add_children(self, children: Collection[ParseTree]) -> None:
        self.children = list(children) if children is not None else []
