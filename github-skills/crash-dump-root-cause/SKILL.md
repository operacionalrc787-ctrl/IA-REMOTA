---
name: crash-dump-root-cause
description: Investigar crash dumps de software proprio com evidencias simbolizadas.
---

# crash dump root cause

Use esta skill quando o pedido envolver investigar crash dumps de software proprio com evidencias simbolizadas.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Confirme build, PDB/DWARF e arquitetura; identifique thread/stack e excecao; percorra chamadas e variaveis validas; compare com fonte do mesmo commit.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Remova dados pessoais do dump e nao compartilhe tokens ou memoria sensivel.

## Conferencia

- Reporte primeira falha observavel, stack e hipoteses; diferencie causa raiz comprovada de sintoma.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

