import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai

# Carrega a chave secreta do arquivo .env
load_dotenv()

app = FastAPI(title="API de Triagem Inteligente com IA")

# Libera o navegador (Front-end) para conversar com a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


# Formato do texto que o usuário vai enviar
class DemandaInput(BaseModel):
    texto: str


# Formato organizado que a IA é obrigada a responder
class AnaliseOutput(BaseModel):
    categoria: str
    prioridade: str
    resumo: str
    acao_sugerida: str


@app.post("/analisar", response_model=AnaliseOutput)
def analisar_demanda(demanda: DemandaInput):
    if not demanda.texto.strip():
        raise HTTPException(status_code=400, detail="O texto não pode estar vazio.")

    prompt = f"""
    Você é um assistente de triagem corporativa.
    Analise a demanda abaixo e classifique-a:
    - categoria: escolha entre 'TI', 'RH', 'Financeiro' ou 'Outros'
    - prioridade: escolha entre 'Alta', 'Média' ou 'Baixa'
    - resumo: resuma o problema em uma frase objetiva
    - acao_sugerida: indique o primeiro passo prático para resolver

    Demanda: "{demanda.texto}"
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": AnaliseOutput,
            },
        )
        return AnaliseOutput.model_validate_json(response.text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar com IA: {str(e)}")