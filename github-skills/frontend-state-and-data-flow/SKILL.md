---
name: frontend-state-and-data-flow
description: Escolher onde manter estado e como dados fluem na interface.
---

# frontend state and data flow

Use este playbook quando o trabalho corresponder a: escolher onde manter estado e como dados fluem na interface.

## Fluxo

1. Entenda objetivo, arquivos, ambiente, formatos e restricoes de custo antes de mudar o projeto.
2. Separe estado local, URL e dados remotos; derive valores em vez de duplicar; descreva estados carregando, vazio, sucesso e erro; sincronize filtros com URL quando isso ajudar.
3. Preserve originais, dados, stack e decisoes ja tomadas; explique qualquer suposicao que altere o resultado.
4. Prefira ferramentas locais e gratuitas de codigo aberto. Nao torne o resultado dependente de assinatura, creditos pagos ou API paga; se um recurso depender disso, proponha alternativa gratuita antes de integrar.

## Conferencia

- Verifique navegacao voltar/avancar, atualizacao de dados e consistencia entre componentes.
- Informe formatos de entrada e saida, limites de compatibilidade e verificacoes que realmente foram feitas.

