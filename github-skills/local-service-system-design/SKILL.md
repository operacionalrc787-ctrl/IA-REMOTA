---
name: local-service-system-design
description: Projetar servicos locais de longa duracao para Windows/Linux sem dependencia de nuvem paga.
---

# local service system design

Use esta skill quando o pedido envolver projetar servicos locais de longa duracao para windows/linux sem dependencia de nuvem paga.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Defina limites de processo, configuracao, logs e health checks; mantenha binding local por padrao; planeje restart e shutdown; isole acesso a filesystem e rede.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

undefined

## Conferencia

- Confirme portas, permissoes, logs rotacionados e modo offline; qualquer exposicao remota requer autenticacao e firewall.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

