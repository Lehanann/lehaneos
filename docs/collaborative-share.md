# Collaborative Share - LehanEOS

**Version :** 1.1  
**Auteur :** Yohan Grondin  
**Statut :** Domaine V1 fonctionnel, contrôles documentaires à confirmer

## Objectif
Automatiser la création de partages collaboratifs sécurisés et la gestion de leurs membres, en séparant validations Python et opérations techniques PowerShell.

## Capacités actuelles
- Création des groupes de sécurité RW et RO.
- Création du dossier et du partage via la cible serveur de fichiers.
- Application des droits d'accès.
- Ajout d'un membre dans un groupe RW ou RO.
- Retrait d'un membre du groupe auquel il appartient.
- Identification d'un responsable métier à la création.

## Composants
```text
integrations/collaborative_share/
├── builders/collaborative_share_builder.py
├── services/
│   ├── collaborative_share_provisioning_service.py
│   ├── collaborative_share_add_member_service.py
│   └── collaborative_share_remove_member_service.py
├── schemas/
│   ├── collaborative_share.py
│   └── collaborative_share_membership.py
├── enums/access_mode.py
└── exceptions.py
```

## Création d'un partage
Entrées : nom, responsable, membres RW et RO facultatifs.

Préconditions observées dans les services :
- les groupes RW/RO ne doivent pas déjà exister ;
- le responsable doit exister et posséder les attributs requis (`display_name`, `title`) ;
- les membres renseignés doivent exister ;
- l'OU des groupes doit être résolue ;
- la disponibilité du chemin cible doit être garantie par une vérification **sur le serveur concerné**.

Le modèle `CollaborativeShareProvisioning` contient notamment les noms des groupes, le chemin, l'OU cible et les membres. L'exécution distingue la création des groupes AD et la création du partage sur le serveur de fichiers.

## Gestion des membres
- `add-member` : vérifie l'utilisateur et les groupes, résout le mode RW/RO et construit `CollaborativeShareMembership`.
- `remove-member` : vérifie l'utilisateur et les groupes, puis identifie le groupe d'appartenance à retirer.
- Le traitement actuel porte sur **un utilisateur par commande** ; le traitement groupé est au backlog.

### Retrait des membres

Le service `CollaborativeShareRemoveMemberService` vérifie
l'existence de l'utilisateur et des groupes RW/RO associés.

Il recherche d'abord l'appartenance au groupe RW, puis au groupe RO.

Si l'utilisateur appartient aux deux groupes, seule l'appartenance
RW est sélectionnée pour l'opération de retrait.

Si aucune appartenance n'est trouvée, une exception métier
`CollaborativeShareMemberNotFoundError` est levée.

## Nommage et permissions

Les groupes de partage suivent les conventions confirmées :

- `GRP_SHARE_<NAME>_RW` : droits de lecture/écriture prévus.
- `GRP_SHARE_<NAME>_RO` : droits de lecture prévus.

Exemples : `GRP_SHARE_CHIFFRAGES_RW` et `GRP_SHARE_CHIFFRAGES_RO`.

Ces groupes appartiennent à l'OU `Groups/Shared`. Vérifier que `CollaborativeShareBuilder` et les scripts PowerShell produisent et utilisent effectivement ces noms.

Les exemples historiques de chemins `VM-RSAT` et `SRV-RSAT` doivent être harmonisés avec `targets.yaml` et la configuration réelle du partage.

### Validation des ressources

Le service `CollaborativeShareProvisioningService` prépare les
ressources nécessaires à la création d'un partage collaboratif.

Il vérifie notamment :

- L'absence des groupes de sécurité RW et RO.
- L'existence du responsable métier.
- La présence des attributs obligatoires du responsable.
- L'existence des membres demandés.
- L'existence de l'OU cible.

La vérification actuelle du répertoire repose sur
`Path.exists()` et s'exécute sur la machine hébergeant Python.

Cette vérification ne garantit pas l'absence du répertoire
sur le serveur Windows distant.

Une validation côté serveur cible devra être intégrée
à la couche d'exécution.

## Responsable métier
Le responsable est ajouté au groupe RW à la création. Les informations de responsable sont utilisées pour identifier le référent fonctionnel. Le propriétaire métier, le propriétaire NTFS et les membres RW/RO sont des notions distinctes.

**Évolution non implémentée :** lors du départ ou de la désactivation du responsable, détecter les partages concernés, signaler le problème et organiser une réaffectation validée, potentiellement dans le workflow SIRH d'offboarding.

## Erreurs et sécurité
Les services lèvent des exceptions métier typées ; l'interface les transforme via `ErrorHandler` et `ErrorResponse`. Les informations sensibles et les secrets ne doivent pas être journalisés. Les droits AD, SMB et NTFS doivent être appliqués par des identités déléguées selon le moindre privilège.

## Points à vérifier
- [ ] Nom réel de l'OU `Shared` / `Shares`.
- [ ] Noms et chemin des partages réellement générés.
- [ ] Contrôle d'existence du dossier : un chemin Windows distant ne doit pas être vérifié avec `Path.exists()` sur l'hôte Linux.
- [ ] Statut réel de l'approbation par le responsable : règle envisagée ou workflow effectivement appliqué.
- [ ] Tests des erreurs et des permissions RW/RO.

## Références
ADR-002, ADR-005, ADR-006, ADR-007 ; `ACTIVE-DIRECTORY.md` ; `TODO.md`.
