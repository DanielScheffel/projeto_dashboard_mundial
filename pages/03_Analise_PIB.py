
import streamlit as st
import plotly.express as px

from utils.carrega_dados import carregar_dados

# Configuração da página
st.set_page_config(
    page_title="Análise do PIB",
    page_icon="💰",
    layout="wide"
)

# Carregar dados
df = carregar_dados()

# Título
st.title("💰 Análise do Produto Interno Bruto (PIB)")

st.markdown("""
Nesta página, analisamos a evolução do Produto Interno Bruto
dos países selecionados entre 2000 e 2024.
""")

st.divider()

# Identificar o indicador de PIB
opcoes_pib = df[
    df["Indicador"].str.contains("PIB|GDP", case=False, na=False)
]["Indicador"].unique()

if len(opcoes_pib) == 0:
    st.warning("Não foi encontrado um indicador de PIB no conjunto de dados.")
    st.stop()

indicador_pib = st.selectbox(
    "Selecione o indicador de PIB:",
    options=sorted(opcoes_pib)
)

# Filtros
col1, col2 = st.columns(2)

with col1:
    paises = st.multiselect(
        "Selecione os países:",
        options=sorted(df["Pais"].unique()),
        default=sorted(df["Pais"].unique())
    )

with col2:
    anos = sorted(df["Ano"].dropna().unique())

    periodo = st.slider(
        "Selecione o período:",
        min_value=int(min(anos)),
        max_value=int(max(anos)),
        value=(int(min(anos)), int(max(anos)))
    )

# Filtrar os dados
df_pib = df[
    (df["Indicador"] == indicador_pib) &
    (df["Pais"].isin(paises)) &
    (df["Ano"] >= periodo[0]) &
    (df["Ano"] <= periodo[1])
].copy()

st.divider()


# Gráfico interativo
st.subheader("Comparação do PIB entre os países")

if not df_pib.empty:

    grafico = px.bar(
        df_pib,
        x="Ano",
        y="Valor",
        color="Pais",
        barmode="group",
        title=f"Comparação de {indicador_pib} por país",
        labels={
            "Ano": "Ano",
            "Valor": "Valor do PIB",
            "Pais": "País"
        },
        hover_data={
            "Ano": True,
            "Pais": True,
            "Valor": ":,.2f"
        }
    )

    grafico.update_layout(
        template="plotly_white",
        legend_title="Países",
        xaxis_title="Ano",
        yaxis_title="Valor do PIB",
        hovermode="closest"
    )

    st.plotly_chart(
        grafico,
        use_container_width=True
    )

else:
    st.warning("Não existem dados para os filtros selecionados.")

st.markdown("""
### 💡 Interpretação dos resultados

O PIB permite comparar o tamanho das economias dos países
ao longo do período analisado. As diferenças entre os valores
e as variações ao longo dos anos ajudam a identificar o
crescimento ou a retração da atividade econômica.

É importante considerar que o PIB total representa o tamanho
da economia, não necessariamente o nível de renda da população.
""")

# Tabela
st.subheader("Dados utilizados na análise")

st.dataframe(
    df_pib,
    use_container_width=True,
    hide_index=True
)
