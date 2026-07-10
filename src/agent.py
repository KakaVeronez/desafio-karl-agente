import os
from openai import OpenAI

# 1. Configurando o cliente da API (A chave deve estar nas variáveis de ambiente)
# Se preferir testar direto hardcoded temporariamente: client = OpenAI(api_key="SUA_CHAVE_AQUI")
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def carregar_arquivo(caminho):
    """Função utilitária para ler nossos arquivos de texto/markdown."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return arquivo.read()

def responder_cliente(pergunta_usuario):
    # Carrega as instruções de comportamento do Karl
    system_prompt = carregar_arquivo("Data/../src/prompts/karl_system.txt")
    
    # Carrega a base de dados dos produtos do banco
    base_conhecimento = carregar_arquivo("Data/produtos_banco.md")
    
    # Consolida as instruções de sistema unindo a Persona e o Catálogo do Banco
    instrucoes_finais = f"{system_prompt}\n\n[CATÁLOGO DE PRODUTOS DISPONÍVEIS NO BANCO]:\n{base_conhecimento}"
    
    # Faz a chamada para o modelo de IA generativa
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",  # Modelo rápido e ideal para agentes leves de chat
        messages=[
            {"role": "system", "content": instrucoes_finais},
            {"role": "user", "content": pergunta_usuario}
        ],
        temperature=0.7  # Mantém o equilíbrio perfeito para o Karl ser criativo/casual sem inventar regras
    )
    
    return resposta.choices[0].message.content

# --- Bloco de teste local para rodar direto no VS Code ---
if __name__ == "__main__":
    print("--- Karl está online e te ouvindo! ---")
    
    # Pergunta de simulação do cliente do banco
    pergunta_teste = "E aí Karl! Cara, tenho 1000 reais guardados. Morro de medo de perder, mas queria render mais que a poupança. O que você me indica com segurança?"
    
    print(f"\n[Cliente]: {pergunta_teste}\n")
    
    try:
        resposta_do_karl = responder_cliente(pergunta_teste)
        print(f"[Karl]: {resposta_do_karl}")
    except Exception as e:
        print(f"\n[Erro]: Certifique-se de configurar sua API Key. Detalhes: {e}")