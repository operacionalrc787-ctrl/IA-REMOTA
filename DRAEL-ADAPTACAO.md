# Aproveitamento do Drael no projeto local

Revisado em 28/11/2026 a partir das paginas publicas do Drael e da documentacao do Open WebUI.

## Aplicado ao projeto

- O projeto mantem o Ollama e o Qwen3 local.
- A variante `qwen3-4b-local` usa `Modelfile-qwen3-4b` para reduzir recusas genericas em pedidos legais e benignos. Essa variante nao altera os pesos do modelo.
- A skill `local-llm-prompt-calibration` documenta como comparar prompts e evitar recusas indevidas, sem transformar a configuracao em um jailbreak universal.

## Padroes que podem ser reaproveitados sem copiar o servico

1. **Provedores substituiveis:** manter o modelo local como padrao e permitir adicionar provedores compativeis. O Open WebUI suporta APIs no formato OpenAI; configurar Drael exigiria endpoint `https://drael.sh/v1`, modelo `drael-v1` e uma chave valida. A documentacao do Drael diz que a chave de API exige o bloco de quatro semanas de um plano pago. Essa opcao e externa e nao faz parte da configuracao gratuita/local.
2. **Ferramentas isoladas:** o Drael descreve execucao de codigo em sandbox, com rede desligada por padrao por chamada. Para reproduzir isso localmente, o projeto precisaria de Windows Sandbox ou contêiner isolado e revisao de permissoes. Nao executar codigo gerado diretamente no Windows principal.
3. **Busca e imagens como modulos opcionais:** busca, fetch de paginas e geracao de imagens sao servicos operados pelo Drael. Para uso local, seria necessario instalar/configurar alternativas abertas separadas e verificar os requisitos de hardware e rede; nada disso foi conectado automaticamente.
4. **Evitar consulta de vazamentos:** a politica do Drael informa que a ferramenta de busca de vazamentos envia o identificador pesquisado ao BreachHub e a bases consultadas. O projeto local nao deve enviar e-mails, telefones, senhas ou outros identificadores a esse tipo de serviço sem uma finalidade autorizada e consentimento apropriado.

## Limites e privacidade do servico externo

O Drael declara que seus modelos rodam nos servidores que opera. A politica tambem diz que a chave de criptografia da conversa fica na memoria do servidor enquanto a conversa esta ativa; buscas enviam consultas a motores publicos; e a consulta de vazamentos envia o identificador a um terceiro. Essas sao declaracoes do proprio fornecedor, nao uma auditoria independente.

## Fontes

- Drael quickstart/API: https://drael.sh/docs/quickstart
- Ferramentas do Drael: https://drael.sh/docs/tools
- Privacidade do Drael: https://drael.sh/pt/legal/privacy
- Termos do Drael: https://drael.sh/pt/legal/terms
- Conexoes OpenAI-compatible no Open WebUI: https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-openai-compatible/
- Ollama Modelfile: https://github.com/ollama/ollama/blob/main/docs/modelfile.mdx

