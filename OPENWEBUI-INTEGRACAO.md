# Open WebUI: skills e repositórios do projeto

## Ferramenta nativa do projeto (ativa)

`OPENWEBUI-TOOLS.py` está importada e ativa no Open WebUI com o ID `agenda_ia_ferramentas_do_projeto`. Ela oferece sete operações: busca de skills/catálogos, leitura de skill, pesquisa pública no GitHub e criação/edição/listagem de sites em `outputs/sites/`. A implementação ativa foi consultada no banco e a busca local retornou as 150 skills.

Em um chat, abra o seletor de ferramentas e habilite **Agenda IA — ferramentas do projeto**. A ferramenta executa Python dentro do Open WebUI. O código foi revisado: não abre terminal, não clona nem executa repositórios, não usa tokens de ambiente; lê somente os catálogos/skills definidos no projeto e grava sites apenas em `outputs/sites/`. Antes de substituir esse código, revise novamente o conteúdo.

O servidor local `local_agent_api.py` expõe uma API OpenAPI restrita ao loopback. A integração registra **todas as 150 skills** de `github-skills/` e pesquisa as entradas do catálogo `REPOS-GITHUB-GRATUITOS.md` (531 referências) sob demanda. Os catálogos permanecem no disco; não são inseridos integralmente em cada prompt, o que reduz contexto e atraso.

## Iniciar

No PowerShell, a partir desta pasta:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\Start-LocalAI.ps1
```

O comando inicia a API em `127.0.0.1:8765` e o preview estático em `127.0.0.1:8766`, sem reiniciar Ollama nem a Open WebUI. O log fica em `work/`. Confirme em `http://127.0.0.1:8765/health`.

Para testar o roteamento automático no navegador, abra `http://127.0.0.1:8766/roteador-ia/`. A página mostra a rota, o modelo, a confiança e as pontuações por tipo de pedido.

## Conectar na Open WebUI

1. Abra `http://127.0.0.1:8080` e entre como administrador.
2. Acesse **Admin Panel → Settings → Integrations → OpenAPI Servers** (os rótulos podem variar com a versão).
3. Adicione `http://127.0.0.1:8765` como servidor OpenAPI e salve.
4. Em um chat novo, habilite o servidor/ferramentas no seletor de ferramentas. Confirme que aparecem `search_project_catalog`, `read_project_skill`, `read_repository_catalog`, `search_github_repositories` e ferramentas de site.

OpenAPI restringe a integração aos endpoints documentados; não importa código Python arbitrário para dentro do processo da Open WebUI. Mantenha os serviços em `127.0.0.1`; não publique as portas na rede. A conexão OpenAPI previamente cadastrada não foi verificada pelo backend neste ambiente; a ferramenta nativa acima é a integração funcional atual. Se a Open WebUI for movida para contêiner, ajuste/mapeie o caminho absoluto `ROOT` no código da ferramenta.

## Seleção automática de modelo

O modelo **Jarvis Automático** está configurado como padrão para novos chats. O Router Models nativo envia as condições para `POST http://127.0.0.1:8765/decisions`; o roteamento usa regras locais de intenção e escolhe o agente sem uma inferência de classificação adicional. Pesquisa e análise usam `gemma4:e4b`; programação usa `qwen3:4b`; pedidos diretos também usam Gemma para preservar a qualidade factual. Solicitações ambíguas usam Gemma como padrão.

O seletor do chat também permite escolher manualmente outro modelo. Chats já existentes podem continuar fixados ao modelo anterior; abra um chat novo e escolha **Jarvis Automatico** para usar o roteador. Não alterei o banco de memória nem a configuração de embeddings existente.

## O que o agente pode consultar/fazer

- Pesquisar os metadados e conteúdo de todas as skills locais e ler uma skill específica.
- Pesquisar as referências locais de repositórios.
- Pesquisar repositórios públicos via GitHub REST, comparando estrelas, forks, licença e data de atualização. A issue mais comentada é apresentada como uma métrica separada, não como total de comentários do projeto. `GITHUB_TOKEN` é opcional e deve ser configurado no ambiente do serviço para aumentar a cota; tokens nunca devem ser colados em conversas.
- Criar e atualizar sites estáticos apenas em `outputs/sites/<slug>`, com preview somente leitura separado.

O serviço não clona nem executa repositórios encontrados. A licença é indicada para revisão, e instruções de README/issues são dados externos não confiáveis. O acesso à API pública do GitHub envia apenas a consulta de busca; não inclui os arquivos locais do usuário.

## Verificação

```powershell
Invoke-RestMethod http://127.0.0.1:8765/health
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8765/project/search -ContentType 'application/json' -Body '{"query":"site creation CAD construction BIM","limit":5}'
```

As pesquisas consultam o índice no momento da chamada; não carregue todos os playbooks no prompt do modelo.

## Jarvis Desktop

Para o Jarvis, use o servidor MCP stdio local `jarvis_project_mcp.py`; ele evita depender de uma conexão HTTP do backend. `Install-Jarvis.ps1` instala o SDK MCP pinado e grava o caminho absoluto do Python isolado na configuração do Jarvis. Consulte `JARVIS-INTEGRACAO.md` e `JARVIS-PROMPT-INICIAL.md`.

O Jarvis já está instalado e o servidor MCP foi validado: as sete ferramentas aparecem no protocolo e a busca do catálogo retornou as 150 skills. O servidor OpenAPI desta página permanece inacessível pelo backend do Open WebUI quando ambos estão em ambientes de rede isolados. Não exponha a API local para resolver isso sem autenticação/revisão de firewall.
