from fastapi import FastAPI
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

@app.post("/agente/balcao")
async def agente_balcao(dados: dict):
    # Lógica de processamento do JSON que você criou
    estoque_str = ""
    for item in dados['itens_estoque']:
        estoque_str += f"- {item['corte']}: {item['kg']}kg (Vence em: {item['validade']})\n"

    prompt = (
        f"Você é o Gestor de Balcão do Açougue Inteligente.\n"
        f"Data de hoje: {dados['data_atual']}\n"
        f"Estoque Analisado:\n{estoque_str}\n"
        "Com base no baixo giro e validade, sugira 3 ofertas rápidas."
    )
    
    response = model.generate_content(prompt)
    return {"status": "sucesso", "insights": response.text}