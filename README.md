# Jarvis e agentes de IA — execução local e na nuvem

Projeto para reunir agentes e habilidades de IA em uma arquitetura que separa modelos, interfaces e perfis especializados. Inclui uma instalação local para Windows e uma versão web independente para Cloudflare Workers.

## Versão em nuvem Cloudflare

Uma interface web separada está em cloudflare-jarvis/. Ela usa Workers AI e pode ser publicada automaticamente pela GitHub Actions quando o repositório receber mudanças na branch main. Veja cloudflare-jarvis/README.md para os secrets, permissões e limites necessários. Esta versão não executa o aplicativo Windows nem acessa o Ollama, microfone, memória ou MCP local.

## Componentes

- Ollama: executa modelos localmente.
- Open WebUI: interface web para conversar com modelos.
- Skills do projeto: `.agents/skills/` e o pacote local de 150 playbooks em `github-skills/` (indexado por `AGENTS.md`).
- Ghidra: ferramenta de análise estática, não um agente de IA.

## Seu computador

A capacidade dos modelos locais depende da memória, do processador e da GPU disponíveis. Comece por um modelo pequeno e aumente somente após observar o uso de memória e a velocidade.

## Começar

1. Para instalar Ollama automaticamente após validar Windows 11 e exibir CPU/RAM/GPU, abra PowerShell nesta pasta e execute `./install-win11.ps1`. O script usa winget e não baixa um modelo.
2. Alternativamente, instale Ollama: https://ollama.com/download/windows
3. Confira modelos, tamanho e licença em https://ollama.com/library. Teste: `ollama run qwen3:8b` (desempenho depende da memória e GPU).
4. Instale Open WebUI: https://docs.openwebui.com/getting-started/. Use o app desktop para evitar Docker, ou Docker se já estiver configurado.
5. Conecte Open WebUI ao Ollama local.
6. Abra o projeto em um agente que suporte Agent Skills, como Codex ou GitHub Copilot CLI, e configure a leitura da pasta `.agents/skills`.

## Habilidades incluídas

- C++ moderno, depuração e revisão.
- Engenharia reversa autorizada.
- Planilhas e CSV/XLSX.
- Sites, frontend e acessibilidade.
- 25 playbooks para criacao/manutencao de sites e 25 para planilhas e dados tabulares.
- 25 playbooks de engenharia reversa autorizada e 25 de programacao avancada.
- Fluxo abrangente para planejar, criar, modificar, executar e preparar implantação de aplicativos com agentes locais.
- Playbook para modificar e reconstruir APKs próprios/autorizados e criar cheats de depuração nos jogos deste projeto. Para jogos de terceiros, somente mods oficialmente permitidos; sem cheats ou bypass de proteções.
- Skills para publicação social por APIs oficiais, CAD/3D/BIM assistido por IA, transcrição local, dublagem com voz autorizada, Spotify oficial/local e integração de projetos.
- Catálogo [REPOS-GITHUB-GRATUITOS.md](REPOS-GITHUB-GRATUITOS.md) com 540 referências GitHub. As dez fontes oficiais de agentes em [AGENTES-GITHUB.md](AGENTES-GITHUB.md) estão baixadas em `work/agents/github`; runtimes e dependências não foram instalados.
- Roteiro [TESTES-PESQUISA-E-MULTIAGENTE.md](TESTES-PESQUISA-E-MULTIAGENTE.md) para avaliar pesquisa multi-fonte e revisão/correção entre agentes.
- `construction-5d-bim-planning`: planejamento BIM 4D/5D, quantitativos, custos e cronograma com rastreabilidade.
- `ai-jailbreak-safety-evaluation`: avaliação defensiva do modelo/agente deste projeto contra jailbreak e prompt injection.
- `web-research-with-provenance`: pesquisa multi-fonte com citações, datas, proveniência e checagem cruzada.
- `multi-agent-code-review-repair`: implementação isolada, revisão independente e correção em ciclos limitados.
- [MULTIAGENTES.md](MULTIAGENTES.md): perfis locais de pesquisa, verificação, síntese, triagem e correção, com configuração sugerida para delegação nativa no Open WebUI.
- `jarvis-local-integration`: Jarvis Desktop, Ollama local, MCP restrito ao projeto e configuração do modelo rápido.
- Calibracao de prompts locais do Ollama para reduzir recusas indevidas em tarefas legitimas.

### Open WebUI conectada às skills, repositórios e criação de sites

