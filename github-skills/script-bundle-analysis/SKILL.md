---
name: script-bundle-analysis
description: Compreender scripts empacotados/minificados de aplicacao autorizada.
---

# script bundle analysis

Use esta skill quando o pedido envolver compreender scripts empacotados/minificados de aplicacao autorizada.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Preserve original e hash; identifique source maps, modulos e recursos; formate copia para leitura; relacione chamadas e dependencias; trate mapas de fonte como potencialmente sensiveis.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Alvo deve ser proprio, autorizado ou material de laboratorio; nao extrair tokens/cookies de terceiros.

## Conferencia

- Cite arquivo, linha/offset ou modulo; evite alegar que nome/strings provam comportamento.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

