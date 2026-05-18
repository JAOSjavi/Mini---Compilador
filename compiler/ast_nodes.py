from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Union


# ─── Declaraciones de dispositivos ──────────────────────────
@dataclass
class DeviceDecl:
    kind: str            # 'luz' | 'sensor'
    name: str
    initial_value: str | None = None   # solo sensores: valor inicial asignado


# ─── Condiciones ────────────────────────────────────────────
@dataclass
class SimpleCondition:
    sensor: str
    comparator: str
    value: str      # raw text from grammar (preserves int/float repr)


@dataclass
class AndCondition:
    left: Condition
    right: Condition


@dataclass
class OrCondition:
    left: Condition
    right: Condition


Condition = Union[SimpleCondition, AndCondition, OrCondition]


# ─── Acciones ───────────────────────────────────────────────
@dataclass
class DeviceAction:
    action: str     # 'encender' | 'apagar'
    target: str


@dataclass
class WaitAction:
    seconds: str    # raw text, e.g. "5" or "2.5"


@dataclass
class AdjustAction:
    target: str
    percentage: str     # raw text, e.g. "75"


@dataclass
class PrintAction:
    message: str        # string literal including quotes, e.g. '"hola"'


Action = Union[DeviceAction, WaitAction, AdjustAction, PrintAction]


# ─── Regla y Programa ───────────────────────────────────────
@dataclass
class Rule:
    condition: Condition
    actions: List[Action] = field(default_factory=list)


@dataclass
class Program:
    statements: List[Union[DeviceDecl, Rule]] = field(default_factory=list)
