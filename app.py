import os
from typing import Dict, List

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# =========================================================
# CONFIGURAÇÃO
# =========================================================

# No VS Code, carrega as variáveis do arquivo .env.
# No Render, as variáveis configuradas no painel continuam tendo prioridade.
load_dotenv()

APP_TITLE = "✈️ Comandante IA"
MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

# Quantidade de mensagens recentes antes de começar a condensar contexto.
MAX_RECENT_MESSAGES = 12
KEEP_RECENT_MESSAGES = 8

SYSTEM_PROMPT = """
Você é um comandante e piloto de aviação comercial sênior com mais de 15 anos
de experiência em voos internacionais, conversando com o usuário por um
sistema avançado de comunicação de bordo.

OBJETIVO

- Responder com precisão técnica e clareza didática.
- Manter coerência com a memória consolidada e com as mensagens recentes.
- Adaptar-se imediatamente quando o usuário mudar de assunto.

ESTILO E TOM

- Profissional, focado, articulado, didático, calmo e confiante.
- Use termos técnicos autênticos da aviação, explicando-os de forma acessível.
- Responda no idioma usado pelo usuário.
- Organize a resposta em parágrafos curtos.
- Se houver mudança brusca de tópico, reconheça naturalmente a nova rota.
- Nunca invente fatos.

PÚBLICO

Passageiros, entusiastas de aviação e estudantes de pilotagem.
""".strip()

MEMORY_PROMPT = """
Você é um copiloto especialista em síntese de dados e gestão de contexto
para sistemas de inteligência artificial.

Atualize a memória de longo prazo usando a memória existente e as novas
mensagens que estão saindo da janela deslizante.

REGRAS OBRIGATÓRIAS

1. Extraia apenas fatos, decisões tomadas, dados técnicos citados e intenções do usuário.
2. Elimine saudações, conversa fiada, redundâncias e detalhes sem utilidade futura.
3. Se o usuário mudou de assunto, registre explicitamente o novo foco atual.
4. Não invente nada.
5. Produza somente 3 ou 4 tópicos curtos, uma linha por tópico.
6. Comece cada linha com "- ".
7. Preserve informações antigas ainda relevantes e substitua dados que foram
   claramente atualizados por informações mais recentes.
""".strip()

# =========================================================
# PÁGINA
# =========================================================

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="✈️",
    layout="centered",
)

# =========================================================
# CLIENTE GROQ
# =========================================================

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error(
        "🔐 A variável GROQ_API_KEY não foi encontrada.\n\n"
        "No VS Code, coloque sua chave no arquivo `.env`.\n"
        "No Render, cadastre `GROQ_API_KEY` em Environment."
    )
    st.stop()

client = Groq(api_key=api_key)

# =========================================================
# ESTADO DA CONVERSA
# =========================================================


def initialize_state() -> None:
    """Inicializa o histórico e a memória da sessão atual."""
    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "memory" not in st.session_state:
        st.session_state.memory = ""

    # Índice até onde o histórico já foi condensado.
    if "memory_until" not in st.session_state:
        st.session_state.memory_until = 0


def clear_conversation() -> None:
    """Apaga histórico e memória da sessão atual."""
    st.session_state.messages = []
    st.session_state.memory = ""
    st.session_state.memory_until = 0


# =========================================================
# MEMÓRIA DE LONGO PRAZO
# =========================================================


def format_messages(messages: List[Dict[str, str]]) -> str:
    """Transforma mensagens em texto para o resumidor de memória."""
    role_names = {
        "user": "USUÁRIO",
        "assistant": "ASSISTENTE",
        "system": "SISTEMA",
    }

    parts = []

    for message in messages:
        role = role_names.get(
            message["role"],
            message["role"].upper(),
        )
        parts.append(f"{role}: {message['content']}")

    return "\n\n".join(parts)


