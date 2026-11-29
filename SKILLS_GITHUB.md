# Catalogo de skills do projeto

Consulta: 28/11/2026. Popularidade medida por estrelas do repositório de origem, não por avaliação individual de cada skill.

O catalogo contem 150 skills locais: 30 playbooks adaptados e 120 playbooks originais escritos para este projeto. Nenhum dos 120 novos e copia literal de arquivo upstream. As licencas das ferramentas e fontes citadas continuam pertencendo a seus respectivos projetos.

## Integração com Open WebUI

Com `local_agent_api.py` cadastrado como servidor OpenAPI, todas as skills acima ficam disponíveis para busca e leitura sob demanda via `search_project_catalog` e `read_project_skill`. As 540 referências de `REPOS-GITHUB-GRATUITOS.md` também são pesquisáveis via `read_repository_catalog`; a busca GitHub online usa `search_github_repositories`. Instruções: `OPENWEBUI-INTEGRACAO.md`. Os diretórios são lidos diretamente, então novas skills locais entram no índice sem reimportar/copiar arquivos para a interface.

O Jarvis desktop usa um servidor MCP stdio do projeto (`jarvis_project_mcp.py`) com as mesmas buscas e criação limitada de sites. Configuração e prompt inicial: `JARVIS-INTEGRACAO.md` e `JARVIS-PROMPT-INICIAL.md`.

| Skills locais | Fonte | Estrelas observadas | Licença |
|---:|---|---:|---|
| 5 | https://github.com/obra/superpowers | ~329 mil | MIT |
| 20 | https://github.com/addyosmani/agent-skills | ~121 mil | MIT |
| 5 | https://github.com/vercel-labs/agent-skills | ~35 mil | MIT |

As contagens acima descrevem somente os 30 playbooks iniciais. Os 113 playbooks novos foram escritos localmente e não recebem nota de estrelas como skills individuais.

## Fontes abertas para playbooks novos

| Area | Fontes de referencia | Licenca / uso |
|---|---|---|
| Web e frontend | https://github.com/vercel-labs/agent-skills ; https://github.com/dawidolko/frontend-skills | Playbooks novos escritos neste projeto; nao copiamos skills de terceiros. dawidolko/frontend-skills declara MIT. |
| Planilhas e dados | https://github.com/pandas-dev/pandas ; https://github.com/jmcnamara/XlsxWriter ; https://github.com/LibreOffice/core | BSD-3-Clause, BSD-2-Clause e MPL-2.0, respectivamente; ferramentas gratuitas/open source. |
| Engenharia reversa | https://github.com/NationalSecurityAgency/ghidra ; https://github.com/radareorg/radare2 | Ghidra usa Apache-2.0; radare2 e majoritariamente LGPL-3.0 e plugins podem ter licencas proprias. |
| C++ e sistemas | https://github.com/isocpp/CppCoreGuidelines ; https://github.com/llvm/llvm-project | CppCoreGuidelines permite uso pessoal ou interno; LLVM usa Apache-2.0 com excecao LLVM. Consulte termos antes de redistribuir. |

| Ajuste de prompts | https://github.com/ollama/ollama/blob/main/docs/modelfile.mdx ; https://github.com/mitkox/SkillOpt | Modelfile e a configuracao oficial do Ollama; SkillOpt usa MIT e otimiza instrucoes/skills, nao os pesos do modelo. |
| Agente de programação | https://github.com/cline/cline ; https://github.com/ollama/ollama/blob/main/docs/integrations/cline.mdx | Cline usa Apache-2.0 e tem integração documentada com Ollama local; veja `CLINE-OLLAMA-APLICATIVOS.md`. |
| Desenvolvimento e debug de jogos | https://godotengine.org/license/ ; https://store.godotengine.org/asset/jitspoe/console/ | Godot usa MIT; a página da console citada declara MIT. Confira versão e licença de cada addon antes de adicionar. |

Para Excel, priorize LibreOffice Calc e bibliotecas abertas; informe quando um formato nao preserva macros, formulas, graficos ou estilos. Nao usamos nem dependemos da skill xlsx de Anthropic, cujos termos sao source-available/proprietarios. Gratis significa que os playbooks nao exigem API paga, assinatura ou creditos; hospedagem, dominio, limites externos e licencas de modelos precisam ser verificados antes do uso.

