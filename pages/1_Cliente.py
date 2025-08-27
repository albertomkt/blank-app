import streamlit as st
import json
from datetime import datetime
import os
import requests # Importa a biblioteca para requisições HTTP

# Define o caminho para o arquivo de dados onde as novas observações serão salvas
DATA_FILE = "observacoes_clientes.json"
API_URL = "https://n8n.albertosilva.com.br/webhook/7882540e-7fd5-4d37-99c8-27d4c11b6eb0"

# Função para buscar os dados da API
@st.cache_data(ttl=600) # Adiciona cache para não sobrecarregar a API
def buscar_palavras_chave():
    """Busca os dados da API n8n."""
    try:
        response = requests.get(API_URL)
        response.raise_for_status()  # Lança um erro para status HTTP ruins (4xx ou 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Erro ao buscar dados da API: {e}")
        return []

def carregar_dados_salvos():
    """Carrega as observações salvas pelos clientes."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r+", encoding="utf-8") as f:
        f.seek(0)
        try:
            content = f.read()
            if not content: return []
            return json.loads(content)
        except json.JSONDecodeError:
            return []

def salvar_nova_observacao(dados):
    """Salva a nova observação no arquivo JSON."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

st.set_page_config(page_title="Área do Cliente", page_icon="👤")
st.title("📝 Adicionar Nova Observação")

# Busca os dados da API
keywords_data = buscar_palavras_chave()

if not keywords_data:
    st.warning("Não foi possível carregar as palavras-chave. Tente novamente mais tarde.")
else:
    # Cria um dicionário para mapear a "Palavra Chave" ao objeto completo
    keywords_map = {item["Palavra Chave"]: item for item in keywords_data}
    
    st.write("Selecione uma palavra-chave para ver os detalhes e adicionar sua observação.")

    # Selectbox com as palavras-chave (FORA DO FORMULÁRIO)
    palavra_chave_selecionada = st.selectbox(
        "Selecione a Palavra-Chave:",
        options=keywords_map.keys(),
        index=None,
        placeholder="Escolha uma opção..."
    )

    # Se uma palavra-chave for selecionada, mostra os detalhes imediatamente
    if palavra_chave_selecionada:
        item_selecionado = keywords_map[palavra_chave_selecionada]
        with st.container(border=True):
            st.write(f"**ID:** {item_selecionado['id']}")
            st.write(f"**Nome da Campanha:** {item_selecionado['Nome da Campanha']}")
            st.write(f"**Grupo de Anúncio:** {item_selecionado['Grupo de Anuncio']}")
            st.write(f"**Observações Originais:** {item_selecionado['Observacoes'] or 'N/A'}")

        # O formulário agora só contém os campos de envio
        with st.form("observation_form"):
            st.write("**Adicione sua observação abaixo:**")
            observacao_texto = st.text_area(
                "Observação:",
                height=150,
                placeholder="Digite aqui...",
                label_visibility="collapsed" # Oculta o rótulo para um visual mais limpo
            )

            st.write("**Opções de Ação:**")
            col1, col2, col3 = st.columns(3)
            with col1:
                segmentar = st.checkbox("Segmentar")
            with col2:
                nao_segmentar = st.checkbox("Não segmentar")
            with col3:
                teste_ab = st.checkbox("Teste A/B")

            submitted = st.form_submit_button("Enviar Observação")

            if submitted:
                if not observacao_texto:
                    st.warning("Por favor, adicione uma observação antes de enviar.")
                else:
                    item_final = keywords_map[palavra_chave_selecionada]
                    observacoes_salvas = carregar_dados_salvos()
                    
                    nova_observacao = {
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "id_item": item_final["id"],
                        "palavra_chave": item_final["Palavra Chave"],
                        "campanha": item_final["Nome da Campanha"],
                        "grupo_anuncio": item_final["Grupo de Anuncio"],
                        "nova_observacao": observacao_texto,
                        "segmentar": segmentar,
                        "nao_segmentar": nao_segmentar,
                        "teste_ab": teste_ab
                    }
                    
                    observacoes_salvas.append(nova_observacao)
                    salvar_nova_observacao(observacoes_salvas)
                    
                    st.success("✅ Sua observação foi enviada com sucesso!")
                    st.balloons()
