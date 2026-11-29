---
name: android-package-analysis
description: Inspecionar, modificar, reconstruir e assinar APK proprio ou autorizado para desenvolvimento e teste.
---

# android package analysis

Use esta skill para inspecionar ou modificar APK próprio/autorizado, ajustar código ou recursos, reconstruir e assinar uma variante de teste. Neste workspace, considere os artefatos dos aplicativos do projeto autorizados pelo usuário, salvo indicação contrária.

## Fluxo

1. Identifique formato, versão, ambiente de teste e arquivos-alvo. Para APKs externos ao workspace, confirme propriedade ou autorização antes de alterar.
2. Preserve o APK original e seu hash; examine manifest, recursos, DEX e bibliotecas nativas. Faça os ajustes pedidos no código/recursos, reconstrua e assine a variante de teste com chave de desenvolvimento própria.
3. Registre comandos e resultados reais; diferencie assinatura de desenvolvimento da assinatura de publicação. O usuário deste projeto executa os testes nos artefatos gerados.
4. Prefira ferramentas locais, gratuitas e de código aberto; informe requisitos, versões e licenças.

## Limites de uso

Não contorne DRM, anti-cheat, assinatura, controles de acesso ou outras proteções; não extraia nem redistribua código, dados ou chaves de terceiros sem autorização.

## Conferencia

- Documente package/version/permissoes e evidencias sem expor dados de usuario.
- Relate comandos, ferramentas e verificacoes somente quando realmente executados.

