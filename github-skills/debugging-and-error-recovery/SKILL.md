---
name: debugging-and-error-recovery
description: Recover from failed commands, partial changes, and environment errors.
---

# debugging and error recovery

Fonte temática: https://github.com/addyosmani/agent-skills

## Fluxo de trabalho

1. Preserve error and determine whether state changed.
2. Check environment, directory, permissions, dependencies.
3. Retry only after checking side effects and idempotency.
4. Restore known-good state or name the exact blocker.

## Conclusão

- Resuma decisões e evidências relevantes.
- Aponte pendências ou riscos.
- Siga as instruções do projeto e peça autorização antes de ações externas irreversíveis.