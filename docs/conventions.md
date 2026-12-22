# Conventions de développement - LehanEOS

**Version :** 2.0  
**Auteur :** Yohan Grondin  
**Statut :** Conventions V1

## Langues
- Documentation fonctionnelle, ADR et roadmap : français.
- Code, identifiants, exceptions, docstrings et commentaires techniques : anglais.
- Messages utilisateur actuels du CLI : anglais cohérent et grammaticalement correct.

## Python
- Fichiers, fonctions, variables : `snake_case`.
- Classes et exceptions : `PascalCase` ; constantes et membres d'Enum : `UPPER_CASE`.
- Typage explicite des paramètres et valeurs de retour.
- Pydantic v2 pour les modèles et validations ; `StrEnum` lorsque les valeurs sont finies et stables.
- Les services expriment les règles métier et construisent des modèles, sans dépendance à Typer.
- Les exceptions décrivent une cause et portent un `code` stable et un `message` lisible.
- Les erreurs techniques de bibliothèques externes sont traduites à la frontière technique avec `raise ... from exc`.
- Ne pas multiplier les abstractions ou dossiers sans usage réel.

### Requêtes LDAP

- Échapper les valeurs dynamiques des filtres LDAP.
- Ne pas appliquer l'échappement des filtres à un DN complet.
- Utiliser les mécanismes adaptés pour construire les DN.
- Conserver les filtres LDAP complexes lisibles et documentés.
- Traduire les erreurs techniques aux frontières d'intégration.
- 
## Docstrings : Google Style obligatoire
Toute classe ou fonction publique doit disposer d'une docstring anglaise concise et fidèle au comportement. Inclure, selon pertinence :
- résumé à l'impératif ou au présent, puis contexte utile ;
- `Args:` avec chaque paramètre ;
- `Returns:` avec le type ou la nature du résultat ;
- `Raises:` pour les exceptions métier ou techniques réellement levées ;
- aucune section vide ou information copiée d'une autre fonction.

Exemple générique :
```python
def find_user(username: str) -> User | None:
    """Retrieve a user by username.

    Args:
        username: Account username to look up.

    Returns:
        User | None: The matching user, or None if no account matches.

    Raises:
        DirectoryConnectionError: If the directory is unavailable.
    """
```

Les docstrings sont revues en même temps que les signatures, exceptions et contrats Pydantic. Les commentaires ne doivent pas répéter littéralement le code.

## Organisation
- `core/` : mécanismes transverses (exécution, SSH, PowerShell, erreurs, persistance).
- `integrations/iam/` : cycle de vie et futurs services `directory/`.
- `integrations/collaborative_share/` : partages et adhésions.
- `cli/` : commandes et présentation Typer.
- `connectors/` : structure envisagée, non encore implémentée (ADR-006).

## Erreurs et journaux
- `LehaneosBusinessError`, `LehaneosTechnicalError` et repli `UNKNOWN`.
- `ErrorHandler` produit un `ErrorResponse` indépendant de l'interface.
- Le décorateur CLI présente et journalise les erreurs ; éviter `logger.error()` immédiatement suivi d'un `raise` identique dans les services.
- Les erreurs inattendues peuvent conserver leur traceback dans les journaux protégés, pas dans la console utilisateur.
- Ne jamais journaliser mots de passe, clés privées, tokens ou payloads sensibles.

## Git
- Branches principales : `main` (version stabilisée) et `develop` (intégration).
- Branches de travail : `feature/<sujet>`, `refactor/<sujet>`, `fix/<sujet>`, `docs/<sujet>` selon le périmètre.
- Commits atomiques avec Conventional Commits : `feat`, `fix`, `refactor`, `docs`, `test`, `chore`.
- Séparer les changements fonctionnels des reformatages massifs et des mises à jour documentaires.
- Tester avant merge ; utiliser une branche dédiée pour un formatage global Ruff.

## Documentation
- Changement métier : vérifier le document du domaine et le TODO.
- Changement d'architecture : vérifier `ARCHITECTURE.md` et les ADR.
- Changement de convention : vérifier `CONVENTIONS.md` et éventuellement `SECURITY.md`.
- Garder distincts l'existant, la cible proposée et les idées non engagées.

## Conventions Active Directory

Les conventions de nommage confirmées sont :

- Départements : `GRP_DEPT_<NAME>`.
- Services : `GRP_SVC_<NAME>`.
- Partages en lecture seule : `GRP_SHARE_<NAME>_RO`.
- Partages en lecture/écriture : `GRP_SHARE_<NAME>_RW`.
- Autres groupes de sécurité : nom fonctionnel, par exemple `GRP_ADM_AD` ou `GRP_LEHANEOS_PROVISIONING`.

Les noms d'OU et le détail de l'infrastructure sont documentés dans `ACTIVE-DIRECTORY.md`. Les builders doivent respecter ces conventions.
