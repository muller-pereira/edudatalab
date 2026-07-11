from __future__ import annotations

import pandas as pd


COLUNAS_OBRIGATORIAS = {
    "estudante",
    "nota",
    "frequencia",
}


def validar_dados(df: pd.DataFrame) -> None:
    """Verifica se o DataFrame possui as colunas necessárias."""

    colunas_ausentes = COLUNAS_OBRIGATORIAS.difference(df.columns)

    if colunas_ausentes:
        ausentes = ", ".join(sorted(colunas_ausentes))
        raise ValueError(
            f"Colunas obrigatórias ausentes: {ausentes}"
        )


def calcular_indicadores(
    df: pd.DataFrame,
) -> dict[str, float | int]:
    """Calcula indicadores educacionais básicos."""

    validar_dados(df)

    return {
        "quantidade_estudantes": int(len(df)),
        "media_notas": float(df["nota"].mean()),
        "mediana_notas": float(df["nota"].median()),
        "frequencia_media": float(
            df["frequencia"].mean()
        ),
        "taxa_aprovacao": float(
            (df["nota"] >= 6).mean() * 100
        ),
    }


def identificar_estudantes_em_atencao(
    df: pd.DataFrame,
    nota_minima: float = 6.0,
    frequencia_minima: float = 75.0,
) -> pd.DataFrame:
    """Identifica estudantes com nota ou frequência baixa."""

    validar_dados(df)

    filtro = (
        (df["nota"] < nota_minima)
        | (df["frequencia"] < frequencia_minima)
    )

    return df.loc[filtro].copy()
