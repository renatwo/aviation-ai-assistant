# ✈️ Comandante IA

Projeto em Python + Streamlit + Groq.

## Rodar no VS Code

1. Abra esta pasta no VS Code.
2. Abra o arquivo `.env`.
3. Troque `COLE_SUA_NOVA_CHAVE_AQUI` pela sua chave da Groq.
4. Abra o Terminal do VS Code.
5. Execute:

```bash
python -m pip install -r requirements.txt
```

6. Depois:

```bash
python -m streamlit run app.py
```

O navegador abrirá o aplicativo.

## Segurança

O arquivo `.env` está no `.gitignore` e não deve ser enviado ao GitHub.

## Render

No Render, configure a variável `GROQ_API_KEY` em Environment.
O `render.yaml` já contém os comandos de build e inicialização.
