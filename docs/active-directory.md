# Active Directory - Infrastructure LehanEOS

**Version :** 1.1  
**Auteur :** Yohan Grondin  
**Statut :** Inventaire documentaire à confronter à l'annuaire réel

## Périmètre
Ce document décrit l'environnement Active Directory, ses conventions et son modèle de délégation. Le package Python métier s'appelle désormais `integrations/iam/` ; le renommage du package ne change pas le nom de la technologie d'annuaire.

## Domaine et contrôleur
- DNS : `lehaneos.lan`
- NetBIOS : `LEHANEOS`
- Contrôleur principal : `DC01.lehaneos.lan`
- Système documenté : Windows Server 2022 Core
- Fonctions : AD DS et DNS

## Organisation des OU
Structure confirmée par l'administrateur pour `OU=LehanEOS_France` :

```text
DC=lehaneos,DC=lan
└── OU=LehanEOS_France
    ├── OU=Admins
    ├── OU=Disabled
    ├── OU=Groups
    │   ├── OU=Departments
    │   ├── OU=Security
    │   ├── OU=Services
    │   └── OU=Shared
    ├── OU=Servers
    ├── OU=Services_Accounts
    ├── OU=Users
    └── OU=Workstations
```

Les noms d'OU ci-dessus respectent les libellés fournis. Les DN exacts et les éventuels niveaux supplémentaires restent à vérifier directement dans l'annuaire si nécessaire.

## Groupes et conventions

Conventions confirmées pour les groupes de sécurité de LehanEOS :

| OU | Convention | Exemple |
|---|---|---|
| `Groups/Departments` | `GRP_DEPT_<NAME>` | `GRP_DEPT_IT` |
| `Groups/Services` | `GRP_SVC_<NAME>` | `GRP_SVC_SUPPORT` |
| `Groups/Shared` | `GRP_SHARE_<NAME>_RO` | `GRP_SHARE_CHIFFRAGES_RO` |
| `Groups/Shared` | `GRP_SHARE_<NAME>_RW` | `GRP_SHARE_CHIFFRAGES_RW` |
| `Groups/Security` | Nom selon la fonction | `GRP_ADM_AD`, `GRP_LEHANEOS_PROVISIONING` |

`RO` signifie *Read Only* et `RW` signifie *Read/Write*.

Les groupes techniques ou administratifs conservent leur nom fonctionnel ; aucun préfixe supplémentaire n'est imposé.

La convention historique de portée globale et catégorie *Security* reste à vérifier sur les objets réels, indépendamment des noms.

## Comptes de service documentés
- `svc-lehaneos-ldap` : consultation LDAP.
- `svc-lehaneos-ps` : opérations techniques déléguées via PowerShell.

Groupes documentés : `GRP_ADM_LEHANEOS`, `GRP_LEHANEOS_LDAP`, `GRP_LEHANEOS_PROVISIONING`.

Ces identifiants et appartenances sont **des éléments documentés**, pas une preuve que les comptes, les délégations et les permissions sont tous opérationnels. Vérifier leur état effectif avant de cocher un statut « réalisé ».

## Modèle de délégation cible
- Aucun compte Domain Admin pour l'application.
- Droits de lecture LDAP distincts des droits d'écriture PowerShell.
- Délégations limitées aux OU et objets nécessaires.
- Autorisations accordées aux groupes plutôt que directement aux utilisateurs lorsque pertinent.
- Comptes d'administration personnels séparés des comptes techniques.
- Rotation et stockage sûr des secrets ; aucun secret dans Git ni dans les logs.

## Rôle dans LehanEOS V1
Active Directory est la source de vérité actuelle des identités IAM. Python effectue les lectures et validations via LDAP ; les écritures sont réalisées par les scripts PowerShell sur les cibles configurées. Le futur SIRH ne doit pas être présenté comme source de vérité IAM tant que cette décision n'a pas été prise.

## Contrôles à réaliser
- [x] Confirmer les noms et la hiérarchie des OU principales auprès de l’administrateur.
- [ ] Vérifier au besoin les DN exacts dans l’annuaire.
- [ ] Vérifier les comptes de service et les délégations réellement déployées.
- [x] Confirmer les conventions de nommage des groupes avec l’administrateur.
- [ ] Vérifier leur application effective dans les builders et scripts actuels.
- [ ] Vérifier les permissions et les comptes autorisés sur les cibles SSH.

## Références
`IAM.md`, `COLLABORATIVE-SHARE.md`, ADR-001, ADR-002, ADR-003 et `SECURITY.md`.
