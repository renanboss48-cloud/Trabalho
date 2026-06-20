import os
import requests
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

zapi_instance_id = os.getenv("ZAPI_INSTANCE_ID")
zapi_token = os.getenv("ZAPI_TOKEN")

supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")

supabase = create_client(supabase_url, supabase_key)

try:
    response = supabase.table("contatos").select("*").execute()
    contatos = response.data[:3]
except Exception as erro:
    print("Erro ao buscar contatos no Supabase:", erro)
    contatos = []  # lista vazia.

url = f"https://api.z-api.io/instances/{zapi_instance_id}/token/{zapi_token}/send-text"

for contato in contatos:
    nome = contato.get("nome")
    telefone = contato.get("telefone")
    mensagem = f"Olá, {nome} tudo bem com você?"

    payload = {"phone": telefone, "message": mensagem}

    try:
        resposta = requests.post(url,
                                 json=payload,
                                 timeout=10)

        if resposta.status_code == 200:
            print(f"Mensagem enviada para {nome}: status {resposta.status_code}")
        else:
            print(f"Falha ao enviar para {nome}: status {resposta.status_code} - {resposta.text}")

    except Exception as erro:
        print(f"Erro ao enviar mensagem para {nome}: {erro}")

