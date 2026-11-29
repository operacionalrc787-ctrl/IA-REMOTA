---
name: elf-executable-analysis
description: Inspecionar arquivos ELF Linux autorizados e suas ligacoes.
---

# elf executable analysis

Use esta skill quando o pedido envolver inspecionar arquivos elf linux autorizados e suas ligacoes.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Revise headers, segments, sections, dynamic symbols, relocations e notas; confirme arquitetura e ABI; use readelf/objdump e ferramenta de decompilacao como apoio.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Use em auditoria propria, compatibilidade, pesquisa autorizada ou CTF.

## Conferencia

- Relacione endereco virtual e offset em arquivo; registre simbolos e dependencias ausentes.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

