---
name: symbols-and-debug-info
description: Usar simbolos, PDB, DWARF e mapas de link para explicar um binario proprio.
---

# symbols and debug info

Use esta skill quando o pedido envolver usar simbolos, pdb, dwarf e mapas de link para explicar um binario proprio.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Localize arquivos de simbolos correspondentes por build-id/hash; confirme correspondencia; carregue simbolos no depurador; associe enderecos a fonte sem presumir que simbolos estao completos.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

So use arquivos de simbolos que o usuario pode acessar; nao procure credenciais ou dados pessoais.

## Conferencia

- Verifique build-id, caminho, arquitetura e funcao mapeada; proteja simbolos privados.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

