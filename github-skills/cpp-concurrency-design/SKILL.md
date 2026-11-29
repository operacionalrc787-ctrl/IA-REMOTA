---
name: cpp-concurrency-design
description: Projetar concorrencia C++ sem data races nem deadlocks.
---

# cpp concurrency design

Use esta skill quando o pedido envolver projetar concorrencia c++ sem data races nem deadlocks.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Determine ownership entre threads; prefira message passing ou sincronizacao local; defina ordem de locks; use atomics somente com modelo de memoria compreendido.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

undefined

## Conferencia

- Analise ciclo de vida, cancelamento e shutdown; use ThreadSanitizer quando toolchain suportar.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

