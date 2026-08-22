from fastapi import FastAPI

app = FastAPI(
    title="Clima API",
    description="API desenvolvida para o projeto final da disciplina de Python - Pós GENAI UFPR",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "mensagem": "API funcionando!",
        "projeto": "GENAI UFPR - FastAPI"
    }

@app.get("/clima/{cidade}")
def consultar_clima(cidade: str):
    return {
        "cidade": cidade,
        "temperatura": 25,
        "unidade": "Celsius",
        "condicao": "Ensolarado"
    }
