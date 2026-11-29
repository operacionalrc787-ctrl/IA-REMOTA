# Agentes de programação baixados do GitHub

Atualizado em 29/11/2026. Os repositórios abaixo foram clonados com `--depth 1` para `work/agents/github/` a partir dos URLs oficiais. A coluna revisão registra o commit local baixado. Licenças conferidas nas páginas oficiais dos projetos; leia também avisos e licenças dos componentes internos antes de redistribuir.

| Agente | Repositório oficial | Licença | Forma principal | Revisão baixada |
|---|---|---|---|---|
| OpenCode | [anomalyco/opencode](https://github.com/anomalyco/opencode) | MIT | CLI/IDE | `684a894c` |
| Codex CLI | [openai/codex](https://github.com/openai/codex) | Apache-2.0 | CLI | `4999d81` |
| Gemini CLI | [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | Apache-2.0 | CLI | `60f8082` |
| Goose | [aaif-goose/goose](https://github.com/aaif-goose/goose) | Apache-2.0 | CLI/desktop | `c546eaa` |
| Cline | [cline/cline](https://github.com/cline/cline) | Apache-2.0 | Extensão/CLI/SDK | `d92f939` |
| OpenHands | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | MIT | Plataforma/SDK; já estava no catálogo em 517 | `4218622` |
| Aider | [Aider-AI/aider](https://github.com/Aider-AI/aider) | Apache-2.0 | CLI | `5dc9490` |
| Qwen Code | [QwenLM/qwen-code](https://github.com/QwenLM/qwen-code) | Apache-2.0 | CLI | `d038c00f` |
| Kilo Code | [Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode) | MIT | IDE/CLI | `a070c10` |
| Pi | [earendil-works/pi](https://github.com/earendil-works/pi) | MIT | CLI/SDK | `741ea77` |

## Localização

Cada cópia está em `work/agents/github/<nome>/`. Os dez clones foram feitos em commits rasos e os dez estão sem alterações locais. Goose e Kilo usam Git LFS; o estado foi confirmado com Git LFS habilitado. Codex CLI, Gemini CLI e Qwen Code precisaram de `core.longpaths=true` configurado somente dentro do respectivo clone para completar o checkout no Windows.

## Estado da integração

As dez fontes foram baixadas e registradas no catálogo `REPOS-GITHUB-GRATUITOS.md`, que já pode ser pesquisado pelas ferramentas do Jarvis/Open WebUI. Elas ainda não são executores configurados nem subagentes ativos. Clonar código não instala os runtimes, não configura provedores e não transforma agentes distintos em um único modelo.

Não foram instalados dependências, executados scripts upstream, iniciados CLIs, conectadas contas nem enviados dados. Antes de habilitar um agente, revisar `AGENTS.md`, `README`, licença, manifestos/lockfiles, scripts de instalação, permissões de terminal/arquivos/rede e opções de telemetria. Depois, configurar o provedor explicitamente e testar em cópia isolada do projeto. Alguns agentes podem exigir conta, token, assinatura ou serviço remoto; a licença do código não cobre automaticamente modelos e serviços conectados.

O roteador do Jarvis continua escolhendo modelos Ollama locais (`gemma4:e4b` para pesquisa/respostas e `qwen3:4b` para programação). A seleção automática desses dez runtimes externos requer adaptadores e verificações próprias; não foi ativada nesta etapa, para não executar código baixado nem transmitir solicitações privadas sem configuração do provedor.
