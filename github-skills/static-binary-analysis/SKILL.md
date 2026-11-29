---
name: static-binary-analysis
description: Analisar estaticamente binario autorizado sem executa-lo.
---

# static binary analysis

Use esta skill quando o pedido envolver analisar estaticamente binario autorizado sem executa-lo.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Comece por cabecalhos, secoes, strings, imports, exports e recursos; formule perguntas estreitas; correlacione achados com referencias cruzadas; registre limites de simbolos ausentes.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Limite-se a analise defensiva e interoperabilidade autorizada; nao extraia segredos ou credenciais.

## Conferencia

- Cite enderecos/offsets e fonte do achado; diferencie observacao de inferencia.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

