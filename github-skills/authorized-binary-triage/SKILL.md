---
name: authorized-binary-triage
description: Fazer triagem inicial de binarios sob autorizacao, CTF ou laboratorio.
---

# authorized binary triage

Use esta skill quando o pedido envolver fazer triagem inicial de binarios sob autorizacao, ctf ou laboratorio.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Confirme propriedade/autorizacao; preserve hash, tamanho, origem e plataforma; identifique formato/arquitetura com ferramentas locais como file, Detect It Easy ou Ghidra; nao execute o arquivo na triagem inicial.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Use apenas alvo proprio, autorizado ou laboratorio/CTF. Nao execute amostras desconhecidas fora de VM descartavel e sem rede.

## Conferencia

- Produza inventario com evidencias, hipotese separada e proximo passo seguro.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

