---
name: single-player-game-mods
description: Criar cheats de depuração e mods para jogos próprios do projeto; em jogos de terceiros, somente mods oficialmente permitidos.
---

# Mods e comandos de depuração para jogos

## Escopo permitido

Nos jogos deste workspace, crie cheats de depuração e ferramentas internas de teste diretamente no código. Para jogos de terceiros, trabalhe somente com mods oficialmente suportados e permitidos pelo desenvolvedor; não crie cheats. Se o artefato for externo ao workspace e a autorização não estiver clara, peça contexto antes de alterá-lo.

## Abordagem preferida

1. Identifique engine, versão, formato do projeto, política de mods e objetivo. Em jogo próprio, prefira código-fonte, SDK, console de desenvolvedor e comandos de teste; para jogo de terceiros, use apenas SDK, plugin API e formatos oficialmente documentados.
2. Preserve cópia original e saves; faça backup antes de converter ou editar dados.
3. Nos jogos deste projeto, implemente cheats de depuração no código da aplicação (por exemplo, menu de debug, comando para recursos/nível, câmera livre ou congelar tempo), identificando-os como ferramentas de teste.
4. Para mods, use carregadores e APIs documentados pelo jogo, respeitando licença, termos e créditos. Separe mod dos arquivos originais e registre como desinstalar.
5. Valide em cópia offline/teste, sem conta, rede ou credenciais desnecessárias. Registre versão, arquivos alterados e comportamento observado.
6. Não crie cheats para jogos de terceiros nem contorne DRM, anti-cheat, assinatura, controles de acesso ou outras proteções.

## Alternativas seguras

- Use modo criativo, console/debug oficial ou dificuldade/modificadores oferecidos pelo próprio jogo.
- Para aprender, construa um protótipo de jogo próprio e crie comandos de debug nele. Godot é uma engine gratuita/open source sob MIT; preserve os avisos de licença ao redistribuir a engine.
- Para Godot, a Developer Console de jitspoe declara MIT e oferece comandos/cvars para depuração de jogo próprio. A página atual indica Godot 4.5 mínimo e versão marcada como instável; avalie compatibilidade e revise o código antes de incorporá-la. Este projeto apenas referencia o addon, sem copiar nem instalar seu código.

## Entrega

Relate engine/versão, arquivos afetados e como ativar/desativar o recurso. Identifique cheats como depuração dos jogos do próprio projeto; o usuário executa os testes.
