---
name: spreadsheet-import-export-pipelines
description: Planejar importacao/exportacao repetivel entre planilha, CSV e sistemas locais.
---

# spreadsheet import export pipelines

Use este playbook quando o trabalho corresponder a: planejar importacao/exportacao repetivel entre planilha, csv e sistemas locais.

## Fluxo

1. Entenda objetivo, arquivos, ambiente, formatos e restricoes de custo antes de mudar o projeto.
2. Documente esquema, tipo, chave e encoding; valide antes de carregar; produza log de rejeicoes; torne operacao repetivel sem alterar origem.
3. Preserve originais, dados, stack e decisoes ja tomadas; explique qualquer suposicao que altere o resultado.
4. Prefira ferramentas locais e gratuitas de codigo aberto. Nao torne o resultado dependente de assinatura, creditos pagos ou API paga; se um recurso depender disso, proponha alternativa gratuita antes de integrar.

## Conferencia

- Compare registros lidos, aceitos e rejeitados; confirme que exportacao pode ser reimportada.
- Informe formatos de entrada e saida, limites de compatibilidade e verificacoes que realmente foram feitas.

