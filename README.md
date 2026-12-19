# LehanEOS

**Infrastructure & Automation Platform**  
**Version fonctionnelle : V1 | Identity & Access Management & Collaborative Share**

LehanEOS est une plateforme modulaire d'orchestration du système d'information. Elle centralise des opérations métier et techniques sans chercher à remplacer les systèmes existants : Active Directory, serveurs de fichiers et, à terme, d'autres applications d'entreprise.

> **État du projet :** V1 fonctionnelle, en phase de consolidation. Le portail Web, le SIRH et la base PostgreSQL ne sont pas encore implémentés.

## Fonctionnalités disponibles

### Identity & Access Management (IAM)

Gestion du cycle de vie des comptes Active Directory :

- création d'un compte avec validation des référentiels organisationnels ;
- désactivation et déplacement dans l'OU `Disabled` ;
- réactivation depuis l'OU `Disabled` ;
- suppression contrôlée d'un compte désactivé ;
- réinitialisation de mot de passe.

Commandes principales :

```shell
lehaneos user create --firstname John --lastname Doe
lehaneos user disable --username jdoe
lehaneos user enable --username jdoe
lehaneos user delete --username jdoe
lehaneos user reset-password --username jdoe
lehaneos user list --ou Users
lehaneos user show --username jdoe
lehaneos group list --ou Departments
lehaneos group list --ou Services
lehaneos group list --ou Security
lehaneos group list --ou Shared
lehaneos group members --group-name GRP_DEPT_COMMERCIAL
```

Les paramètres complets sont disponibles avec `--help` sur chaque commande.

### Collaborative Share

- création de partages collaboratifs ;
- création des groupes de sécurité RW/RO ;
- gestion des membres des groupes ;
- désignation d'un responsable métier à la création.

```shell
lehaneos share create --name CHIFFRAGES --username jdoe
lehaneos share add-member --share-name CHIFFRAGES --username pmartin --access-mode RW
lehaneos share remove-member --share-name CHIFFRAGES --username pmartin
```

Les groupes de partage suivent les conventions `GRP_SHARE_<NAME>_RW` et `GRP_SHARE_<NAME>_RO`.

### Core d'orchestration

- lecture Active Directory avec `ldap3` ;
- services Python de validation métier ;
- schémas Pydantic v2 ;
- référentiels YAML pour l'organisation, les actions et les cibles ;
- moteur d'exécution (`ExecutionService`, `ExecutionPlan`, `ExecutionRunner`) ;
- exécution PowerShell distante via SSH ;
- résultats PowerShell JSON normalisés ;
- gestion centralisée des exceptions `BUSINESS`, `TECHNICAL` et `UNKNOWN`.

## Architecture

```text
CLI Typer
   |
Services IAM / Collaborative Share
   |
Validation LDAP et référentiels YAML
   |
ExecutionService -> ExecutionPlan -> ExecutionRunner
   |
SSH -> PowerShell sur le serveur Windows cible
   |
Active Directory / Serveur de fichiers
```

Le Core est indépendant de l'interface CLI. Les exceptions sont normalisées en `ErrorResponse` et présentées par un adaptateur Typer. Une future API FastAPI pourra réutiliser les mêmes services.

### Organisation du code

```text
src/lehaneos/
├── cli/
├── core/
│   ├── error_handling/
│   ├── exceptions/
│   ├── execution/
│   ├── powershell/
│   └── ssh/
├── integrations/
│   ├── iam/
│   │   ├── builders/
│   │   ├── lifecycle/
│   │   ├── repositories/
│   │   └── schemas/
│   └── collaborative_share/
└── settings/
```

Le futur module `iam/directory/` accueillera les fonctionnalités de consultation READ ONLY. L'extraction éventuelle du client LDAP vers des connecteurs partagés est encore à l'étude (ADR-006).

## Installation pour le développement

### Prérequis

