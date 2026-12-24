"""Roteador de tarefas entre provedores gratuitos de IA.
Sem chaves no código: lê do ambiente. Sem rede neste esqueleto de decisão.
"""
from dataclasses import dataclass

@dataclass
class Provedor:
    nome: str
    tarefas: tuple
    limite_dia: str
    treina_com_conteudo: bool

PROVEDORES = [
    Provedor("gemini", ("texto_longo", "resumo", "roteiro"), "Flash/Flash-Lite grátis, limite por projeto", True),
    Provedor("groq", ("classificacao", "rascunho_curto", "transcricao"), "1.000 req/dia, 200 mil tokens/dia", False),
    Provedor("openrouter_free", ("roteiro", "codigo", "resumo"), "50 req/dia nos modelos :free", False),
    Provedor("cloudflare", ("classificacao", "rascunho_curto"), "10 mil Neurons/dia", False),
    Provedor("ollama_local", ("classificacao", "rascunho_curto", "resumo"), "sem limite, hardware local", False),
]

def escolher(tarefa: str, dado_sensivel: bool = False):
    """Retorna provedores em ordem de preferência para a tarefa."""
    candidatos = [p for p in PROVEDORES if tarefa in p.tarefas]
    if dado_sensivel:
        candidatos = [p for p in candidatos if not p.treina_com_conteudo]
    return candidatos

if __name__ == "__main__":
    for tarefa in ("roteiro", "transcricao", "resumo"):
        print(tarefa, "->", [p.nome for p in escolher(tarefa)])
    print("resumo sensivel ->", [p.nome for p in escolher("resumo", dado_sensivel=True)])
