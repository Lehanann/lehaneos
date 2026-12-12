# LehanEOS - Architecture Decision Records

**Version :** 2.1  
**Auteur :** Yohan Grondin  
**Statut :** Registre des décisions

> Une ADR acceptée peut décrire une cible non encore implémentée. L'état de réalisation est indiqué séparément pour éviter toute confusion.

---

## ADR-001 - LDAP comme couche de lecture Active Directory
**Statut : Accepté. Implémenté pour les lectures IAM actuelles.**

### Contexte
LehanEOS doit rechercher utilisateurs, groupes et OU, vérifier l'unicité et valider les préconditions sans dépendre de scripts PowerShell de lecture.

### Décision
Utiliser `ldap3` pour la consultation Active Directory. Conserver les contrôles métier dans les services Python.

### Conséquences
Le client LDAP est actuellement sous `integrations/iam/`. Son éventuelle extraction est traitée dans l'ADR-006. Les écritures sont traitées par l'ADR-002.

---

## ADR-002 - PowerShell comme mécanisme d'écriture
**Statut : Accepté. Implémenté pour les actions actuelles.**

### Contexte
Les modifications de comptes, groupes et partages nécessitent des opérations Windows et Active Directory ciblées.

### Décision
Python valide et orchestre ; des scripts PowerShell minimaux effectuent les actions système et retournent un JSON normalisé. La création des partages peut cibler un serveur de fichiers distinct du contrôleur de domaine.

### Conséquences
Le moteur d'exécution choisit la cible ; les scripts ne portent pas les règles métier applicatives. L'authentification et les délégations sont limitées au nécessaire.

---

## ADR-003 - Source de vérité IAM de la V1
**Statut : Accepté. Applicable à la V1 actuelle.**

### Contexte
Le SIRH et sa persistance PostgreSQL ne sont pas encore mis en place.

### Décision
Active Directory reste la source de vérité des identités et habilitations IAM ; les référentiels organisationnels actuels sont en YAML.

### Conséquences
Réexaminer la séparation des données RH et IAM lors de l'introduction du SIRH, sans supposer que PostgreSQL remplacera Active Directory.

---

## ADR-004 - Validation progressive des fondations
**Statut : Historique (périmètre V0.1 terminé).**

### Contexte et décision
Privilégier initialement Python, Typer, LDAP et PowerShell, sans introduire prématurément PostgreSQL, API ou frontend.

### Conséquences
Cette décision explique la progression initiale mais ne constitue plus une interdiction active. La V1 fonctionne et les prochaines étapes incluent FastAPI, Next.js et SIRH.

---

## ADR-005 - Centralisation de l'exécution et stratégie des scripts
**Statut : Accepté pour le moteur d'exécution ; transfert temporaire des scripts proposé, non implémenté.**

### Contexte
Les opérations IAM et Collaborative Share doivent être exécutées sur différentes cibles Windows. Le passage d'un serveur à un autre a mis en évidence la contrainte de double saut Kerberos.

### Décision implémentée
Utiliser `ExecutionAction`, `ExecutionTarget`, `ExecutionPlan`, `ExecutionService` et `ExecutionRunner`. Les référentiels `actions.yaml` et `targets.yaml` décrivent les actions et les cibles. Le chemin de script indiqué dans `actions.yaml` est actuellement **un chemin présent sur le serveur Windows cible**.

### Orientation future
Conserver les scripts comme artefacts de LehanEOS, les transférer temporairement sur la cible, les exécuter, récupérer le résultat puis nettoyer les fichiers temporaires. Cette orientation exige encore une conception du transfert, des permissions, de l'intégrité, du nettoyage et des échecs.

### Conséquences
Ne pas valider un script distant avec `Path.exists()` sur l'hôte local Linux. Ne pas annoncer la distribution automatique des scripts comme opérationnelle.

---

## ADR-006 - Extraction des connecteurs LDAP partagés
**Statut : Proposé. Non implémenté.**

### Contexte
Le client LDAP se trouve désormais dans `integrations/iam/`, mais `collaborative_share` l'utilise également. Il existe donc un couplage entre domaines.

### Décision envisagée
Étudier l'extraction des opérations LDAP réellement génériques vers `connectors/ldap/`. Conserver dans IAM les mappers et exceptions portant une signification métier IAM. Les exceptions purement techniques LDAP pourraient suivre le connecteur.

### Arborescence indicative
```text
lehaneos/
├── core/
├── connectors/
│   ├── ldap/
│   ├── api/
│   └── database/
└── integrations/
    ├── iam/
    └── collaborative_share/
```

### Conséquences
Ne pas déplacer aveuglément `ldap_client.py`, `mappers.py` et `exceptions.py` : analyser leurs responsabilités et dépendances avant tout refactoring.

---

## ADR-007 - Gestion centralisée des erreurs
**Statut : Accepté. Implémenté dans le CLI actuel.**

### Contexte
Les erreurs dispersées, les messages incohérents et les `logger.error()` suivis d'un `raise` produisaient des doublons et des tracebacks peu lisibles.

### Décision
Utiliser `LehaneosError` avec `message` et `code`, et les familles `LehaneosBusinessError` / `LehaneosTechnicalError`. `ErrorHandler` classe en BUSINESS, TECHNICAL ou UNKNOWN et produit un `ErrorResponse` (`category`, `code`, `message`, `exception_type`).

### Présentation et logging
Le décorateur Typer `handle_errors` capture les exceptions de commande, présente les erreurs et journalise les catégories techniques et inconnues. Les erreurs inconnues peuvent conserver leur traceback dans les journaux protégés. Le Core ne dépend pas de Typer.

### Conséquences
Les services lèvent les exceptions ; les interfaces choisissent le rendu. Le modèle sera réutilisable pour une future API, avec un adaptateur propre à FastAPI.

---

## ADR-008 - Séparation du Core et des interfaces
**Statut : Accepté. Appliqué aux composants décrits.**

### Contexte
LehanEOS dispose aujourd'hui d'un CLI Typer et prévoit une API et un portail.

### Décision
Conserver la logique métier, l'exécution et la normalisation des erreurs indépendantes des interfaces. Typer, FastAPI et une éventuelle GUI doivent adapter les mêmes services à leurs formats de présentation.

### Conséquences
Le Core n'importe pas Typer. Les interfaces gèrent affichage, codes de sortie ou réponses HTTP et journalisation au point de capture, sans dupliquer les règles métier.

---

## Décisions encore à formaliser
- Source de vérité et synchronisation entre SIRH PostgreSQL et IAM Active Directory.
- Authentification, RBAC et SSO du portail.
- Stratégie de transfert et de signature des scripts distants.
- Cycle de vie des responsables métier de partages.
