
import streamlit as st
from utils.carrega_dados import carregar_dados

st.set_page_config(
    page_title="Dashboard Econômico",
    page_icon="📊",
    layout="wide"
)

df = carregar_dados()

st.title("📊 Dashboard Econômico Mundial")

st.caption("Autor: Daniel Scheffel de Oliveira | Trabalho individual")

st.markdown("""
Bem-vindo ao Dashboard Econômico Mundial!

Este projeto apresenta uma análise de indicadores econômicos
de seis países entre os anos de 2000 e 2024.

Por meio de gráficos e filtros interativos, é possível
explorar tendências, comparar países e observar mudanças
na economia mundial ao longo do tempo.
""")

st.divider()

st.subheader("Sobre o projeto")

st.write("""
O objetivo deste dashboard é analisar o comportamento de
diferentes indicadores econômicos, identificando diferenças
e tendências entre Argentina, Brasil, China, Alemanha,
Japão e Estados Unidos.
""")

st.subheader("Indicadores analisados")

st.write("""
- Produto Interno Bruto (PIB)
- PIB per capita
- Renda Nacional Bruta (RNB) per capita
- Inflação
- Exportações
- Comércio internacional
- Investimento estrangeiro direto
- Desemprego
""")

st.divider()

st.subheader("Resumo do conjunto de dados")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Países", df["Pais"].nunique())

with col2:
    st.metric("Indicadores", df["Indicador"].nunique())

with col3:
    st.metric("Registros", len(df))

with col4:
    st.metric(
        "Período analisado",
        f'{df["Ano"].min()} – {df["Ano"].max()}'
    )

st.divider()

st.subheader("Prévia do conjunto de dados")

st.dataframe(
    df.head(10),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Observação: o conjunto de dados possui 18 valores ausentes "
    "na coluna Valor, relacionados ao indicador de inflação. "
    "Esses registros foram preservados, sem preenchimento artificial."
)

st.caption(
    "Fonte: World Bank — World Development Indicators (WDI). "
    "Disponível em: https://data.worldbank.org/"
)