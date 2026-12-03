
import pandas as pd
import streamlit as st
from pathlib import Path


@st.cache_data
def carregar_dados():

    caminho_arquivo = (
        Path(__file__).resolve().parent.parent
        / "dataset"
        / "dados_economicos_2000_2024.csv"
    )

    dados = pd.read_csv(caminho_arquivo)

    # Remover espaços extras dos nomes das colunas
    dados.columns = dados.columns.str.strip()

    # Garantir os tipos numéricos
    dados["Ano"] = pd.to_numeric(
        dados["Ano"],
        errors="coerce"
    )

    dados["Valor"] = pd.to_numeric(
        dados["Valor"],
        errors="coerce"
    )

    # Remover registros duplicados
    dados = dados.drop_duplicates()

    return dados
