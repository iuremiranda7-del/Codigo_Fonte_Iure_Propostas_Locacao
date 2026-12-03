"""Montagem e precificação de propostas de locação audiovisual."""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Equipamento:
    nome: str
    preco_hora: int
    preco_turno: int


CATALOGO = {
    "projetor": Equipamento("Projetor", 2800, 13000),
    "caixa": Equipamento("Caixa de som", 2000, 9000),
}


class RegraCobranca(Protocol):
    def calcular(self, equipamento: Equipamento, horas: int) -> int: ...


class CobrancaHoraria:
    def calcular(self, equipamento: Equipamento, horas: int) -> int:
        return equipamento.preco_hora * horas


class CobrancaPorTurno:
    def calcular(self, equipamento: Equipamento, horas: int) -> int:
        blocos, restante = divmod(horas, 6)
        return (blocos + int(restante > 0)) * equipamento.preco_turno


@dataclass(frozen=True)
class LinhaPreco:
    descricao: str
    centavos: int


@dataclass(frozen=True)
class Proposta:
    linhas: tuple[LinhaPreco, ...]

    @property
    def total(self) -> int:
        return sum(linha.centavos for linha in self.linhas)


class MontadorProposta:
    def __init__(self, equipamento: Equipamento, horas: int, regra: RegraCobranca):
        if horas <= 0:
            raise ValueError("A duração deve ser de pelo menos 1 hora.")
        self._horas = horas
        self._linhas = {
            "locacao": LinhaPreco(equipamento.nome, regra.calcular(equipamento, horas))
        }

    def incluir_transporte(self) -> None:
        self._linhas["transporte"] = LinhaPreco("Transporte", 3500)

    def incluir_operador(self) -> None:
        self._linhas["operador"] = LinhaPreco("Operador", 2400 * self._horas)

    def gerar(self) -> Proposta:
        return Proposta(tuple(self._linhas.values()))
