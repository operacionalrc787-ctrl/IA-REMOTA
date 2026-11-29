---
name: social-publishing-automation
description: Planejar, criar, adaptar, agendar e publicar conteúdo social mediante pedido explícito do usuário.
---

# Automação de publicação social

Use para transformar um pedido em conteúdo adaptado por canal e, quando solicitado, agendar/publicar em contas autorizadas.

1. Identifique redes, objetivo, público, formato, mídia, idioma, horário e links/CTA fornecidos. Não invente fatos, ofertas ou métricas.
2. Prepare versões por plataforma e valide dimensões, limites, links, legenda e mídia antes de enviar.
3. Para publicar ou agendar, use as APIs oficiais e OAuth das contas conectadas. Um pedido explícito do usuário para publicar/agendar autoriza somente o conteúdo, canais e horário que ele especificou. Sem suporte oficial ou acesso aprovado, entregue rascunho pronto para publicação manual.
4. Respeite permissões, revisão de aplicativo, limites, políticas e consentimento da plataforma. Nunca use scraping, endpoints privados, automação de login ou rotas para contornar uma restrição.
5. Guarde tokens fora do repositório e dos logs; use armazenamento de credenciais local. Não envie mídia privada a serviços externos sem autorização.
6. Registre status de cada canal separadamente; uma falha em uma rede não deve fazer repetir um post que já foi publicado em outra.

## Conclusão

Informe conteúdo, canais, horário e estados retornados pela API. Nunca diga que publicou quando apenas criou um rascunho ou recebeu um job pendente.