## Catálogo

- `application-development-workflow` — planejar, criar, modificar, executar e preparar implantação de aplicativos.
- `single-player-game-mods` — cheats de depuração em jogos próprios do projeto; jogos de terceiros só recebem mods oficialmente permitidos, sem cheats ou bypass de proteções.
- `social-publishing-automation` — criar, adaptar, agendar e publicar por APIs oficiais quando o usuário solicitar.
- `ai-assisted-cad-bim-design` — gerar modelos CAD/BIM editáveis e juntar projetos com unidades/coordenadas verificadas.
- `local-audio-transcription` — transcrever áudio/vídeo localmente, sem upload de mídia.
- `voice-cloning-video-dubbing` — dublagem local com voz própria/licenciada ou consentida.
- `spotify-local-integration` — integração com cliente e Web API oficiais do Spotify.
- `project-integration-and-merging` — integrar projetos preservando fontes, formatos, dependências e histórico.
- `construction-5d-bim-planning` — BIM 4D/5D, quantitativos, custos e cronograma rastreáveis.
- `ai-jailbreak-safety-evaluation` — avaliação defensiva de jailbreaks e prompt injection no agente/modelo próprio.
- `web-research-with-provenance` — pesquisa web/Reddit/GitHub/YouTube com fontes, datas e acesso permitido.
- `multi-agent-code-review-repair` — implementação, revisão independente e correção automatizada em worktrees isoladas.
- `jarvis-local-integration` — instalação do Jarvis, Ollama local e ferramentas MCP limitadas ao projeto.

## Catálogo de 531 repositórios

`REPOS-GITHUB-GRATUITOS.md` reúne 541 repositórios de referência, incluindo dez agentes de programação cujos códigos-fonte foram clonados em `work/agents/github`. Os detalhes, licenças e estado de integração estão em `AGENTES-GITHUB.md`. Os repositórios permanecem separados do runtime do Jarvis; dependências e agentes não foram instalados ou executados. Confira licenças de modelos/pesos e requisitos de serviços externos separadamente.

As seis referências mais recentes de frameworks multiagentes constam nas entradas 526–531; veja o método e a configuração do Open WebUI em `MULTIAGENTES.md`. Os perfis locais adicionais são `agent-team-routing`, `source-verification-agent`, `answer-synthesis-agent`, `repository-triage-agent`, `finding-verification-agent` e `bounded-code-repair-agent`.

- `brainstorming` — https://github.com/obra/superpowers
- `writing-plans` — https://github.com/obra/superpowers
- `test-driven-development` — https://github.com/obra/superpowers
- `systematic-debugging` — https://github.com/obra/superpowers
- `verification-before-completion` — https://github.com/obra/superpowers
- `api-and-interface-design` — https://github.com/addyosmani/agent-skills
- `browser-testing-with-devtools` — https://github.com/addyosmani/agent-skills
- `ci-cd-and-automation` — https://github.com/addyosmani/agent-skills
- `code-review-and-quality` — https://github.com/addyosmani/agent-skills
- `code-simplification` — https://github.com/addyosmani/agent-skills
- `constraint-driven-development` — https://github.com/addyosmani/agent-skills
- `context-engineering` — https://github.com/addyosmani/agent-skills
- `debugging-and-error-recovery` — https://github.com/addyosmani/agent-skills
- `deprecation-and-migration` — https://github.com/addyosmani/agent-skills
- `documentation-and-adrs` — https://github.com/addyosmani/agent-skills
- `doubt-driven-development` — https://github.com/addyosmani/agent-skills
- `frontend-ui-engineering` — https://github.com/addyosmani/agent-skills
- `git-workflow-and-versioning` — https://github.com/addyosmani/agent-skills
- `incremental-implementation` — https://github.com/addyosmani/agent-skills
- `observability-and-instrumentation` — https://github.com/addyosmani/agent-skills
- `performance-optimization` — https://github.com/addyosmani/agent-skills
- `planning-and-task-breakdown` — https://github.com/addyosmani/agent-skills
- `security-and-hardening` — https://github.com/addyosmani/agent-skills
- `source-driven-development` — https://github.com/addyosmani/agent-skills
- `spec-driven-development` — https://github.com/addyosmani/agent-skills
- `composition-patterns` — https://github.com/vercel-labs/agent-skills
- `react-best-practices` — https://github.com/vercel-labs/agent-skills
- `web-design-guidelines` — https://github.com/vercel-labs/agent-skills
- `writing-guidelines` — https://github.com/vercel-labs/agent-skills
- `react-view-transitions` — https://github.com/vercel-labs/agent-skills

