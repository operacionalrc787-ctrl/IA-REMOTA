---
name: ghidra-decompilation-workflow
description: Organizar analise de binario autorizado no Ghidra.
---

# ghidra decompilation workflow

Use esta skill quando o pedido envolver organizar analise de binario autorizado no ghidra.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Importe uma copia com arquitetura correta; reveja auto-analise e strings; nomeie funcoes/tipos conforme evidencia; use referencias cruzadas e comentarios; exporte achados sem alterar o original.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Use Ghidra em alvo proprio, autorizado ou CTF; nao transforme a analise em bypass de protecao.

## Conferencia

- Reabra o projeto e verifique nomes, tipos, offsets e trilha de evidencias.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

