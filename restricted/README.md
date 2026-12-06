# restricted/ (no se versiona)

Esta carpeta guarda **datos operativos restringidos** que los agentes pueden necesitar en esta PC
pero que no deben viajar en el repositorio: IDs y nombres de personas reales (residentes,
administradores externos), cuentas, detalles de pagos reales y cualquier dato que la
convención marque `sensitivity: restricted`.

- Todo lo que hay aquí, salvo este README, está en `.gitignore`.
- Nunca guardar secretos (tokens, contraseñas, API keys): esos van en un gestor de secretos o en `.env` local.
- Para llevarla a otra PC, copiarla a mano por un medio autorizado (ver `docs/portability.md`).
- Los documentos versionados se refieren a estos datos como `‹dato restringido: ver restricted/<archivo>›`.