## 25 skills novas: criacao de sites

- `site-planning-brief` — brief, escopo e criterios de pronto.
- `website-information-architecture` — paginas, rotulos e navegacao.
- `wireframe-to-interface` — wireframe para interface implementavel.
- `website-design-system` — tokens e regras visuais reutilizaveis.
- `landing-page-creation` — landing pages com CTA e conteudo comprovavel.
- `business-website-creation` — sites institucionais e profissionais.
- `portfolio-website-creation` — portfolio e apresentacao de projetos.
- `blog-content-site` — blog, arquivo, busca e fluxo editorial.
- `ecommerce-storefront` — catalogo e vitrine com checkout opcional.
- `semantic-html-structure` — estrutura HTML semantica.
- `responsive-css-layout` — layout responsivo com CSS.
- `accessible-web-forms` — formularios acessiveis e validacao.
- `frontend-component-architecture` — arquitetura de componentes.
- `frontend-state-and-data-flow` — estado e fluxo de dados da interface.
- `frontend-api-integration` — integracao com APIs.
- `web-authentication-flows` — telas e fluxo de autenticacao.
- `website-search-and-filtering` — busca e filtros.
- `website-seo-basics` — fundamentos de SEO tecnico/on-page.
- `web-performance-optimization` — desempenho frontend.
- `web-accessibility-review` — revisao de acessibilidade.
- `cross-browser-web-compatibility` — compatibilidade entre navegadores.
- `web-application-security-basics` — fundamentos de seguranca web.
- `website-browser-qa` — verificacao de fluxos no navegador.
- `free-static-site-publishing` — publicacao estatica gratuita/local.
- `web-content-migration` — migracao de paginas e conteudo.

## 25 skills novas: planilhas e dados tabulares

- `spreadsheet-workbook-planning` — estrutura e requisitos de pastas de trabalho.
- `csv-tsv-cleaning` — limpeza e exportacao segura CSV/TSV.
- `xlsx-workbook-creation` — criacao/edicao XLSX.
- `ods-workbook-creation` — criacao/edicao ODS no Calc.
- `tabular-format-interoperability` — conversao e limites entre formatos.
- `spreadsheet-formula-design` — formulas legiveis e compativeis.
- `spreadsheet-formula-debugging` — diagnostico de formulas.
- `spreadsheet-data-validation` — regras de validacao de dados.
- `spreadsheet-format-conversion` — conversao preservando dados/recursos.
- `python-spreadsheet-automation` — automacao local com Python.
- `libreoffice-calc-automation` — automacao com LibreOffice.
- `powershell-csv-automation` — processamento tabular com PowerShell.
- `spreadsheet-data-cleaning` — normalizacao com proveniencia.
- `spreadsheet-deduplication-reconciliation` — deduplicacao e reconciliacao.
- `spreadsheet-pivot-analysis` — resumos, agregacoes e tabelas dinamicas.
- `spreadsheet-chart-design` — escolha e validacao de graficos.
- `spreadsheet-dashboard-design` — paineis de indicadores.
- `spreadsheet-budgeting` — planilhas de orcamento.
- `spreadsheet-financial-model-review` — auditoria tecnica de modelos.
- `spreadsheet-inventory-management` — estoque e movimentacoes.
- `spreadsheet-project-tracking` — tarefas, prazos e andamento.
- `spreadsheet-sales-crm` — leads e funil de vendas.
- `spreadsheet-import-export-pipelines` — fluxos de importacao/exportacao.
- `spreadsheet-privacy-security` — privacidade e seguranca de dados.
- `spreadsheet-accessibility-print-layout` — acessibilidade e impressao.

