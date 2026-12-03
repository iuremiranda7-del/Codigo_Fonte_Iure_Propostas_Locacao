# Locação audiovisual com proposta discriminada

Trabalho de Análise e Projeto de Sistemas I. Iure Miranda Peixoto, matrícula 2025010430.

Protótipo em Python 3.10+ com biblioteca padrão. Execute na raiz do projeto.

```sh
python main.py projetor turno 7 --transporte --operador
python main.py caixa hora 3
python -m unittest discover -s tests -v
```

A primeira proposta soma R$ 463,00 e a segunda soma R$ 60,00. Os preços são fictícios.

- `cotacao.py` contém catálogo, estratégias de cobrança (Strategy), montador e proposta (Builder).
- `main.py` recebe as opções e imprime as linhas e o total.
- `tests/test_cotacao.py` contém os testes.
- `diagramas/` contém os arquivos Graphviz dos diagramas. Graphviz é necessário apenas para renderizar os arquivos DOT.
