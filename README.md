# Orquestrador de IAs — gratuito

Código aberto para rotear tarefas entre provedores com camada gratuita, dentro dos limites de cada um.

## Provedores gratuitos previstos (limites conferidos em dez/2026, mudam sem aviso)
- **Gemini API (AI Studio)** — Flash/Flash-Lite grátis, sem cartão. Atenção: conteúdo do nível grátis é usado para melhorar produtos do Google. Não enviar dado de cliente.
- **Groq** — gpt-oss-120b e Qwen, 30 req/min, 1.000/dia, 200 mil tokens/dia; Whisper grátis para transcrição de reunião.
- **OpenRouter `:free`** — uma chave, vários modelos grátis, 20 req/min e 50/dia. Lista de modelos muda.
- **Cloudflare Workers AI** — 10 mil Neurons/dia.
- **Ollama local** — modelo aberto no próprio computador, custo zero, limitado ao hardware.

## Regras
- Chave de API só no cofre seguro/ambiente, nunca no código nem no chat.
- Roteamento por tarefa e limite, nunca para fugir de regra de provedor: atingiu o teto, espera ou cai para o reserva autorizado.
- Dado de cliente e financeiro não vai para nível gratuito que treina com o conteúdo.
- Toda saída é rascunho para aprovação do Rômulo. Nada publica sozinho.

## Uso
1. Criar conta nos provedores e gerar as chaves.
2. Cadastrar as chaves no cofre seguro.
3. Rodar a fila de tarefas; o roteador escolhe o provedor por tipo de tarefa e registra custo/limite.
