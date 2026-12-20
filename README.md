
# Assistente Inteligente de Vendas 📊🤖

Aplicação web interativa desenvolvida em **Python** com **Streamlit** e **Pandas** para análise e visualização de métricas de vendas a partir de uma base de dados CSV (`vendas.csv`).

---

## 🎯 Objetivo do Projeto

Facilitar a consulta rápida e confiável de indicadores comerciais — como **faturamento total**, **produtos mais vendidos** e **desempenho por região** — estruturando funções Python claras e reutilizáveis, prontas para integração com LLMs (*Function Calling*).

---

## 🛠️ Tecnologias Utilizadas

- **Python**
- **Pandas:** leitura, tratamento de datas e cálculo de métricas
- **Streamlit:** criação da interface web interativa
- **VS Code:** ambiente de desenvolvimento local

---

## 📂 Estrutura do Repositório

- `app.py`: aplicação principal em Streamlit contendo a preparação dos dados, as funções de métricas e a interface visual.
- `vendas.csv`: base de dados de exemplo com registros de vendas (`data`, `produto`, `categoria`, `regiao`, `quantidade`, `preco_unitario`).
- `README.md`: documentação do projeto.

---

## 🚀 Como Executar Localmente

1. Clone este repositório ou baixe os arquivos para uma pasta no seu computador.
2. No terminal, dentro da pasta do projeto, instale as dependências:
   ```bash
   pip install pandas streamlit
