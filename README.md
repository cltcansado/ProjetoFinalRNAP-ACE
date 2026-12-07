# ACE em LLMs open-weight de 7B

Projeto final de Redes Neurais e Aprendizado Profundo (PPGI/UnB, 2026/2), de Jorge Luiz Frasson dos Santos.

O trabalho reimplementa o Agentic Context Engineering (ACE; Zhang et al., ICLR 2026) num agente ReAct de análise de dados e avalia se o ganho reportado para modelos de fronteira se mantém com o Qwen2.5-7B rodando localmente. A avaliação é on-line e pareada, nas 257 tarefas de validação do InfiAgent-DABench. Um experimento complementar (probe) dá o mesmo playbook congelado a seis geradores de 1,5B a 14B.

## Resultados

| Configuração (gerador Qwen2.5-7B) | Sementes | Acurácia | Contra o estático |
|---|---|---|---|
| A. Prompt estático | 2 | 66,3% | |
| B. Memória por resumo | 2 | 69,3% | +3,0 p.p. (p = 0,15) |
| C. ACE | 2 | 69,8% | +3,5 p.p. (p = 0,12) |
| D. ACE + Reflector Qwen3-14B | 1 | 66,5% | -0,4 p.p. (p = 1,00) |
| E. ACE + Curator Qwen3-14B | 1 | 61,9% | -8,1 p.p. contra C (p = 0,009) |
| F. ACE com recuperação dos 10 bullets mais similares | 1 | 66,1% | -0,8 p.p. (p = 0,89) |

Probe com o playbook do ACE 7B congelado após 125 tarefas, avaliado nas 132 seguintes:

| Gerador | Sem contexto | Com playbook | Diferença | p |
|---|---|---|---|---|
| Qwen2.5 1.5B | 25,0% | 25,8% | +0,8 p.p. | 1,00 |
| Qwen2.5 3B | 16,7% | 14,4% | -2,3 p.p. | 0,63 |
| Qwen2.5 7B | 65,2% | 65,9% | +0,8 p.p. | 1,00 |
| Qwen2.5 14B | 70,5% | 75,0% | +4,5 p.p. | 0,29 |
| Llama 3.2 3B | 37,9% | 43,9% | +6,1 p.p. | 0,18 |
| Llama 3.1 8B | 58,3% | 60,6% | +2,3 p.p. | 0,70 |
| Qwen2.5 7B, placebo | 65,2% | 62,9% | -2,3 p.p. | 0,71 |

## Conteúdo

```
src/          agente, sandbox, memórias (estática, por resumo, ACE, playbook fixo), avaliação e análise
scripts/      filas de execução (run_all.py, run_probe.py) e geração dos playbooks do probe
data/         InfiAgent-DABench (validação) e playbooks congelados
results/      episódios, trajetórias, estado e snapshots de cada execução; tabelas em results/tables
figures/      figuras geradas por src/analyze.py
```

## Reprodução

Python 3.11+ e [Ollama](https://ollama.com) 0.23.4. Os experimentos usaram uma RTX 3060 de 12 GB e, no probe, uma Tesla T4.

```bash
pip install -r requirements.txt
ollama pull qwen2.5:7b && ollama pull qwen3:14b && ollama pull nomic-embed-text

python src/run.py --arm ace --seed 0     # uma execução
python scripts/run_all.py                # as 9 execuções do estudo principal
python scripts/run_probe.py              # o probe
python src/analyze.py                    # tabelas e figuras
```

As execuções são retomáveis. Mesmo com temperatura 0, a inferência do Ollama na GPU não é determinística: duas execuções idênticas da configuração estática discordaram em 11% das tarefas.

## Licenças

Os dados em `data/` e o critério de avaliação em `src/dabench.py` vêm do InfiAgent-DABench (Apache-2.0). Os prompts do Reflector e do Curator em `src/memory.py` foram adaptados do código oficial do ACE (github.com/ace-agent/ace, Apache-2.0).
