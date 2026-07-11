import pandas as pd

from src.analysis import (
    calcular_indicadores,
    identificar_estudantes_em_atencao,
)


def criar_dados_exemplo() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "estudante": ["A", "B", "C"],
            "nota": [8.0, 5.0, 7.0],
            "frequencia": [90.0, 70.0, 80.0],
        }
    )


def test_calcular_indicadores() -> None:
    dados = criar_dados_exemplo()

    indicadores = calcular_indicadores(dados)

    assert indicadores["quantidade_estudantes"] == 3
    assert indicadores["media_notas"] == 20 / 3
    assert indicadores["taxa_aprovacao"] == 200 / 3


def test_identificar_estudantes_em_atencao() -> None:
    dados = criar_dados_exemplo()

    resultado = identificar_estudantes_em_atencao(
        dados
    )

    assert len(resultado) == 1
    assert resultado.iloc[0]["estudante"] == "B"
