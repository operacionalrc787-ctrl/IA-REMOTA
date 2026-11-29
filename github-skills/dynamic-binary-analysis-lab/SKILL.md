---
name: dynamic-binary-analysis-lab
description: Executar binarios proprios ou de laboratorio em ambiente controlado para observar comportamento.
---

# dynamic binary analysis lab

Use esta skill quando o pedido envolver executar binarios proprios ou de laboratorio em ambiente controlado para observar comportamento.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Defina hipotese e snapshot reversivel; use VM isolada sem dados pessoais, credenciais ou rede; monitore processos, arquivos e chamadas; desligue e reverta o ambiente ao final.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

Nao execute alvo desconhecido na maquina principal nem conecte laboratorio a rede de terceiros.

## Conferencia

- Registre versao do SO, configuracao, evento observado e limitações de reproducao.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

