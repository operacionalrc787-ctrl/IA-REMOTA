---
name: construction-5d-bim-planning
description: Planejar fluxos BIM 4D/5D com cronograma, quantitativos, custos e proveniência rastreável.
---

# BIM 4D/5D, engenharia civil e construção

Use IFC/BIM e ferramentas abertas quando couberem, por exemplo IfcOpenShell/Bonsai, FreeCAD, OpenProject, OR-Tools e ferramentas de quantity takeoff. Confirme o contexto do projeto e a unidade monetária.

1. Preserve o modelo fonte e registre versão do IFC/CAD, sistema de coordenadas, unidade, classificação, níveis, work breakdown structure (WBS) e calendário de trabalho.
2. Extraia quantitativos por elemento/classificação com fonte e regra visíveis. Não invente preços unitários, produtividades, relações de precedência ou calendário; marque dados fornecidos e hipóteses.
3. Relacione objetos BIM a atividades/IDs da WBS e dependências para simular sequência 4D. Para 5D, associe quantidades a códigos de custo, recursos, moeda, data-base e revisão.
4. Mantenha trilha de auditoria entre elemento, quantidade, atividade, item de custo e total. Preserve a origem e permita reconciliação com orçamento/cronograma existentes.
5. Valide totais por amostra independente, elementos sem classificação, duplicatas, unidades inconsistentes e mudanças entre revisões. Exporte dados abertos quando possível (IFC, CSV/XLSX, BCF, formatos de cronograma).
6. Trate o resultado como apoio de planejamento; não declare orçamento contratual, conformidade de obra ou segurança estrutural sem revisão dos profissionais responsáveis.

## Entrega

Liste modelo e revisão, convenções, fontes de custo, hipóteses, itens não mapeados, verificações realmente feitas e formatos gerados.
