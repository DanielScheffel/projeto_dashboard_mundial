
import streamlit as st
import plotly.express as px

from utils.carrega_dados import carregar_dados

st.set_page_config(
    page_title="Investimento Estrangeiro",
    page_icon="💰",
    layout="wide"
)

df = carregar_dados()

st.title("💰 Investimento Estrangeiro Direto")

st.markdown("""
Nesta página, analisamos a evolução do investimento
estrangeiro direto nos seis países estudados.
""")

st.divider()

# Filtrar o indicador
df_investimento = df[
    df["Indicador"].str.contains(
        "investimento estrangeiro direto",
        case=False,
        na=False
    )
].copy()

df_filtrado = df_investimento.copy()

if not df_investimento.empty:

    col1, col2 = st.columns(2)

    with col1:
        paises = st.multiselect(
            "Selecione os países:",
            options=sorted(df_investimento["Pais"].unique()),
            default=sorted(df_investimento["Pais"].unique())
        )

    with col2:
        anos = sorted(df_investimento["Ano"].unique())

        periodo = st.slider(
            "Selecione o período:",
            min_value=int(min(anos)),
            max_value=int(max(anos)),
            value=(int(min(anos)), int(max(anos)))
        )

    # Aplicar filtros
    df_filtrado = df_investimento[
        (df_investimento["Pais"].isin(paises)) &
        (df_investimento["Ano"].between(periodo[0], periodo[1]))
    ]

    st.divider()

    
st.subheader("Comparação do investimento por país")

if not df_filtrado.empty:

    ano_selecionado = st.select_slider(
        "Escolha o ano para comparação:",
        options=sorted(df_filtrado["Ano"].unique())
    )

    df_ano = df_filtrado[
        df_filtrado["Ano"] == ano_selecionado
    ]

    grafico = px.bar(
        df_ano,
        x="Pais",
        y="Valor",
        color="Pais",
        title=f"Investimento estrangeiro direto em {ano_selecionado}",
        labels={
            "Pais": "País",
            "Valor": "Valor do investimento"
        }
    )

    grafico.update_layout(
        template="plotly_white",
        showlegend=False,
        xaxis_title="Países",
        yaxis_title="Valor do investimento"
    )

    st.plotly_chart(
        grafico,
        use_container_width=True
    )

    st.subheader("Dados utilizados na análise")

    st.dataframe(
        df_ano,
        use_container_width=True,
        hide_index=True
    )

else:
    st.warning("Não existem dados para os filtros selecionados.")

st.markdown("""
### 💡 Interpretação dos resultados

O investimento estrangeiro direto permite observar a entrada
de recursos externos nas economias analisadas.

A comparação entre os países ajuda a identificar diferenças
na atração de investimentos internacionais. Os resultados
podem apresentar oscilações e valores negativos, que também
devem ser considerados na análise.
""")