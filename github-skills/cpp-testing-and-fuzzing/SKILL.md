---
name: cpp-testing-and-fuzzing
description: Criar testes e fuzzing para componentes C++ proprios.
---

# cpp testing and fuzzing

Use esta skill quando o pedido envolver criar testes e fuzzing para componentes c++ proprios.

## Fluxo

1. Confirme escopo, ambiente, versoes e autorizacao aplicavel antes de tocar em artefatos.
2. Escolha testes unitarios/integracao; crie corpus minimo e invariantes; use libFuzzer/AFL++ somente em parser proprio ou alvo autorizado; limite recursos e guarde reproducoes de falhas.
3. Preserve os originais, dados, toolchain e contratos existentes; marque claramente observacoes, hipoteses e limites.
4. Prefira ferramentas locais, gratuitas e de codigo aberto. Nao torne a solucao dependente de assinatura, creditos ou API paga; informe limites de versoes e licencas.

## Limites de uso

undefined

## Conferencia

- Reproduza cada bug como regression test e rode sanitizers se houver suporte.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