- Python 3.14.4 (version de référence documentée pour l'environnement actuel) ;
- environnement Active Directory accessible ;
- PowerShell 7+ sur les serveurs d'exécution Windows ;
- accès SSH configuré sur les cibles ;
- comptes techniques et délégations adaptés aux opérations.

### Cloner le dépôt

```shell
git clone https://github.com/Lehanann/lehaneos.git
cd lehaneos
```

### Créer un environnement virtuel

```shell
python -m venv .venv
```

Linux :

```shell
source .venv/bin/activate
```

Windows PowerShell :

```powershell
.\.venv\Scripts\Activate.ps1
```

### Installer les dépendances

```shell
python -m pip install -r requirements.txt
```

> Cette procédure reprend l'installation historiquement documentée. Vérifier les dépendances et le point d'entrée CLI dans le dépôt avant de la considérer comme une procédure de déploiement reproductible.

### Configurer l'environnement

Créer un fichier `.env` à partir de `.env.example`, puis renseigner les paramètres requis par la configuration actuelle.

```shell
cp .env.example .env
```

Ne jamais versionner `.env`, les clés privées ou les secrets. Utiliser des comptes de service à privilèges minimaux et protéger les fichiers de configuration. Les noms exacts des variables doivent être vérifiés dans `.env.example` et `settings`.

### Préparer les scripts PowerShell distants

Les chemins définis dans `actions.yaml`, par exemple `C:/lehaneos/scripts/create-user.ps1`, désignent **des fichiers présents sur le serveur Windows cible**. Les scripts doivent être déployés sur les cibles concernées avant exécution.

Le transfert temporaire automatisé des scripts est une orientation future (ADR-005), **pas une fonctionnalité actuellement implémentée**.

### Vérifier le CLI

```shell
lehaneos user create --help
lehaneos user reset-password --help
```

Les commandes qui modifient Active Directory ou les partages doivent être exécutées uniquement dans un environnement de test autorisé, avec des comptes dédiés.

## Conventions et sécurité

- Documentation en français ; code et docstrings en anglais.
- Services métier responsables des validations et des modèles, scripts PowerShell responsables des opérations système.
- Erreurs typées avec code stable ; affichage utilisateur sans traceback brut.
- Journaux techniques distincts des messages affichés à l'opérateur.
- Aucun secret ou mot de passe temporaire dans les logs.
- Contrôle des clés d'hôte SSH, délégations AD et politiques de secrets à consolider avant une exposition élargie.

Consulter [les conventions](docs/CONVENTIONS.md) et [la sécurité](docs/SECURITY.md) pour les règles détaillées.

## Prochaines étapes

1. Consolider la V1 et ajouter les consultations LDAP READ ONLY : utilisateurs, groupes de sécurité et membres.
2. Construire FastAPI, Next.js et le SIRH avec une persistance PostgreSQL / SQLAlchemy adaptée aux données RH.
3. Développer le SSAP.
4. Étendre l'orchestration avec Ansible, d'abord pour les mises à jour de VM.

Microsoft 365 et GLPI restent des évolutions conditionnelles selon les environnements disponibles et les besoins validés.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Décisions d'architecture (ADR)](docs/ADR.md)
- [IAM](docs/IAM.md)
- [Collaborative Share](docs/COLLABORATIVE-SHARE.md)
- [Infrastructure Active Directory](docs/ACTIVE-DIRECTORY.md)
- [Conventions](docs/CONVENTIONS.md)
- [Sécurité](docs/SECURITY.md)
- [Roadmap](docs/ROADMAP.md)
- [TODO](docs/TODO.md)
- [Ideas](docs/IDEAS.md)

> Les chemins de documentation ci-dessus supposent des fichiers dans `docs/` avec les noms indiqués. Adapter la casse si les fichiers du dépôt utilisent des noms minuscules.

## Licence

Projet personnel en développement actif. Les conditions de licence et de redistribution restent à préciser dans un fichier de licence dédié.