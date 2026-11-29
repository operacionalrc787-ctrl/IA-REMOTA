---
name: custom-file-format-reconstruction
description: Documentar formato binario proprio ou autorizado a partir de amostras validas.
---

# custom file format reconstruction

Use esta skill quando o pedido envolver documentar formato binario proprio ou autorizado a partir de amostras validas.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Colete multiplas amostras conhecidas; compare bytes, tamanhos, checksums e campos variaveis; proponha schema versionado; escreva parser read-only e casos de teste.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Nao use a tecnica para remover restricoes ou decifrar conteudo de terceiros sem autorizacao.

## Conferencia

- Parser deve round-trip campos conhecidos ou rejeitar dados inconsistentes sem corromper fonte.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

