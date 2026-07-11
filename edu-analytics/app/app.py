from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st


RAIZ_PROJETO = Path(__file__).resolve().parents[1]

if str(RAIZ_PROJETO) not in sys.path:
    sys.path.insert(0, str(RAIZ_PROJETO))

from src.analysis import (
    calcular_indicadores,
    identificar_estudantes_em_atencao,
)


def carregar_arquivo(arquivo) -> pd.DataFrame:
    """Carrega arquivos CSV ou Excel."""

    nome_arquivo = arquivo.name.lower()

    if nome_arquivo.endswith(".csv"):
        return pd.read_csv(arquivo)

    if nome_arquivo.endswith(".xlsx"):
        return pd.read_excel(arquivo)

    raise ValueError("Formato de arquivo não suportado.")


st.set_page_config(
    page_title="EduAnalytics",
    page_icon="📊",
    layout="wide",
)

st.title("📊 EduAnalytics")

st.write(
    "Aplicação para análise de notas e frequência escolar."
)

st.sidebar.header("Configurações")

nota_minima = st.sidebar.number_input(
    "Nota mínima para aprovação",
    min_value=0.0,
    max_value=10.0,
    value=6.0,
    step=0.5,
)

frequencia_minima = st.sidebar.number_input(
    "Frequência mínima (%)",
    min_value=0.0,
    max_value=100.0,
    value=75.0,
    step=1.0,
)

arquivo = st.file_uploader(
    "Selecione uma planilha CSV ou Excel",
    type=["csv", "xlsx"],
)

if arquivo is not None:
    try:
        dados = carregar_arquivo(arquivo)

        indicadores = calcular_indicadores(dados)

        estudantes_atencao = identificar_estudantes_em_atencao(
            dados,
            nota_minima=nota_minima,
            frequencia_minima=frequencia_minima,
        )

        st.subheader("Indicadores gerais")

        coluna1, coluna2, coluna3, coluna4 = st.columns(4)

        coluna1.metric(
            "Estudantes",
            indicadores["quantidade_estudantes"],
        )

        coluna2.metric(
            "Média",
            f'{indicadores["media_notas"]:.2f}',
        )

        coluna3.metric(
            "Frequência média",
            f'{indicadores["frequencia_media"]:.1f}%',
        )

        coluna4.metric(
            "Taxa de aprovação",
            f'{indicadores["taxa_aprovacao"]:.1f}%',
        )

        st.subheader("Distribuição das notas")

        st.bar_chart(
            dados.set_index("estudante")["nota"]
        )

        st.subheader("Dados importados")

        st.dataframe(
            dados,
            use_container_width=True,
        )

        st.subheader(
            "Estudantes em situação de atenção"
        )

        if estudantes_atencao.empty:
            st.success(
                "Nenhum estudante foi identificado."
            )
        else:
            st.dataframe(
                estudantes_atencao,
                use_container_width=True,
            )

    except (
        ValueError,
        KeyError,
        pd.errors.ParserError,
    ) as erro:
        st.error(
            f"Não foi possível analisar o arquivo: {erro}"
        )

else:
    st.info(
        "Envie um arquivo com as colunas: "
        "`estudante`, `nota` e `frequencia`."
    )
