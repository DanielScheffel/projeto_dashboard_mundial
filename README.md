
# 📊 Dashboard Econômico Mundial

## Sobre o projeto

O Dashboard Econômico Mundial é um projeto desenvolvido em Python com Streamlit, com o objetivo de analisar e comparar indicadores econômicos de seis países entre os anos de 2000 e 2024.

A aplicação apresenta visualizações interativas que permitem explorar tendências econômicas e comparar o comportamento dos indicadores ao longo do período analisado.

## Identificação do Projeto

- **Autor:** Daniel Scheffel de Oliveira
- **Modalidade:** Trabalho individual
- **Tema:** Análise de dados econômicos mundiais
- **Objetivo:** Analisar e comparar indicadores econômicos de seis países entre 2000 e 2024.
- **Fonte dos dados:** World Bank — World Development Indicators (WDI).
- **Site:** https://data.worldbank.org/
- **Dashboard publicado:** https://projetodashboardmundial-gk2u55z4zwfquu6e4kygbj.streamlit.app/

## 🌎 Países analisados

- Argentina
- Brasil
- China
- Alemanha
- Japão
- Estados Unidos

## 📈 Indicadores analisados

O conjunto de dados contempla oito indicadores econômicos:

- Produto Interno Bruto (PIB)
- PIB per capita
- Renda Nacional Bruta (RNB) per capita
- Inflação
- Exportações
- Comércio internacional
- Investimento estrangeiro direto
- Desemprego

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- Streamlit
- Plotly

## 📁 Estrutura do projeto

```text
projeto_dashboard/
│
├── dataset/
│   └── dados_economicos_2000_2024.csv
│
├── pages/
│   ├── 02_Visao_Geral.py
│   ├── 03_Analise_PIB.py
│   ├── 04_Analise_Comercio.py
│   ├── 05_Analise_Inflacao.py
│   ├── 06_Mercado_Trabalho.py
│   └── 07_Investimento_Estrangeiro.py
│
├── utils/
│   └── carrega_dados.py
│
├── 01_Inicial.py
├── requirements.txt
└── README.md
```

## 🔍 Tratamento dos dados

O conjunto de dados possui 1.200 registros e cinco colunas.

Durante a análise exploratória, foram realizadas verificações de:

- Valores ausentes;
- Registros duplicados;
- Tipos de dados;
- Consistência das informações.

Foram identificados 18 valores ausentes na coluna `Valor`, relacionados ao indicador de inflação. Esses registros foram preservados, sem preenchimento artificial.

Também não foram encontrados registros duplicados.

## 📊 Funcionalidades

- Visualização de indicadores econômicos;
- Comparação entre diferentes países;
- Análise da evolução dos indicadores ao longo dos anos;
- Filtros interativos por país e período;
- Gráficos interativos desenvolvidos com Plotly;
- Apresentação dos dados utilizados nas análises.

## ⚙️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/DanielScheffel/projeto_dashboard_mundial.git
```

### 2. Entrar na pasta do projeto

```bash
cd projeto_dashboard_mundial
```

### 3. Criar um ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

No Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 6. Executar o dashboard

```bash
streamlit run 01_Inicial.py
```

Após executar o comando, o Streamlit disponibilizará o endereço local para acessar a aplicação pelo navegador.

## 🎯 Objetivo acadêmico

Este projeto foi desenvolvido com a finalidade de aplicar conhecimentos de análise e tratamento de dados, programação em Python e construção de visualizações interativas.

A proposta também busca transformar dados econômicos em informações visuais que facilitem a compreensão e a comparação entre diferentes países.

---

**Projeto: Dashboard Econômico Mundial**