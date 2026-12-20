import pandas as pd
import streamlit as st

# 1. Preparação dos dados
df = pd.read_csv("vendas.csv")
df["data"] = pd.to_datetime(df["data"])
df["faturamento"] = df["quantidade"] * df["preco_unitario"]


# 2. Funções que retornam métricas (que o LLM vai chamar depois!)
def obter_faturamento_total() -> float:
    """Retorna o faturamento total somando todas as vendas."""
    return float(df["faturamento"].sum())


def produtos_mais_vendidos(top_n: int = 3) -> pd.DataFrame:
    """Retorna os produtos mais vendidos por quantidade."""
    return (
        df.groupby("produto")["quantidade"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
        .reset_index()
    )


def vendas_por_regiao() -> pd.DataFrame:
    """Retorna o faturamento total agrupado por região."""
    return (
        df.groupby("regiao")["faturamento"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )


# 3. Interface com Streamlit
st.set_page_config(page_title="Assistente de Vendas", page_icon="📊")
st.title("📊 Assistente Inteligente de Vendas")
st.write("Visualização inicial dos dados e métricas do projeto:")

col1, col2 = st.columns(2)
col1.metric("Faturamento Total", f"R$ {obter_faturamento_total():,.2f}")
col2.metric("Total de Registros", len(df))

st.subheader("Base de Vendas")
st.dataframe(df, use_container_width=True)

st.subheader("Produtos Mais Vendidos")
st.dataframe(produtos_mais_vendidos(), use_container_width=True)

st.subheader("Faturamento por Região")
st.dataframe(vendas_por_regiao(), use_container_width=True)