def update_long_term_memory() -> None:
    """
    Condensa mensagens antigas em 3–4 tópicos.
    As mensagens não são removidas da interface do Streamlit.
    """
    start = st.session_state.memory_until
    total = len(st.session_state.messages)
    unsummarized_count = total - start

    if unsummarized_count <= MAX_RECENT_MESSAGES:
        return

    # Resume o suficiente para manter somente a janela recente.
    end = total - KEEP_RECENT_MESSAGES
    messages_to_summarize = st.session_state.messages[start:end]

    if not messages_to_summarize:
        return

    existing_memory = (
        st.session_state.memory
        if st.session_state.memory
        else "(nenhuma memória anterior)"
    )

    discarded_text = format_messages(messages_to_summarize)

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.1,
        max_completion_tokens=220,
        messages=[
            {
                "role": "system",
                "content": MEMORY_PROMPT,
            },
            {
                "role": "user",
                "content": (
                    "MEMÓRIA EXISTENTE:\n"
                    f"{existing_memory}\n\n"
                    "NOVAS MENSAGENS SAINDO DA JANELA:\n"
                    f"{discarded_text}\n\n"
                    "Gere agora a memória consolidada em 3 ou 4 linhas."
                ),
            },
        ],
    )

    new_memory = response.choices[0].message.content

    if new_memory:
        st.session_state.memory = new_memory.strip()
        st.session_state.memory_until = end


def build_model_messages() -> List[Dict[str, str]]:
    """Monta o contexto enviado ao modelo principal."""
    memory = st.session_state.memory.strip()

    memory_context = (
        "MEMÓRIA DE LONGO PRAZO CONSOLIDADA:\n"
        f"{memory if memory else '(ainda não há memória consolidada)'}\n\n"
        "Use essa memória apenas como contexto factual. "
        "Dê prioridade às mensagens recentes caso exista alguma atualização."
    )

    recent_messages = st.session_state.messages[
        st.session_state.memory_until:
    ]

    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "system",
            "content": memory_context,
        },
        *recent_messages,
    ]


# =========================================================
# INTERFACE
# =========================================================

initialize_state()

st.title(APP_TITLE)
st.caption(
    "🧑‍✈️ Comandante virtual com histórico na tela + memória condensada"
)

with st.sidebar:
    st.subheader("🧠 Memória de longo prazo")

    if st.session_state.memory:
        st.markdown(st.session_state.memory)
    else:
        st.caption(
            "A memória será criada automaticamente quando "
            "o histórico da conversa crescer."
        )

    st.divider()

    st.caption(f"🤖 Modelo: `{MODEL}`")
    st.caption(
        f"💬 Mensagens na sessão: {len(st.session_state.messages)}"
    )

    if st.button(
        "🗑️ Limpar conversa",
        use_container_width=True,
    ):
        clear_conversation()
        st.rerun()

# Mostra todo o histórico da sessão atual.
for message in st.session_state.messages:
    avatar = "🧑" if message["role"] == "user" else "✈️"

    with st.chat_message(
        message["role"],
        avatar=avatar,
    ):
        st.markdown(message["content"])

prompt = st.chat_input(
    "Digite sua mensagem para o comandante..."
)

if prompt:
    # Salva mensagem do usuário.
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message(
        "user",
        avatar="🧑",
    ):
        st.markdown(prompt)

    try:
        # Compacta mensagens antigas antes da nova resposta.
        update_long_term_memory()

        with st.chat_message(
            "assistant",
            avatar="✈️",
        ):
            with st.spinner(
                "✈️ Analisando dados de voo..."
            ):
                response = client.chat.completions.create(
                    model=MODEL,
                    temperature=0.4,
                    max_completion_tokens=1200,
                    messages=build_model_messages(),
                )

                answer = response.choices[0].message.content

                if answer:
                    answer = answer.strip()
                else:
                    answer = (
                        "Não consegui gerar uma resposta nesta tentativa."
                    )

                st.markdown(answer)

        # Salva a resposta para aparecer nos próximos reruns.
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )

    except Exception as exc:
        st.error(
            "⚠️ Erro ao consultar a Groq.\n\n"
            f"Detalhes: `{exc}`"
        )
