---
name: macho-executable-analysis
description: Compreender estrutura Mach-O e componentes de aplicativos Apple autorizados.
---

# macho executable analysis

Use esta skill quando o pedido envolver compreender estrutura mach-o e componentes de aplicativos apple autorizados.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Identifique fat/universal slices, load commands, segmentos, imports e assinaturas; selecione arquitetura correta; relacione bundle e executaveis componentes.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Nao remova assinatura, DRM ou controles de acesso de produtos de terceiros.

## Conferencia

- Registre slice, UUID e caminho; diferencie observacao estatica de comportamento executado.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

