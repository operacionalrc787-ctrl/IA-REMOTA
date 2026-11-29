---
name: tabular-format-interoperability
description: Converter entre XLSX, XLSM, XLS, ODS, CSV, TSV, JSON, XML, HTML, DBF e Parquet quando as ferramentas locais suportarem.
---

# tabular format interoperability

Use este playbook quando o trabalho corresponder a: converter entre xlsx, xlsm, xls, ods, csv, tsv, json, xml, html, dbf e parquet quando as ferramentas locais suportarem.

## Fluxo

1. Entenda objetivo, arquivos, ambiente, formatos e restricoes de custo antes de mudar o projeto.
2. Liste o que cada formato preserva; use LibreOffice para conversoes de formatos de planilha, pandas/polars para dados tabulares e bibliotecas especificas para legado; nao prometa preservar formulas, macros ou estilos ao converter para texto.
3. Preserve originais, dados, stack e decisoes ja tomadas; explique qualquer suposicao que altere o resultado.
4. Prefira ferramentas locais e gratuitas de codigo aberto. Nao torne o resultado dependente de assinatura, creditos pagos ou API paga; se um recurso depender disso, proponha alternativa gratuita antes de integrar.

## Conferencia

- Registre perdas esperadas e valide contagem, tipos, caracteres, datas e amostra de valores no formato final.
- Informe formatos de entrada e saida, limites de compatibilidade e verificacoes que realmente foram feitas.

