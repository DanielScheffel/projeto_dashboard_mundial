
import streamlit as st
import plotly.express as px

from utils.carrega_dados import carregar_dados

# Configuração da página
st.set_page_config(
    page_title="Análise da Inflação",
    page_icon="📉",
    layout="wide"
)

# Carregar dados
df = carregar_dados()

# Título
st.title("📉 Análise da Inflação")

st.markdown("""
Nesta página, analisamos a evolução da inflação nos países
selecionados entre os anos de 2000 e 2024.
""")

st.divider()

# Identificar o indicador de inflação
indicadores_inflacao = df[
    df["Indicador"].str.contains(
        "inflation|inflação|inflacao",
        case=False,
        na=False
    )
]["Indicador"].unique()

if len(indicadores_inflacao) == 0:
    st.warning("Não foi encontrado um indicador de inflação.")
    st.stop()

# Utilizar automaticamente o indicador de inflação
indicador = indicadores_inflacao[0]

# Filtros
col1, col2 = st.columns(2)

with col1:
    paises = st.multiselect(
        "Selecione os países:",
        options=sorted(df["Pais"].unique()),
        default=sorted(df["Pais"].unique())
    )

with col2:
    anos = sorted(
        df[df["Indicador"] == indicador]["Ano"].dropna().unique()
    )

    periodo = st.slider(
        "Selecione o período:",
        min_value=int(min(anos)),
        max_value=int(max(anos)),
        value=(int(min(anos)), int(max(anos)))
    )

# Filtrar dados
df_inflacao = df[
    (df["Indicador"] == indicador) &
    (df["Pais"].isin(paises)) &
    (df["Ano"] >= periodo[0]) &
    (df["Ano"] <= periodo[1])
].copy()

st.divider()

# Gráfico de área
st.subheader("Evolução da inflação")

if not df_inflacao.empty:

    grafico = px.area(
        df_inflacao,
        x="Ano",
        y="Valor",
        color="Pais",
        title="Evolução da inflação por país",
        labels={
            "Ano": "Ano",
            "Valor": "Inflação",
            "Pais": "País"
        }
    )

    grafico.update_layout(
        template="plotly_white",
        hovermode="x unified",
        xaxis_title="Ano",
        yaxis_title="Valor da inflação"
    )

    st.plotly_chart(
        grafico,
        use_container_width=True
    )

else:
    st.warning("Não existem dados para os filtros selecionados.")

st.markdown("""
### 💡 Interpretação dos resultados

A inflação representa a variação dos preços ao longo do tempo.
O gráfico permite comparar o comportamento desse indicador
entre os países e identificar períodos de maior ou menor
pressão inflacionária.

As diferenças observadas mostram que cada economia apresentou
um comportamento próprio. Os valores ausentes da Argentina
nos primeiros anos devem ser considerados na interpretação,
pois não representam inflação igual a zero.
""")

# Tabela
st.subheader("Dados utilizados na análise")

st.dataframe(
    df_inflacao,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Valores ausentes são mantidos como ausentes, sem preenchimento artificial."
)