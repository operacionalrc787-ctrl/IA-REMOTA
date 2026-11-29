---
name: application-development-workflow
description: Planejar, criar, modificar, executar localmente e preparar implantação de aplicativos com ferramentas gratuitas.
---

# Fluxo de desenvolvimento de aplicativos

Use com um agente de código que tenha acesso explícito à pasta do projeto. Skill é orientação; não instala dependências, não dá permissões e não publica sozinha.

## Fluxo

1. Leia `AGENTS.md`, README, estrutura e skills específicas relevantes. Identifique se é site, API, desktop, mobile, automação ou jogo.
2. Converta o pedido em objetivo, público, requisitos, restrições, critérios de aceite e perguntas em aberto. Não invente regras de negócio.
3. Preserve a stack existente. Para projeto novo, compare opções gratuitas e open source compatíveis com Windows e com o hardware; explique custos recorrentes, licenças, limitações e necessidade de rede.
4. Proponha etapas pequenas e arquivos a tocar. Preserve dados, segredos, funcionalidades existentes e compatibilidade. Não execute comandos destrutivos sem autorização específica.
5. Implemente a menor fatia funcional, com validação de entrada, estados de erro, acessibilidade e segurança adequadas à stack.
6. Inspecione o diff e dependências. Execute apenas verificações solicitadas ou necessárias pelo usuário e descreva exatamente o resultado; nunca alegue teste não realizado.
7. Para preview local, vincule o servidor a `localhost` por padrão. Para publicação, documente destino, pré-requisitos, segredos, custos/limites e rollback; exija confirmação explícita antes de publicar ou expor serviço externamente.

## Regras para agente local

- Prefira Ollama local quando os dados não devem sair do computador.
- Use `.agents/skills/` e `AGENTS.md` do workspace; confirme no agente escolhido que esses arquivos foram carregados.
- Mantenha aprovação humana para alterações e comandos do terminal. Revise arquivos criados, dependências e alterações de configuração.
- Não cole chaves ou credenciais em prompts, logs, arquivos de exemplo ou frontend.
- Se um modelo pequeno falhar com chamadas de ferramentas ou tarefas longas, reduza o escopo ou escolha modelo local compatível; não simule que concluiu.

## Entrega

Resuma o que foi implementado, arquivos relevantes, como executar localmente, verificações realmente feitas e pendências de publicação.
