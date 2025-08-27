import streamlit as st
import pandas as pd
import json
import os

# Define o caminho para o novo arquivo de dados
DATA_FILE = "observacoes_clientes.json"

def carregar_dados():
    """Carrega as observações do arquivo JSON."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            content = f.read()
            if not content: return []
            return json.loads(content)
        except json.JSONDecodeError:
            return []

st.set_page_config(page_title="Área do Administrador", page_icon="⚙️")
st.title("🔑 Painel do Administrador")

SENHA_ADMIN = "admin123"
password = st.text_input("Digite a senha para acessar:", type="password")

if password == SENHA_ADMIN:
    st.success("Acesso liberado!")
    st.header("Observações dos Clientes")

    observacoes = carregar_dados()

    if not observacoes:
        st.info("Nenhuma observação foi enviada até o momento.")
    else:
        df = pd.DataFrame(observacoes)

        # Garante que as novas colunas existam, preenchendo com False se ausentes
        for col in ['segmentar', 'nao_segmentar', 'teste_ab']:
            if col not in df.columns:
                df[col] = False
        df[['segmentar', 'nao_segmentar', 'teste_ab']] = df[['segmentar', 'nao_segmentar', 'teste_ab']].fillna(False)

        # Define a ordem e renomeia as colunas para exibição
        df_display = df[[
            "timestamp", 
            "palavra_chave", 
            "nova_observacao",
            "segmentar",
            "nao_segmentar",
            "teste_ab",
            "campanha", 
            "grupo_anuncio",
            "id_item"
        ]].rename(columns={
            "timestamp": "Data e Hora",
            "palavra_chave": "Palavra-Chave",
            "nova_observacao": "Observação do Cliente",
            "campanha": "Campanha",
            "grupo_anuncio": "Grupo de Anúncio",
            "id_item": "ID do Item",
            "segmentar": "Segmentar?",
            "nao_segmentar": "Não Segmentar?",
            "teste_ab": "Teste A/B?"
        })

        st.dataframe(df_display, use_container_width=True)

        st.header("Visualização Detalhada")
        # Itera em ordem reversa para mostrar os mais recentes primeiro
        for index, row in df.iloc[::-1].iterrows():
            with st.expander(f"**{row['timestamp']}** - {row['palavra_chave']}"):
                st.markdown(f"**Observação do Cliente:**")
                st.info(row['nova_observacao'])
                st.markdown("---")
                st.markdown(f"**Ações Solicitadas:**")
                st.markdown(f"- **Segmentar:** {'Sim' if row.get('segmentar', False) else 'Não'}")
                st.markdown(f"- **Não Segmentar:** {'Sim' if row.get('nao_segmentar', False) else 'Não'}")
                st.markdown(f"- **Teste A/B:** {'Sim' if row.get('teste_ab', False) else 'Não'}")
                st.markdown("---")
                st.markdown(f"**Campanha:** `{row['campanha']}`")
                st.markdown(f"**Grupo de Anúncio:** `{row['grupo_anuncio']}`")
                st.markdown(f"**ID do Item:** `{row['id_item']}`")

elif password:
    st.error("Senha incorreta. Tente novamente.")