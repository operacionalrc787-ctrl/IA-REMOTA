---
name: pe-executable-analysis
description: Inspecionar estrutura PE de executaveis e DLLs Windows autorizados.
---

# pe executable analysis

Use esta skill quando o pedido envolver inspecionar estrutura pe de executaveis e dlls windows autorizados.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Leia DOS/PE headers, sections, imports, exports, resources, relocations e assinatura; compare alinhamento em disco/memoria; use parsers mantidos e sem executar o alvo.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Analise estatica autorizada; nao produza payload, evasao ou bypass de protecao.

## Conferencia

- Reporte offsets/RVAs e anomalias com contexto; nao classifique malware apenas por uma string.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

