# Architecture LehanEOS
**Version** : 1.0 
**Auteur** : Yohan Grondin
**Dernière mise à jour** : 2026-10-07

---

## Vision

LehanEOS est une plateforme modulaire d'orchestration d'entreprise.

L'objectif est de fournir un socle permettant d'intégrer progressivement
plusieurs domaines métiers :

- Identity & Access Management (IAM)
- Ressources Humaines (RH)
- Self-Service Application Portal (SSAP)
- Gestion des actifs
- Intégrations externes

LehanEOS n'a pas vocation à remplacer les solutions existantes
(Active Directory, GLPI, ERP, CRM, etc.) mais à les orchestrer au travers
d'une expérience utilisateur unique.

La première étape du projet consiste à valider les fondations techniques de la plateforme au travers de plusieurs cas d'usage :

- Identity & Access Management (IAM)
- Provisioning Active Directory
- Gestion de partages collaboratifs

Ces premiers domaines permettent de valider les mécanismes d'orchestration, de contrôle métier et d'exécution technique qui serviront de base aux futures intégrations.

---

## Principes d'architecture
### Sources de vérité

LehanEOS distingue les données métier des données techniques.

**Référentiel métier**

Les informations organisationnelles sont définies dans des fichiers YAML :

- organization.yaml
- service.yaml 
- job.yaml

Ces fichiers décrivent :
```text
Entreprise
↓
Département
↓
Service
↓
Métier
```


Ils constituent la source de vérité métier de la plateforme.

### Référentiel technique

Les systèmes cibles restent les sources de vérité techniques :

- Active Directory
- GLPI
- Microsoft 365
- ERP
- CRM

LehanEOS ne remplace pas ces solutions, mais les orchestre.

### Architecture modulaire

Le projet adopte une architecture orientée domaine (Domain Based Architecture).

Chaque domaine métier possède son propre espace :

- **iam/**
- **rh/**
- **ssap/**
- **assets/**

Chaque module est responsable de ses composants métier et de ses intégrations.

Cette approche facilite :

- la maintenance
- les évolutions futures
- la séparation des responsabilités
- l'ajout de nouveaux modules

### Pourquoi une architecture par domaine ?

Deux approches ont été étudiées :

#### Architecture par couches
```text
api/
services/
repositories/
models/
```

Cette approche est adaptée aux applications simples reposant
sur un périmètre métier unique.

#### Architecture par domaine
```text
rh/
iam/
assets/
```

Cette approche est privilégiée dans LehanEOS car le projet a
vocation à accueillir plusieurs domaines métiers indépendants.

Chaque module reste autonome et peut évoluer sans impact
important sur les autres modules.

---

## Architecture V0.1

La version 0.1 a pour objectif de valider les fondations techniques du projet.

Technologies retenues :

- Python
- Typer
- LDAP3
- PowerShell
- Active Directory

Éléments volontairement exclus :

- Base de données
- API REST
- Frontend
- MQTT
- Microsoft 365
- GLPI

Les premiers flux validés reposent sur le modèle suivant :

```text
Utilisateur
↓
CLI
↓
Services métier
↓
Validation LDAP
↓
Construction des modèles de provisioning
↓
PowerShell
↓
Systèmes cibles
```

Exemple:
```text
Utilisateur
↓
IAM
↓
Active Directory

Utilisateur
↓
Collaborative Share
↓
Active Directory
↓
Serveur de fichiers
```


---

## Structure du projet
```text
LehanEOS/
├── docs/
│   ├── roadmap.md
│   ├── conventions.md
│   ├── architecture.md
│   ├── security.md
│   └── active-directory.md
├── src/
│   └── lehaneos/
|       ├── cli/
│       ├── core/
│       │   ├── logging.py
│       │   └── powershell_runner.py
|       ├── integrations/
|       |    └──  active_directory/ Cette structure représente la version 0.1 du projet. Les modules métier seront introduits progressivement selon la roadmap.
│       ├── settings/
│       │   └── config.py
|       ├── utils/
│       └── main.py
├── tests/
├── scripts/
│   └── powershell/
├── .env.example
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Exécution des actions techniques
Les règles métier sont portées par LehanEOS. 

Les scripts PowerShell sont volontairement maintenus simples et ne contiennent pas de logique métier. 

Ils reçoivent des données déjà validées et construites par les services Python puis exécutent l'action technique demandée. 
### Approche initiale 

La première implémentation stockait les scripts PowerShell sur le serveur cible exécutant les actions. 

Cette approche a permis de valider rapidement : 
- le provisioning Active Directory ; 
- l'intégration PowerShell ; 
- le transport SSH. 

### Limite rencontrée 

Lors du développement du module Collaborative Share, certaines opérations nécessitaient : 
- des actions Active Directory ; 
- des actions sur un serveur de fichiers distinct. 

La création des partages collaboratifs a révélé un problème de double saut (Kerberos Double Hop) entre le contrôleur de domaine et le serveur hébergeant les partages. 

Une délégation Kerberos temporaire a été utilisée afin de valider le domaine métier. 

### Orientation retenue
Les scripts PowerShell sont considérés comme des composants de LehanEOS. 

Ils ne doivent pas être considérés comme des composants appartenant aux serveurs cibles. 

L'orientation retenue consiste à : 
- stocker les scripts dans LehanEOS ; 
- transférer le script à exécuter ; 
- transférer les données du provisioning ;
- exécuter l'action sur le serveur cible approprié ;
- récupérer une réponse standardisée. 

Cette approche permettra à terme de supporter plusieurs systèmes distincts sans imposer une architecture particulière aux environnements clients.

---

## Évolution prévue

### V0.1

- Core
- Active Directory
- LDAP
- PowerShell
- CLI

### V1

- IAM
- RH

### V2

- Assets
- GLPI
- Microsoft 365

### V3

- SSAP
- MQTT

### V4

- Automatisation
- Reporting

### V5

- Gouvernance

---

## Séparation des responsabilités

Python :
Logique métier et orchestration.

PowerShell :
Exécution des actions système.

YAML : 
Référentiel métier de la plateforme.

LDAP :
Lecture et contrôle des données Active Directory.

Active Directory :
Source de vérité des objets IAM.

Connecteurs :
Couche d'intégration vers les systèmes externes.

LehanEOS :
Validation, orchestration et construction des modèles métier.

---

## Règles d'architecture

- Aucun composant ne doit être introduit avant qu'un besoin réel ne soit identifié.
- La V0.1 privilégie la simplicité à la complétude fonctionnelle.
- Une fonctionnalité doit être validée de bout en bout avant l'introduction d'une nouvelle technologie.
- Le code métier ne doit pas dépendre directement d'une intégration externe.
- Les échanges avec Active Directory passent par le module integrations.
- Les échanges avec GLPI passent par le module integrations.
- Les modules métier doivent rester indépendants.
- Les services ne doivent pas accéder directement à la base de données.
- Les accès aux données passent par les repositories.
