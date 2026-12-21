# Identity & Access Management - LehanEOS

**Document :** IAM  
**Version :** 1.1  
**Statut :** Documentation de la V1 fonctionnelle  
**Auteur :** Yohan Grondin

## 1. Objectif et périmètre

Le domaine IAM assure le cycle de vie des comptes utilisateurs, avec Active Directory comme annuaire opérationnel actuel. Les services Python valident les préconditions et construisent les modèles d'exécution ; PowerShell applique les changements via le moteur d'exécution LehanEOS.

Le package métier a été réorganisé sous `integrations/iam/`. Le client LDAP y demeure temporairement ; son extraction éventuelle est documentée dans l'ADR-006.

## 2. Architecture actuelle

- **CLI Typer** : interface de commande et présentation des résultats.
- **Services IAM (`lifecycle/`)** : règles métier et construction des modèles.
- **Client LDAP** : consultation des utilisateurs, groupes et OU.
- **Référentiels YAML** : jobs, services, organisation.
- **ExecutionService / ExecutionRunner** : résolution des actions et cibles.
- **SSH / PowerShell** : exécution des opérations d'écriture sur les serveurs cibles.
- **ErrorHandler / ErrorResponse** : normalisation des erreurs ; décorateur CLI pour l'affichage et la journalisation.

## 3. Cycle de vie utilisateur

### Création

**Entrées principales :** prénom, nom, métier.  
**Préconditions :** unicité du compte et cohérence des référentiels (job, service/département, entreprise, OU, groupes).  
**Résultat :** modèle de provisioning comprenant identité, groupes et informations nécessaires à la création du compte.

### Désactivation

**Préconditions :** utilisateur existant, compte actif, compte non déjà situé dans l'OU Disabled, OU cible existante.  
**Effet attendu :** désactivation du compte et déplacement vers l'OU Disabled.

### Réactivation

**Préconditions :** utilisateur existant, compte désactivé, compte situé dans l'OU Disabled, OU cible existante.  
**Effet attendu :** déplacement vers l'OU cible et réactivation du compte.

### Suppression

**Préconditions :** utilisateur existant, compte désactivé, compte situé dans l'OU Disabled.  
**Effet attendu :** suppression du compte.

### Réinitialisation du mot de passe

**Précondition :** utilisateur existant.  
**Effet attendu :** génération d'un mot de passe temporaire et application par le script d'exécution. Le secret ne doit pas être exposé dans les logs.

## 4. Règles métier

- Un compte actif ne peut pas être supprimé.
- La suppression exige à la fois la désactivation et la localisation dans l'OU Disabled.
- La réactivation est autorisée uniquement depuis l'OU Disabled pour un compte désactivé.
- Les contrôles métier restent dans les services Python ; les scripts PowerShell restent minimalistes.
- Les erreurs connues sont représentées par des exceptions typées avec code stable et message explicite.

## 5. Référentiels organisationnels

Les jobs, services, départements, entreprises et OU sont utilisés pour déterminer les informations de provisioning. Une validation reste à ajouter au modèle `Job` : **exactement un** des champs `service` ou `department` doit être défini. Un job présent mais incomplet doit être distingué d'un job introuvable.

## 6. Consultation de l'annuaire

Le domaine IAM intègre une première capacité de consultation READ ONLY des comptes Active Directory.

### Liste des utilisateurs

La commande CLI permet de rechercher les utilisateurs dans une unité organisationnelle spécifique.

Commande :
```bash
lehaneos user list --ou Users
```

Le service UserDirectoryService utilise le client LDAP pour récupérer les comptes et retourner une liste d'objets ADUser.

### Consultation détaillée d'un utilisateur

La commande CLI permet de consulter les informations d'un compte Active Directory.

Commande :
```bash
lehaneos user show --username jdupont
```

Le service UserDirectoryService.get_user() retourne un objet ADUser contenant notamment :

- l'identité ;
- les informations organisationnelles ;
- les groupes de sécurité ;
- l'état du compte ;
- la date d'expiration éventuelle.

Un utilisateur inexistant déclenche ActiveDirectoryUserNotFoundError.

### Comportement
- OU existante avec utilisateurs : retourne la liste des comptes.
- OU existante mais vide : retourne une liste vide.
- OU inexistante : lève ActiveDirectoryOrganizationUnitNotFoundError.
- Échec LDAP : lève ActiveDirectorySearchError.

### Liste des groupes de sécurité

Le domaine IAM permet de consulter les groupes de sécurité
Active Directory présents dans une unité organisationnelle.

Commande :
```bash
lehaneos group list --ou Shared
```

Le service `GroupDirectoryService` utilise le client LDAP
pour récupérer les groupes et leurs membres.

#### Comportement

- OU contenant des groupes de sécurité : retourne la liste des groupes.
- OU sans groupe de sécurité : retourne une liste vide.
- OU inexistante : lève `ActiveDirectoryOrganizationUnitNotFoundError`.
- Échec LDAP : lève `ActiveDirectorySearchError`.

La consultation est strictement READ ONLY.

### Consultation des membres d'un groupe

Le domaine IAM permet de consulter les membres d'un groupe
Active Directory.

Commande :
```bash
lehaneos group members --group-name GRP_DEPT_COMMERCIAL
```
Le service `GroupDirectoryService.get_group_members()`
réutilise le client LDAP pour récupérer les membres du groupe.

#### Comportement

- Groupe existant avec membres : retourne la liste des membres.
- Groupe existant sans membres : retourne une liste vide.
- Groupe inexistant : lève `ActiveDirectoryGroupNotFoundError`.

La consultation est strictement READ ONLY.

## 7. Frontières avec les autres domaines

`collaborative_share` est un domaine distinct de l'IAM. Il consomme actuellement des opérations de consultation LDAP et orchestre la création des groupes de partage et les adhésions RW/RO. Le transfert éventuel du client LDAP dans un package partagé reste une proposition (ADR-006).

Le futur SIRH pourra coordonner plusieurs services IAM et Collaborative Share lors de l'onboarding ou de l'offboarding, sans incorporer cette orchestration dans les services unitaires.

## 8. Sécurité et observabilité

- Ne pas journaliser mots de passe, clés privées, tokens ou payloads sensibles.
- Conserver les secrets dans des mécanismes de configuration et de stockage adaptés, avec rotation et accès restreint.
- Séparer les messages d'erreur destinés à l'opérateur des diagnostics techniques.
- Journaliser les erreurs techniques et inattendues au point d'entrée ; conserver la trace des exceptions inattendues dans les journaux protégés.
- Prévoir des autorisations et un audit adaptés avant l'exposition via API.

## 9. Références et historique

- ADR-001 : lecture LDAP.
- ADR-002 : écritures PowerShell.
- ADR-003 : source de vérité IAM actuelle.
- ADR-006 : connecteurs partagés (proposé).
- ADR-007 : gestion des erreurs.

| Version | Évolution |
|---|---|
| 1.0 | Cycle de vie des utilisateurs Active Directory |
| 1.1 | Alignement V1, séparation IAM / Collaborative Share et préparation Directory / SIRH |