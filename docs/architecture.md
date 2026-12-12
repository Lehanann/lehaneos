# Architecture LehanEOS

**Version :** 2.0  
**Auteur :** Yohan Grondin  
**Statut :** Architecture V1, état documenté

## Vision
LehanEOS est une plateforme modulaire d'orchestration d'entreprise. Elle coordonne des systèmes existants plutôt que de les remplacer. Les premières capacités opérationnelles concernent l'IAM Active Directory et les partages collaboratifs. Le portail FastAPI / Next.js et le SIRH sont des évolutions à venir.

## Principes
- Organisation par capacité métier, et non par technologie seule.
- Validation et préparation des actions dans les services Python.
- Lecture des objets Active Directory via LDAP.
- Écriture système via scripts PowerShell ciblés, avec résultat JSON normalisé.
- Séparation du moteur d'exécution et des interfaces.
- Gestion des erreurs typées et standardisées.
- Introduction d'une abstraction uniquement lorsque le besoin est établi.

## Organisation actuelle
```text
src/lehaneos/
├── cli/                     # Typer, commandes, décorateur d'erreurs
├── core/
│   ├── exceptions/          # LehaneosError, Business, Technical
│   ├── error_handling/      # ErrorHandler, ErrorResponse
│   ├── execution/           # Action, Target, Plan, Service, Runner
│   ├── ssh/                 # Transport SSH / Paramiko
│   ├── powershell/          # Exécution et réponse PowerShell
│   ├── persistence/         # Accès aux référentiels
│   └── security/            # Génération des mots de passe
├── integrations/
│   ├── iam/
│   │   ├── lifecycle/      # Create, disable, enable, delete, reset
│   │   ├── builders/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   ├── ldap_client.py
│   │   ├── mappers.py
│   │   └── exceptions.py
│   └── collaborative_share/
│       ├── services/
│       ├── builders/
│       ├── schemas/
│       └── exceptions.py
└── settings/
```

Le futur package `iam/directory/` accueillera les consultations LDAP. Le futur package `connectors/ldap/` est proposé par l'ADR-006, **non implémenté**.

## Flux d'une action
1. La commande Typer reçoit et valide les paramètres d'interface.
2. Le service métier interroge les référentiels et LDAP et construit un modèle Pydantic.
3. `ExecutionService` résout une action YAML et sa cible YAML en `ExecutionPlan`.
4. `ExecutionRunner` sélectionne actuellement PowerShell via SSH.
5. Le serveur Windows cible exécute le script et retourne une réponse JSON normalisée.
6. Les exceptions remontent jusqu'à l'interface ; `error_handler` produit un `ErrorResponse` et le décorateur CLI présente et journalise selon la catégorie.

## Exécution actuelle et cible
**Actuellement :** `actions.yaml` référence des chemins de scripts **sur les serveurs Windows distants**. Le transport est SSH et le runner PowerShell. Un `Path.exists()` exécuté sur l'hôte Linux ne valide donc pas la présence du script distant.

**Orientation future (ADR-005) :** gérer les scripts comme des artefacts de LehanEOS, les transférer temporairement puis nettoyer la cible. Le transfert et sa politique de nettoyage ne sont pas encore implémentés.

## Sources de vérité
- Identités et groupes IAM : Active Directory pour la V1.
- Organisation métier (jobs, services, départements, entreprise) : référentiels YAML actuels.
- Actions et cibles d'exécution : YAML.
- SIRH et PostgreSQL : futurs ; la répartition des responsabilités avec AD reste à décider.

## Gestion des erreurs
`LehaneosError` porte `message` et `code`. Les catégories sont `BUSINESS`, `TECHNICAL` et `UNKNOWN`. `ErrorHandler` est indépendant de Typer ; le décorateur `cli/decorators/handle_errors.py` réalise la présentation et le logging. Les services lèvent des exceptions et ne journalisent pas systématiquement les mêmes échecs.

## Frontières des domaines
`iam` gère le cycle de vie des identités. `collaborative_share` gère les partages et leurs groupes RW/RO, sans être un sous-domaine IAM. Le client LDAP partagé reste provisoirement sous `iam` (ADR-006).

## Prochaines évolutions
1. Consultation READ ONLY dans `iam/directory/`.
2. FastAPI, Next.js, SIRH et persistance PostgreSQL.
3. SSAP.
4. Ansible et automatisation des VM.

## Références
ADR-001 à ADR-008 ; `IAM.md` ; `COLLABORATIVE-SHARE.md` ; `SECURITY.md` ; `ROADMAP.md`.