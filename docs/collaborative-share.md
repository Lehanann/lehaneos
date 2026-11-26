# Collaborative Share

**Document** : Collaborative Share  
**Version** : 1.0  
**Auteur** : Yohan Grondin  
**Dernière mise à jour** : 2026-11-21

---
## Objectif

Le domaine Collaborative Share permet la création et la gestion d'espaces collaboratifs sécurisés au sein du système d'information.

Un espace collaboratif est destiné à permettre le partage de documents entre un nombre limité d'utilisateurs ou de groupes d'utilisateurs.

LehanEOS automatise :
- la création du répertoire partagé ;
- la création des groupes de sécurité Active Directory ;
- l'affectation des permissions ;
- la gestion des membres ;
- l'identification du responsable fonctionnel du partage.

Les vérifications métier sont réalisées par Python.

Les opérations techniques sont exécutées par PowerShell.

---

## Cas d'usage
#### Exemple 1
La direction souhaite partager des documents de chiffrage avec plusieurs responsables.

Création du partage :
```text
CHIFFRAGES
```
Responsable :
```text
Jean Dupont
```
Membres RW :
```text
Jean Dupont
Paul Martin
```
Membres RO :
```text
Marie Durand
```
Résultat :
```text
\\vm-rsat\SHARE\CHIFFRAGES
```
Groupes Active Directory :
```text
GRP_CHIFFRAGES_RW
GRP_CHIFFRAGES_RO
```

---

## Architecture cible
```text
Utilisateur
↓
CLI LehanEOS
↓
Collaborative Share Domain
↓
Active Directory
↓
Serveur de fichiers
```

---

## Strucutre du partage
Les espaces collaboratifs sont créés sous :
```text
\\VM-RSAT\SHARE
```
Exemples
```text
\\VM-RSAT\SHARE\CHIFFRAGES
```
```text
\\SRV-RSAT\SHARE\COMEX
```
```text
\\SRV-RSAT\SHARE\PROJET_ACQUISITION_2027
```

---

## Groupes Active Directory
Les groupes sont créés sous :
```text
OU=Shares
```
Pour chaque partage :
```text
GRP_<NOM_DU_PARTAGE>_RW
GRP_<NOM_DU_PARTAGE>_RO
```
Exemple :
```text
GRP_CHIFFRAGES_RW
GRP_CHIFFRAGES_RO
```

---

## Permissions
### RW
Groupe :
```text
GRP_<NOM>_RW
```
Droits:
```text
Modify
```
### RO
Groupe :
```text
GRP_<NOM>_RO
```
Droits:
```text
Read
```

---

## Responsable du partage

Chaque partage possède un responsable fonctionnel.

Le responsable :

- valide les demandes d'accès ;
- valide les suppressions d'accès ;
- reste propriétaire fonctionnel du partage.

Le responsable est automatiquement membre du groupe :
```text
RW
```

---

## Informations stockées dans Active Directory
La description des groupes contient les informations suivantes :
```text
Owner: jdupont
DisplayName: Jean Dupont
Job: Responsable IT
```
Ces informations permettent :

- l'identification du responsable ;
- les audits ;
- les évolutions futures ;
- les validations métiers.

Aucune base de données supplémentaire n'est nécessaire.

Active Directory reste la source de vérité.

---

## Cycle de vie
### Create Share

Entrées :
```text
Nom
Responsable
RW
RO
```

Actions :
```text
Validation Python
↓
Création Groupes AD
↓
Création Répertoire
↓
Affectation ACL
↓
Ajout Membres
```

### Ajout d'un membre
Conditions :
```text
Partage existant
Utilisateur existant dans AD
Validation du responsable
```
Actions :
```text
Ajout groupe RW
ou
Ajout groupe RO
```

### Suppression d'un membre
Conditions :
```text
Partage existant
Validation du responsable
```
Actions :
```text
Suppression du groupe concerné
```

---

## Règles métiers

### Nom unique
Interdit:
```text
CHIFFRAGE
```
si :
```text
\\SRV-RSAT\SHARE\CHIFFRAGES
```
existe déjà.

### Responsable obligatoire
Chaque partage doit posséder un responsable.

### Responsable existant
Le responsable doit exister dans Active Directory.

### Responsable RW obligatoire
Le responsable est automatiquement membre du groupe :
```text
RW
```

### Membres existants
Tous les utilisateurs doivent exister dans l'AD

### Groupes uniques
Les groupes :
```text
GRP_<NOM>_RW
GRP_<NOM>_RO
```
ne doivent pas déjà exister.

### Répertoire unique
Le répertoire cible ne doit pas déjà exister.

---

## Répartition des responsabilités
### Python
Responsable :
```text
Validation métier
Validation LDAP
Validation nomenclature
Validation existence répertoire
Construction modèles
```

### Powershell
Responsable de :
```text
Création groupes AD
Création dossier
Configuration ACL
Gestion membres
```