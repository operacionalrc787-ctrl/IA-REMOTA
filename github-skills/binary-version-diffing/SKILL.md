---
name: binary-version-diffing
description: Comparar builds autorizados para explicar mudancas entre versoes.
---

# binary version diffing

Use esta skill quando o pedido envolver comparar builds autorizados para explicar mudancas entre versoes.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Valide origem e arquitetura dos arquivos; normalize simbolos/relocations quando adequado; compare hashes, secoes, funcoes e strings; relacione diff a changelog ou fonte.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Nao use diff para criar cracks, bypasses ou cheats.

## Conferencia

- Liste mudancas com enderecos e limitacoes; verifique se build repetivel explica diferencas.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

