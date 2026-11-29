---
name: firmware-image-inventory
description: Catalogar imagens de firmware de dispositivos proprios ou de laboratorio.
---

# firmware image inventory

Use esta skill quando o pedido envolver catalogar imagens de firmware de dispositivos proprios ou de laboratorio.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Registre modelo, versao e hash; verifique container e particoes com ferramentas abertas como binwalk; extraia em pasta isolada somente para leitura; identifique sistemas de arquivos.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Somente firmware autorizado; nao use resultado para acessar dispositivos ou redes sem permissao.

## Conferencia

- Mantenha mapa de offsets, particoes e componentes e preserve imagem original.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

