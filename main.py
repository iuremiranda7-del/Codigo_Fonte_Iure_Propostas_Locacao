"""Interface de console para gerar propostas discriminadas."""
import argparse

from cotacao import CATALOGO, CobrancaHoraria, CobrancaPorTurno, MontadorProposta


def formatar_reais(centavos: int) -> str:
    reais, fracao = divmod(centavos, 100)
    parte_inteira = f"{reais:,}".replace(",", ".")
    return f"R$ {parte_inteira},{fracao:02d}"


def main() -> None:
    regras = {"hora": CobrancaHoraria(), "turno": CobrancaPorTurno()}
    parser = argparse.ArgumentParser(description="Proposta de locação audiovisual")
    parser.add_argument("equipamento", choices=CATALOGO)
    parser.add_argument("regime", choices=regras)
    parser.add_argument("horas", type=int)
    parser.add_argument("--transporte", action="store_true")
    parser.add_argument("--operador", action="store_true")
    args = parser.parse_args()

    try:
        montador = MontadorProposta(CATALOGO[args.equipamento], args.horas, regras[args.regime])
    except ValueError as erro:
        parser.error(str(erro))
    if args.transporte:
        montador.incluir_transporte()
    if args.operador:
        montador.incluir_operador()

    proposta = montador.gerar()
    for linha in proposta.linhas:
        print(f"{linha.descricao}: {formatar_reais(linha.centavos)}")
    print(f"Total: {formatar_reais(proposta.total)}")


if __name__ == "__main__":
    main()
