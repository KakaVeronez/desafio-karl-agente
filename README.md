# 🤖 Karl - O Agente Financeiro Desconstruído 💸

Karl é um assistente financeiro inteligente desenvolvido como parte do desafio de IA Generativa da DIO. Criado sob a perspectiva de um banco digital moderno, o Karl quebra o "financês" tradicional e se comunica de forma leve, casual e direta com o cliente.

## 🎯 Objetivos do Karl
- **Desmistificar investimentos:** Explicar conceitos complexos (como liquidez e volatilidade) em linguagem simples e de "papo reto".
- **Garantir Segurança:** Guiar o investidor iniciante para opções seguras protegidas pelo FGC (Fundo Garantidor de Crédito) e educar sobre riscos em renda variável.
- **Consultoria ética:** Atuar estritamente como conselheiro amigável, sem autorização para movimentar fundos diretamente por voz/texto.

## 📁 Estrutura do Projeto
- `Data/produtos_banco.md`: Base de conhecimento contendo os produtos oficiais oferecidos pelo banco digital.
- `src/prompts/karl_system.txt`: Instruções de sistema e diretrizes detalhadas da persona e tom de voz do Karl.
- `src/agent.py`: Script em Python que integra os dados de mercado à IA Generativa.

## 🛠️ Como Rodar Localmente
1. Certifique-se de ter as dependências instaladas:
   ```bash
   pip install openai