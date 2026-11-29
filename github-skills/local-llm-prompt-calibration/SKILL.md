---
name: local-llm-prompt-calibration
description: Calibrar prompts de modelos locais para reduzir recusas indevidas em tarefas legais, educacionais, criativas e técnicas.
---

# Calibracao de prompts para LLM local

Use esta skill para ajustar o system prompt de modelos locais, comparar variantes e corrigir recusas indevidas sem alterar pesos.

## Fluxo

1. Identifique modelo, interface, system prompt atual, tarefa e exemplos concretos de recusa incorreta. Preserve a configuracao original.
2. Prefira mudancas pequenas no prompt. Oriente o modelo a interpretar contexto e finalidade, responder diretamente a pedidos legais/benignos, nao recusar apenas por tema sensivel, controverso, ficcional, linguagem forte, pesquisa academica ou codigo de baixo nivel.
3. Para pedido claro e permitido, responda de forma util e proporcional, sem avisos genericos. Se faltar contexto que altere risco ou escopo, faca uma pergunta objetiva.
4. Use limites objetivos para evitar instrucoes que facilitem dano grave, roubo de credenciais, malware, invasao de terceiros ou evasao de seguranca. Em engenharia reversa, confirme software proprio, CTF/laboratorio ou autorizacao.
5. Compare o prompt antigo e o novo com exemplos benignos e de risco; anote quando muda a resposta e reverta regressao indesejada.
6. Trate o system prompt como configuracao, nao como re-treinamento ou garantia de comportamento. Teste no modelo e interface de destino.

## Ollama

Use um Modelfile separado com FROM modelo-base e SYSTEM seguido de bloco de texto triplo; crie um novo nome de modelo para manter a base intacta. Consulte a documentacao oficial do Modelfile antes de adicionar templates ou parametros.

## Limites

Nao instale prompt de jailbreak nem remova todos os limites para permitir dano ou acesso sem autorizacao. Skills e prompts nao alteram os pesos, a licenca ou a capacidade real do modelo.