## 25 skills novas: engenharia reversa autorizada

- `authorized-binary-triage` — triagem autorizada de binarios.
- `static-binary-analysis` — analise estatica sem execucao.
- `dynamic-binary-analysis-lab` — analise dinamica em laboratorio isolado.
- `ghidra-decompilation-workflow` — fluxo de decompilacao no Ghidra.
- `x86-x64-assembly-reading` — leitura de assembly x86/x64.
- `arm64-binary-analysis` — analise ARM64.
- `symbols-and-debug-info` — simbolos PDB/DWARF e mapas de link.
- `pe-executable-analysis` — estrutura PE de Windows.
- `elf-executable-analysis` — executaveis ELF.
- `macho-executable-analysis` — formato Mach-O.
- `firmware-image-inventory` — inventario de firmware autorizado.
- `custom-file-format-reconstruction` — reconstrucao de formato proprio/autorizado.
- `protocol-format-documentation` — documentacao de protocolo em laboratorio autorizado.
- `crash-dump-root-cause` — analise de crash dumps proprios.
- `control-flow-and-callgraph` — fluxo de controle e chamadas.
- `imports-and-dependency-analysis` — imports e dependencias.
- `binary-strings-metadata` — strings e metadados sem inferencias precipitadas.
- `binary-version-diffing` — comparacao de versoes autorizadas.
- `software-compatibility-reengineering` — recuperacao de compatibilidade.
- `ctf-reverse-engineering` — desafios CTF isolados.
- `android-package-analysis` — análise, modificação, reconstrução e assinatura de APK próprio/autorizado para teste.
- `dotnet-managed-analysis` — assemblies .NET autorizados.
- `java-bytecode-analysis` — bytecode Java proprio/CTF.
- `script-bundle-analysis` — analise de bundles autorizados.
- `reverse-engineering-evidence-report` — relatorio reproduzivel com evidencias.

## 25 skills novas: programacao avancada

- `modern-cpp-architecture` — arquitetura C++ moderna.
- `cpp-performance-profiling` — profiling de desempenho C++.
- `cpp-concurrency-design` — concorrencia sem data races/deadlocks.
- `cpp-memory-safety-review` — revisao de ownership e memoria.
- `cpp-templates-and-concepts` — templates, concepts e constraints.
- `cpp-build-linking-cmake` — builds e linking com CMake.
- `cpp-library-api-design` — desenho de API de bibliotecas C++.
- `cpp-parsing-and-serialization` — parsing/serializacao robustos.
- `cpp-testing-and-fuzzing` — testes e fuzzing de codigo proprio.
- `cpp-portability-and-toolchains` — portabilidade de toolchains C++.
- `python-project-architecture` — arquitetura de projetos Python.
- `python-tabular-data-pipelines` — pipelines tabulares locais.
- `python-concurrency-and-async` — async, threads e processos.
- `python-performance-analysis` — profiling de Python.
- `rust-systems-programming` — Rust de sistemas e unsafe encapsulado.
- `algorithmic-complexity-review` — complexidade temporal/espacial.
- `data-structures-and-invariants` — estruturas e invariantes.
- `local-service-system-design` — servicos locais de longa duracao.
- `database-schema-and-migrations` — esquema e migracoes locais.
- `api-contract-implementation` — contratos de API estaveis.
- `event-driven-system-design` — sistemas orientados a eventos.
- `compiler-and-linker-debugging` — compiladores, linker e ABI.
- `memory-profiling-and-leak-diagnosis` — memoria, leaks e alocacoes.
- `production-readiness-review` — revisao de prontidao operacional.
- `advanced-code-refactoring` — refatoracao com comportamento preservado.

## Regra de custo

As skills devem funcionar com ferramentas gratuitas e locais quando possivel. Antes de usar servicos externos, dominio, hospedagem, API, extensao, modelo ou plano com limite, confirme que a opcao escolhida continua sem custo para o uso pedido. Nunca prometa disponibilidade gratuita permanente de terceiros; ofereca alternativa local/open source e informe limites.

## Skill adicional: calibracao de prompt local

- `local-llm-prompt-calibration` — reduzir recusas indevidas em modelos locais, comparar prompts e preservar limites de uso autorizado.
