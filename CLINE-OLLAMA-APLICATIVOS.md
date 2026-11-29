# Agente de programação local: Cline + Ollama

## O que foi escolhido

Cline é um agente gratuito e de código aberto para VS Code. Ele pode ler e editar arquivos, executar comandos e interagir com o navegador, solicitando aprovação das ações. Ele usa o Ollama local como provedor de modelo. O código deste projeto já tem `AGENTS.md` e `.agents/skills/`; as versões atuais do Cline reconhecem esses padrões e carregam as skills do projeto.

- Cline: https://github.com/cline/cline (Apache-2.0)
- Instalação oficial: https://cline.bot/install
- Guia Ollama + Cline: https://github.com/ollama/ollama/blob/main/docs/integrations/cline.mdx
- Skills Agent Skills: https://agentskills.io/

O Cline é o executor de tarefas de código; as skills são instruções que especializam o fluxo. Não são vários modelos fundidos num só.

## Instalação no Windows

1. Instale o Visual Studio Code, se ainda não estiver instalado: https://code.visualstudio.com/.
2. No VS Code, abra Extensions (`Ctrl+Shift+X`), procure **Cline** e instale a extensão publicada pelo projeto Cline.
3. Abra a pasta raiz do projeto, onde está o arquivo README.md.
4. Abra Cline > configurações de API e selecione **Ollama**.
5. Endereço: `http://localhost:11434`; modelo: `qwen3-4b-local`.
6. Em Cline, mantenha revisão/aprovação de edições e comandos habilitada. Comece pedindo para ele explicar o plano e listar os arquivos que pretende alterar.

No PowerShell, confirme primeiro que o Ollama está ativo e que o modelo existe:

```powershell
ollama list
ollama run qwen3-4b-local
```

Saia do chat Ollama com `/bye` ou `Ctrl+D`; o serviço local deve continuar disponível. Se o comando `code` estiver no PATH, a extensão também pode ser instalada pelo terminal:

```powershell
code --install-extension saoudrizwan.claude-dev
```

Se esse ID não for aceito, instale pelo Marketplace dentro do VS Code usando o nome **Cline**.

## Limites do modelo atual

`qwen3-4b-local` é um modelo pequeno para um agente que precisa planejar, editar vários arquivos e chamar ferramentas. Experimente tarefas curtas primeiro. Se ele não escolher ferramentas corretamente, repetir passos ou perder contexto, pare a tarefa e use um modelo de programação local maior que caiba na RAM/VRAM disponível. O computador informado tem 16 GB de RAM; não aumente o contexto sem observar consumo e velocidade. A compatibilidade e os nomes disponíveis mudam; confira `ollama list` e as instruções atuais do Cline antes de trocar.

## Criar, executar e publicar aplicativos

- Para um aplicativo novo, peça primeiro um plano, a stack e os arquivos-alvo; depois aprove uma etapa por vez.
- Para visualizar no computador, use o comando de desenvolvimento da stack e mantenha o servidor em `localhost`.
- Para publicar site estático, GitHub Pages é uma opção sem custo para repositórios públicos, sujeito aos termos e limites atuais do GitHub: https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site.
- Aplicações com backend, banco de dados ou acesso remoto precisam de hospedagem, autenticação e configuração de firewall. Não exponha Ollama ou Open WebUI diretamente à internet.
- Não coloque senhas, tokens ou dados privados nos prompts nem no repositório.

## Skills selecionadas

Este projeto passa a incluir `application-development-workflow`, que coordena planejamento, escolha de stack, implementação, revisão, execução local e implantação. Use junto das skills específicas existentes, por exemplo `frontend-ui-engineering`, `api-contract-implementation`, `python-project-architecture`, `modern-cpp-architecture`, `ci-cd-and-automation` e `security-and-hardening`. As novas skills locais em `.agents/skills/` e suas referências canônicas em `github-skills/` cobrem publicação social, CAD/BIM, transcrição local, dublagem, Spotify e integração de projetos.

Nos aplicativos deste workspace, use `android-package-analysis` para inspecionar, modificar, reconstruir e assinar APKs de teste. Nos jogos do projeto, implemente cheats de depuração diretamente no código, como recursos, níveis, câmera ou controle do tempo. O usuário é responsável por executar os testes. Em jogos de terceiros, limite-se a mods oficialmente permitidos; não crie cheats nem contorne DRM, anti-cheat, assinatura ou outras proteções. Para Godot, a Developer Console da Godot Asset Library declara licença MIT, exige Godot 4.5 e está marcada como instável nesta consulta; ela não foi instalada nem copiada para este projeto.

Para publicar em redes, use APIs oficiais e solicite somente os acessos aprovados pela plataforma. A skill de transcrição processa mídia localmente; clonagem de voz exige autorização. O Spotify fica limitado às interfaces oficiais e não fornece áudio para sincronização em vídeos.
