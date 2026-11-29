---
name: cpp-parsing-and-serialization
description: Implementar parsers e serializacao C++ robustos contra dados malformados.
---

# cpp parsing and serialization

Use esta skill quando o pedido envolver implementar parsers e serializacao c++ robustos contra dados malformados.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Defina formato, limites de tamanho e encoding; valide antes de alocar; use leitura incremental quando adequado; separe parse de validacao semantica.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

undefined

## Conferencia

- Teste truncamento, overflow, campos ausentes e round-trip com dados conhecidos; nao continue apos erro.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

