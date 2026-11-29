# Jarvis no Agenda IA (Windows)

## O que foi preparado

- Jarvis desktop **v2.9.0 Windows x64** compilado localmente com a interface holográfica ciano e instalado para o usuário em `%LOCALAPPDATA%\Programs\Jarvis-Holographic`. A cópia do projeto fica em `tools/jarvis/2.9.0-cyan-hud`. `Start-Jarvis.ps1` prioriza a instalação por usuário, depois a cópia do projeto, a versão oficial em `tools/jarvis/2.9.0` e por fim `%ProgramFiles%\Jarvis`. A compilação local não possui assinatura Authenticode.
- O modelo de configuração fica em `tools/jarvis/config/config.json`. O perfil pessoal mantém o banco de memória e os embeddings existentes. O perfil otimizado usa `gemma4:e4b` para respostas e pesquisa, reduz chamadas auxiliares em pedidos simples e fala em português brasileiro com Piper `pt_BR-faber-medium`.
- Ollama local em `127.0.0.1:11434`, modelo de conversa `gemma4:e4b`, modelo rápido `qwen3.5:0.8b` para seleção de ferramentas e embeddings `nomic-embed-text`; modelos e dados existentes foram mantidos.
- Escuta contínua local da palavra de ativação `Jarvis`: diga “Jarvis” e faça o pedido, sem apertar o botão de áudio. A configuração do projeto usa Whisper `medium`/faster-whisper com dispositivo `auto` e int8; o log enviado confirmou que `medium` carregou em CUDA. O ditado manual usa `Ctrl+Win`.
- Fala local com Piper em português do Brasil, voz `pt_BR-faber-medium`, taxa de 185 palavras/minuto e velocidade ajustada para fala natural. O modelo ONNX e sua configuração são instalados dentro de `tools/jarvis/models/piper/`.
- O modelo Whisper pode baixar seus pesos na primeira inicialização de voz; a fala usa o modelo Piper local configurado. O Windows ainda pode solicitar permissão de microfone.
- MCP stdio `agenda_ia_project` com busca sob demanda nas 150 skills e 531 referências, leitura de skills, pesquisa REST pública do GitHub e criação/atualização de sites em `outputs/sites/`.
- Prompt inicial em `JARVIS-PROMPT-INICIAL.md`.

O Jarvis v2.9.0 foi escolhido por ter cliente Ollama/MCP, Windows x64 e suporte a planejamento de tarefas. O perfil de chat usa o modelo local Qwen 4B com instrução em português brasileiro, e o Qwen 0.8B fica disponível para tarefas rápidas e roteamento.

## Instalar/atualizar

O script oficial baixa o ZIP da release, valida SHA-256 e extrai apenas para a pasta do projeto; prepara um ambiente isolado com o SDK oficial Python MCP 1.30.0 e gera a configuração inicial sem sobrescrever uma configuração existente:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\Install-Jarvis.ps1
Set-ExecutionPolicy -Scope Process Bypass
.\Install-Jarvis-Voice.ps1
```

O instalador de voz usa a revisão fixada do repositório Piper Voices e verifica os hashes do modelo e do arquivo `.json` antes de guardá-los no projeto.

Para iniciar a interface:

```powershell
.\Start-Jarvis.ps1
```

O primeiro uso precisa de permissão de microfone no Windows; conceda-a no próprio Windows para usar a entrada por voz. O modo sem botão depende de Jarvis estar aberto e mostrar o estado **Listening**; diga “Jarvis” para iniciar a interação. O ditado manual usa `Ctrl+Win` enquanto grava e outra vez para parar. O Whisper `medium` pode baixar os pesos na primeira utilização; o Piper fala em pt-BR com voz Faber. O Ollama que já estava rodando não é reiniciado.

Se Jarvis já estiver em execução, feche essa instância antes de usar `Start-Jarvis.ps1`; variáveis de ambiente não alteram um processo já aberto. O script verifica a instalação, o MCP e os caminhos do Python antes de iniciar, e mostra qual configuração, modelo e servidor foram selecionados.

## Usar

Na primeira conversa, cole o conteúdo de `JARVIS-PROMPT-INICIAL.md`. O Jarvis upstream mantém seu prompt-base interno e não oferece um campo suportado na configuração JSON para substituir o system prompt; por isso, o arquivo é um prompt de sessão para fornecer o contexto e o formato de resposta do Agenda IA. Ele não altera os pesos do modelo. Peça uma tarefa concreta, por exemplo: “Jarvis, pesquise as melhores skills deste projeto para criar um site de engenharia civil, leia a skill e gere o site de apresentação.” Para pesquisa online de GitHub, peça explicitamente a consulta.

O MCP é iniciado pelo próprio Jarvis por stdio; não abre porta de rede. `Start-Jarvis.ps1` prefere o perfil pessoal quando ele já contém `agenda_ia_project`; caso contrário usa `tools/jarvis/config/config.json`. Ele valida o executável Python e o script MCP, e avisa se outra instância já estiver aberta. Os arquivos dos sites ficam em `outputs/sites`, e o preview local usa o serviço da porta `8766` (`.\Start-LocalAI.ps1` inicia API e preview do projeto).

## Licença e privacidade

O repositório `isair/jarvis` oferece licença própria, **somente não comercial**: uso pessoal, educacional e de pesquisa é permitido; cópias/derivações devem manter esses termos. Não é licença OSI. O release ZIP teve SHA-256 validado contra a API oficial do GitHub, mas `Jarvis.exe` não tem assinatura Authenticode. O software pode fazer chamadas de rede quando usar web search, GitHub ou baixar modelos. A memória configurada localmente pode conter conteúdo das conversas.

O MCP deste projeto não clona nem executa repositórios encontrados. O único acesso de escrita exposto ao Jarvis é criar/atualizar quatro arquivos estáticos em `outputs/sites/<slug>`. O GitHub recebe consultas públicas de busca quando essa ferramenta é chamada; não recebe arquivos locais.