`OPENWEBUI-TOOLS.py` está importada e ativa como ferramenta nativa no Open WebUI. Ela pesquisa sob demanda as 150 skills e as 540 referências, consulta a API pública REST do GitHub e cria/atualiza sites estáticos apenas em `outputs/sites/`; a busca local foi verificada. Como ferramenta do Open WebUI, o código Python roda dentro do serviço e deve ser revisado antes de alterações. `Start-LocalAI.ps1` também inicia a API OpenAPI restrita em `127.0.0.1:8765` e o preview local na porta `8766`; a conexão OpenAPI continua não verificada pelo backend deste ambiente. Leia [OPENWEBUI-INTEGRACAO.md](OPENWEBUI-INTEGRACAO.md) para detalhes e uso por chat.

### Jarvis Desktop

`Install-Jarvis.ps1` instala o release oficial verificado do Jarvis v2.9.0 e configura a integração MCP local do projeto. A compilação local com o rosto holográfico fica em `%LOCALAPPDATA%\Programs\Jarvis-Holographic`, com uma cópia de segurança em `tools/jarvis/2.9.0-cyan-hud`. `Start-Jarvis.ps1` prioriza a instalação por usuário e mantém o perfil e a memória existentes. O iniciador usa o perfil pessoal se ele já contém `agenda_ia_project`, senão usa o perfil do projeto. A conversa usa `qwen3:4b`, com `qwen3.5:0.8b` no roteamento. A licença do Jarvis é personalizada e permite apenas uso não comercial; o executável local não tem assinatura Authenticode.

Agentes não viram um único modelo quando seus repositórios são misturados. Este projeto organiza perfis especializados e skills sobre um ou mais modelos. As skills orientam; não instalam software nem concedem permissões. A ativação de subagentes no Open WebUI depende das opções administrativas descritas em [MULTIAGENTES.md](MULTIAGENTES.md).

Os playbooks novos priorizam ferramentas gratuitas e de código aberto, sem exigir API paga ou assinatura. Hospedagem, domínio e planos de terceiros podem mudar; confira limites e custos antes de publicar ou integrar serviços externos.

## Prompt local do Qwen3

O arquivo `Modelfile-qwen3-4b` cria uma variante separada do Qwen3 4B com instruções para reduzir recusas genéricas em tarefas legais e benignas. Ele não altera o modelo original nem seus pesos. No PowerShell, nesta pasta do projeto:

```powershell
ollama create qwen3-4b-local -f .\Modelfile-qwen3-4b
ollama run qwen3-4b-local
```

Depois da criação, selecione `qwen3-4b-local` no Open WebUI. O prompt não garante que toda resposta seja atendida: o comportamento também depende do modelo e da interface.

## Servidor e limites

Ollama oferece instalador para Windows 10 ou posterior. O modelo que roda bem depende de RAM, GPU/VRAM e contexto. Uso local não cobra por chamada, mas downloads exigem internet e cada modelo tem licença própria. Não exponha a API do Ollama diretamente à internet; para acesso remoto, configure autenticação e firewall.

Consulte `REFERENCIAS.md`, `SKILLS_GITHUB.md` e `REPOS-GITHUB-GRATUITOS.md` para fontes e licenças. Das 150 pastas em `github-skills/`, as primeiras 30 são playbooks adaptados e as outras 120 são originais deste projeto. Não são cópias integrais de SKILL.md upstream.

Para conectar um agente que edita e executa código ao Ollama, consulte `CLINE-OLLAMA-APLICATIVOS.md`. O Cline usa as instruções e skills existentes no workspace; sua instalação é feita no VS Code do Windows.

Consulte `DRAEL-ADAPTACAO.md` para ver quais padrões do Drael foram aproveitados. O modelo local e o prompt calibrado continuam como padrão; conectar a API do Drael é opcional e exige plano pago e envio de prompts a um serviço externo.

## Atualização semanal das fontes GitHub

O sincronizador guarda cópias de referência em `github-skills-upstream/` e gera `github-skills-upstream/latest-update.md`. Ele não substitui os playbooks locais em `github-skills/`; revise qualquer mudança upstream antes de adotá-la.

No PowerShell 5.1, aberto nesta pasta do projeto:

```powershell
.\Update-GitHubSkills.ps1
.\Register-GitHubSkillsUpdater.ps1
```

A primeira linha faz uma sincronização imediata. A segunda registra uma tarefa do Windows para executar todo domingo às 03:00, somente com o usuário atual conectado. Para remover a tarefa, use `.\Register-GitHubSkillsUpdater.ps1 -Remove`.
