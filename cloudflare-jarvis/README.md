# Jarvis Cloud

Versão web do Jarvis para Cloudflare Workers. A interface e a API rodam no Worker, e a inferência usa Cloudflare Workers AI. O computador pessoal não hospeda este serviço.

Esta versão não é o executável Windows. Ela não acessa o Ollama, microfone, histórico/memória do Jarvis Desktop nem os servidores MCP locais. As conversas ficam na memória da aba e são perdidas ao recarregar a página.

## Segurança e dados

- A tela exige uma senha configurada no secret APP_PASSWORD.
- COOKIE_SECRET assina sessões seguras em cookie HttpOnly, Secure e SameSite=Strict.
- As mensagens enviadas pelo usuário são processadas pela Cloudflare Workers AI.
- A aplicação não grava o conteúdo das conversas em banco nem em logs próprios.
- Não coloque segredos ou dados sensíveis nos arquivos publicados.
- Use uma senha longa, exclusiva e difícil de adivinhar.
- O endpoint público não deve ser compartilhado sem revisar acesso, limites e políticas de uso da sua conta.

## Publicação automatizada

O fluxo GitHub Actions em .github/workflows/deploy-jarvis-cloud.yml implanta o Worker quando mudanças em cloudflare-jarvis/ chegam à branch main, ou quando você inicia manualmente o fluxo Actions. É necessário configurar estes secrets no repositório GitHub:

- CLOUDFLARE_API_TOKEN — token restrito à conta/Worker Jarvis Cloud com permissão de implantar Workers. Para o primeiro deploy, o Worker precisa existir ou o token precisa ter permissão para criá-lo.
- CLOUDFLARE_ACCOUNT_ID — identificador da conta Cloudflare.
- APP_PASSWORD — senha escolhida para entrar no Jarvis.
- COOKIE_SECRET — segredo aleatório com pelo menos 32 bytes, usado para assinar cookies.

Nunca grave esses valores no código, no Wrangler ou em um arquivo versionado. Cadastre-os em Settings > Secrets and variables > Actions no repositório. O fluxo envia APP_PASSWORD e COOKIE_SECRET ao Worker como secrets em cada implantação.

### Criar o token de implantação

No painel Cloudflare, crie um token de API dedicado ao Worker e restrinja o escopo à conta que hospeda o Jarvis. Para criar o primeiro Worker, a Cloudflare pode exigir permissão Admin de Workers; depois de criado, reduza o token a Editor para esse Worker específico. Não reutilize token global nem API Key.

### Gerar COOKIE_SECRET no Windows

No PowerShell, gere 32 bytes aleatórios codificados em Base64 e salve o resultado diretamente como secret COOKIE_SECRET no GitHub:

    [Convert]::ToBase64String([Security.Cryptography.RandomNumberGenerator]::GetBytes(32))

Gere APP_PASSWORD separadamente, usando uma senha longa e exclusiva. Não a reutilize em outros serviços.

## Ativar pesquisa web

A seleção do agente e do modelo funciona automaticamente. O app fica com WEB_SEARCH_ENABLED=false até haver créditos ou uma chave própria configurada no AI Gateway. A inferência de texto usa o limite de uso Workers AI definido pela Cloudflare para a conta.

A pesquisa ao vivo usa a Cloudflare Web Search API através do gateway `default`. O provedor Ceramic está selecionado por ter custo menor: US$ 0,25 por 1.000 buscas pelo faturamento unificado do AI Gateway. A conta precisa ter créditos carregados ou uma chave de provedor configurada. Para habilitar, confirme que há saldo ou uma chave válida e então mude WEB_SEARCH_ENABLED para true no arquivo wrangler.jsonc e faça um novo deploy. Pesquisa desativada não deve ser apresentada ao usuário como pesquisa feita: a interface avisa quando não há fontes web.

## Modelos automáticos

- Pesquisa e síntese: Google Gemma 4 26B.
- Programação: Qwen 3.8 27B.
- Planejamento e solicitações rápidas: Google Gemma 4 26B.

Os nomes e custos dos modelos podem mudar; a Cloudflare mantém o catálogo e a página de uso atualizados. A versão escolhe automaticamente um perfil/modelo por intenção local, sem uma chamada extra de classificação.

## Verificar

- A interface abre na URL do Worker, protegida por senha.
- GET em /api/health mostra o estado do serviço e se a pesquisa web foi habilitada.
- Confirme no GitHub Actions se o deploy terminou sem erro e copie a URL workers.dev exibida pela Cloudflare.
