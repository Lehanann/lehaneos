# LehanEOS - Architecture Decision Records (ADR)

Version: 2.0
Auteur: Yohan Grondin
Statut: Actif

---

# ADR-001 - LDAP comme couche de lecture Active Directory

## Statut
Accepté

## Décision
LDAP3 est utilisé pour toutes les opérations de lecture Active Directory.

## Contexte
LehanEOS s'appuie sur Active Directory comme source principale d'identité pour les fonctionnalités IAM de la V1.

Les opérations suivantes sont réalisées depuis Python :
- recherche utilisateur ;
- recherche groupe ;
- validation métier ;
- vérification d'unicité ;
- contrôle des prérequis.

## Conséquences
- LDAP devient la couche de lecture Active Directory.
- Les règles métier restent implémentées en Python.
- Les opérations d'écriture ne sont pas réalisées via LDAP.
- Les services métier sont découplés des cmdlets PowerShell.

---

# ADR-002 - PowerShell comme couche d'écriture Active Directory

## Statut
Accepté

## Décision
PowerShell est utilisé pour toutes les opérations d'écriture Active Directory.

## Contexte
Les opérations suivantes nécessitent une modification de l'infrastructure Active Directory :

- création utilisateur ;
- modification utilisateur ;
- désactivation utilisateur ;
- réactivation utilisateur ;
- suppression utilisateur ;
- gestion des groupes ;
- gestion des partages collaboratifs.

## Conséquences
- Python orchestre les traitements.
- PowerShell réalise les opérations système.
- Les scripts retournent un format standardisé JSON.
- L'orchestrateur LehanEOS reste indépendant des implémentations PowerShell.

---

# ADR-003 - Source de vérité IAM de la V1

## Statut
Accepté

## Décision
Active Directory est la source de vérité des identités pour la V1.

## Contexte
LehanEOS ne dispose pas encore d'un SIRH ni d'une base PostgreSQL dédiée.

Les identités et habilitations sont donc maintenues dans Active Directory.

Les référentiels organisationnels sont maintenus dans des fichiers YAML.

## Conséquences
- Aucun stockage IAM applicatif n'est maintenu.
- Active Directory reste la source de vérité des identités.
- Les référentiels YAML décrivent l'organisation métier.
- Cette décision sera réévaluée lors de l'introduction du SIRH.

---

# ADR-004 - Validation progressive de la plateforme

## Statut
Superseded

## Décision historique
La V0.1 visait à valider les fondations techniques avant l'introduction d'une API, d'une base de données et d'une interface Web.

## Contexte
Cette décision a permis la validation du flux :

CLI → Python → LDAP → PowerShell → Active Directory

## Évolution
Cette ADR est désormais historique.

LehanEOS évolue vers :
- FastAPI ;
- Next.js ;
- SIRH ;
- SSAP.

---

# ADR-005 - Moteur d'exécution centralisé

## Statut
Accepté (Implémentation partielle)

## Décision
Les actions LehanEOS sont décrites par un moteur d'exécution centralisé composé de :

- ExecutionAction ;
- ExecutionTarget ;
- ExecutionPlan ;
- ExecutionRunner.

## Contexte
Les actions ne doivent plus être couplées à un serveur unique.

Chaque action décrit :
- son runner ;
- son transport ;
- sa cible ;
- son script.

## Conséquences
Les actions sont configurées dans des référentiels YAML.

Exemple :

```yaml
actions:
  create_user:
    target: active_directory
    runner: powershell
    script: C:/lehaneos/scripts/create-user.ps1
```

Les cibles sont décrites séparément :

```yaml
targets:
  active_directory:
    host: dc01.lehaneos.lan
    transport: ssh
```

Cette approche prépare :
- Ansible ;
- MQTT ;
- GLPI ;
- ERP ;
- Microsoft 365.

---

# ADR-006 - Isolation des connecteurs d'infrastructure

## Statut
Proposé

## Décision
Les composants LDAP doivent être considérés comme des connecteurs d'infrastructure et non comme des composants Active Directory.

## Contexte
Le composant ActiveDirectoryClient fournit principalement :

- bind LDAP ;
- recherche LDAP ;
- requêtes LDAP.

Ces fonctionnalités peuvent être réutilisées par d'autres modules.

## Arborescence cible

```text
lehaneos/
├── core/
├── connectors/
│   ├── ldap/
│   ├── api/
│   └── database/
├── integrations/
```

## Conséquences
- Réduction du couplage.
- Réutilisation facilitée.
- Meilleure séparation entre métier et infrastructure.

---

# ADR-007 - Gestion centralisée des erreurs

## Statut
Accepté

## Décision
Toutes les erreurs LehanEOS doivent être représentées par des exceptions spécialisées dérivées de LehaneosError.

Les composants métier ne réalisent pas le logging des erreurs.

Le logging et la présentation sont centralisés.

## Contexte
LehanEOS contient plusieurs domaines :

- Active Directory ;
- Collaborative Share ;
- SSH ;
- PowerShell ;
- Execution Engine.

Le logging dispersé dans les services créait des doublons et rendait les erreurs difficiles à maintenir.

## Architecture retenue

```text
Exception
↓
ErrorHandler
↓
ErrorResponse
↓
Interface (CLI/API/GUI)
↓
Logger
↓
Présentation
```

## Classification

### Business

Erreur métier connue.

Exemple :

```text
USER_NOT_FOUND
```

### Technical

Erreur technique contrôlée.

Exemple :

```text
SSH_CONNECTION_FAILED
```

### Unknown

Erreur inattendue non prévue.

Exemple :

```text
ZeroDivisionError
```

## Conséquences

- Centralisation du logging.
- Réduction du code dupliqué.
- Uniformisation des messages.
- Préparation de FastAPI.
- Préparation d'interfaces graphiques futures.

---

# ADR-008 - Séparation Orchestration et Présentation

## Statut
Accepté

## Décision
Le Core ne dépend d'aucune technologie de présentation.

## Contexte
LehanEOS est actuellement piloté par Typer mais doit évoluer vers :

- FastAPI ;
- Next.js ;
- SSAP.

## Conséquences

Le Core :

- lève des exceptions ;
- orchestre des actions ;
- ne connaît ni Typer ni FastAPI.

Les interfaces sont responsables :

- de l'affichage ;
- du logging ;
- du format de sortie.

Cette décision garantit la réutilisation du Core dans plusieurs interfaces.
