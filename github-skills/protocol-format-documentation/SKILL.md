---
name: protocol-format-documentation
description: Reconstruir protocolo de comunicacao em ambiente autorizado para interoperabilidade.
---

# protocol format documentation

Use esta skill quando o pedido envolver reconstruir protocolo de comunicacao em ambiente autorizado para interoperabilidade.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Capture somente trafego proprio/de laboratorio; documente framing, tipos e estados observados; sanitize payloads; implemente parser seguro e limitado; nao transmitir mensagens de teste a servicos alheios.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Nao escaneie, intercepte ou manipule comunicacao de terceiros; evite coleta de dados pessoais.

## Conferencia

- Reproduza parsing em traces controlados e mostre campos desconhecidos como desconhecidos.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

