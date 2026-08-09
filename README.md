# ✈️ Comandante IA

Assistente conversacional desenvolvido em **Python + Streamlit**, utilizando a **Groq API** e um modelo de linguagem de grande porte para simular a experiência de conversar com um comandante de aviação comercial experiente.

O projeto foi criado para responder dúvidas sobre **aviação, operações aéreas, aeronaves, procedimentos e conceitos técnicos**, mantendo contexto durante conversas mais longas por meio de um sistema próprio de **memória condensada**.

---

## 🚀 Funcionalidades

* ✈️ Assistente especializado em aviação
* 🧑‍✈️ Persona de comandante de aviação comercial
* 💬 Interface conversacional com Streamlit
* 🧠 Memória de longo prazo condensada
* 🔄 Gerenciamento automático de contexto
* 🪟 Janela deslizante de mensagens recentes
* 📚 Explicações técnicas adaptadas ao usuário
* 🌎 Respostas no mesmo idioma utilizado pelo usuário
* 🔐 Uso seguro de variáveis de ambiente
* 🗑️ Opção para limpar conversa e memória
* ⚙️ Modelo configurável por variável de ambiente

---

## 🧠 Como funciona

O sistema utiliza dois fluxos principais de Inteligência Artificial.

### ✈️ 1. Comandante IA

O modelo principal recebe um prompt de sistema que define a personalidade do assistente como um comandante de aviação comercial sênior.

Ele foi configurado para:

* responder dúvidas técnicas de forma clara;
* utilizar terminologia real da aviação;
* explicar conceitos para pessoas sem experiência técnica;
* atender passageiros, entusiastas e estudantes de pilotagem;
* adaptar-se quando o assunto da conversa muda;
* evitar inventar informações.

---

## 🧠 2. Sistema de memória

Conversas longas podem consumir cada vez mais contexto de um modelo de linguagem.

Para reduzir esse problema, o projeto implementa um mecanismo de **memória condensada**.

Quando a quantidade de mensagens ultrapassa determinado limite, mensagens antigas são enviadas para um segundo processo de IA responsável por gerar um resumo contendo apenas informações relevantes.

A memória mantém, por exemplo:

* fatos importantes;
* decisões tomadas;
* informações técnicas;
* intenções do usuário;
* mudanças no foco da conversa.

Esse resumo passa a fazer parte do contexto das próximas mensagens.

---

## 🪟 Janela deslizante de contexto

O projeto utiliza uma estratégia semelhante a uma **Sliding Window Memory**.

Configuração atual:

```python
MAX_RECENT_MESSAGES = 12
KEEP_RECENT_MESSAGES = 8
```

Quando existem mais de 12 mensagens ainda não processadas, o sistema resume as mensagens mais antigas e mantém as 8 mensagens mais recentes diretamente no contexto.

Isso cria uma arquitetura semelhante a:

```text
Usuário
   │
   ▼
Streamlit
   │
   ▼
Histórico da conversa
   │
   ├───────────────┐
   │               │
   ▼               ▼
Mensagens       Mensagens
recentes         antigas
   │               │
   │               ▼
   │         IA de memória
   │               │
   │               ▼
   │        Memória condensada
   │               │
   └───────┬───────┘
           ▼
      Modelo principal
           │
           ▼
      Comandante IA
```

---

## 🛠️ Tecnologias utilizadas

* Python
* Streamlit
* Groq API
* Llama 3.3 70B
* python-dotenv
* Session State
* Prompt Engineering
* Context Management
* Sliding Window Memory
* Variáveis de ambiente

---

## 📂 Estrutura sugerida

```text
comandante-ia/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 📦 Instalação

Clone o projeto:

```bash
git clone https://github.com/SEU-USUARIO/comandante-ia.git
```

Entre na pasta:

```bash
cd comandante-ia
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```bash
.venv\Scripts\activate
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## 📦 requirements.txt

```txt
streamlit
groq
python-dotenv
```

---

## 🔐 Configuração da Groq API

Crie um arquivo chamado:

```text
.env
```

Adicione:

```env
GROQ_API_KEY=sua_chave_aqui
```

Opcionalmente, também é possível alterar o modelo:

```env
GROQ_MODEL=llama-3.3-70b-versatile
```

> ⚠️ Nunca envie seu arquivo `.env` para o GitHub.

---

## 🛡️ .gitignore

Adicione ao `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

Isso evita que informações sensíveis, como sua chave de API, sejam publicadas.

---

## ▶️ Executando localmente

Execute:

```bash
streamlit run app.py
```

A aplicação normalmente ficará disponível em:

```text
http://localhost:8501
```

---

## ☁️ Deploy no Render

O projeto também pode ser publicado no **Render**.

No painel do Render, configure a variável:

```text
GROQ_API_KEY
```

com sua chave da Groq.

Também é possível cadastrar:

```text
GROQ_MODEL
```

para alterar o modelo sem modificar o código.

O arquivo `.env` é utilizado somente durante o desenvolvimento local e não deve ser enviado ao repositório.

---

## 💬 Exemplo de uso

### Usuário

```text
Por que um avião consegue continuar voando se um dos motores parar?
```

### Comandante IA

O assistente pode explicar conceitos como:

* redundância de motores;
* performance monomotor;
* procedimentos de emergência;
* altitude de segurança;
* ETOPS;
* operação e treinamento da tripulação.

Tudo com linguagem adaptada ao nível técnico do usuário.

---

## 🧠 Exemplo da memória

Durante uma conversa longa, o sistema pode gerar internamente uma memória semelhante a:

```text
- O usuário está interessado em operações de aeronaves comerciais.
- A conversa atual está focada em procedimentos para falha de motor.
- O usuário pediu explicações técnicas usando linguagem acessível.
- Foi discutido anteriormente o conceito de ETOPS.
```

Essas informações podem continuar disponíveis mesmo depois que mensagens antigas deixarem a janela principal de contexto.

---

## 🏗️ Arquitetura

O projeto separa quatro responsabilidades principais:

```text
Interface
   ↓
Histórico da sessão
   ↓
Gerenciamento de memória
   ↓
Modelo de linguagem
```

### Interface

Construída com Streamlit.

### Histórico

Armazenado utilizando:

```python
st.session_state.messages
```

### Memória

Armazenada durante a sessão em:

```python
st.session_state.memory
```

### Inteligência Artificial

As respostas e a consolidação da memória são executadas através da Groq API.

---

## 🎯 Objetivo do projeto

O objetivo deste projeto é estudar e aplicar conceitos relacionados a:

* Large Language Models
* Engenharia de Prompt
* Gerenciamento de contexto
* Memória para agentes de IA
* APIs de modelos de linguagem
* Python
* Desenvolvimento de interfaces com Streamlit
* Arquitetura de aplicações conversacionais

---

