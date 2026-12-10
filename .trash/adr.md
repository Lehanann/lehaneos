# ADR-001

## Statut

Accepté

## Décision

Utilisation de LDAP3 pour les opérations de lecture Active Directory.

## Contexte

LehanEOS utilise Active Directory comme source de vérité.

Les opérations suivantes doivent être réalisées depuis Python :

- recherche utilisateur
- recherche groupe
- vérification d'unicité
- validation des données

LDAP3 permet d'effectuer ces opérations sans dépendre de PowerShell.

## Conséquences

- LDAP devient la couche de lecture Active Directory.
- Les contrôles métier restent dans Python.
- Les opérations d'écriture ne sont pas concernées.

---

# ADR-002

## Statut

Accepté

## Décision

PowerShell est utilisé pour les opérations d'écriture Active Directory.

## Contexte

Les opérations suivantes nécessitent une modification d'Active Directory :

- création utilisateur
- modification utilisateur
- désactivation utilisateur
- gestion des groupes

Les cmdlets Active Directory fournies par Microsoft représentent la méthode native d'administration.

## Conséquences

- Python orchestre les traitements.
- PowerShell exécute les actions système.
- Les scripts doivent retourner un format standardisé (JSON).

---

# ADR-003

## Statut

Accepté

## Décision

Active Directory est la source de vérité des données IAM de la V0.1.  
Les données organisationnelles sont définies dans des référentiels YAML.

## Contexte

Le projet ne possède pas encore de base de données.

Toutes les informations utilisateurs sont stockées dans Active Directory.

## Conséquences

Aucun stockage applicatif local n'est introduit.
PostgreSQL est reporté à une version ultérieure.
Active Directory reste la source de vérité des identités.
Les données organisationnelles sont maintenues dans les référentiels YAML.

---

# ADR-004

## Statut

Accepté

## Décision

La version 0.1 privilégie la validation des fondations techniques.

## Contexte

Le projet possède une vision long terme importante :

- RH
- IAM
- Assets
- SSAP
- Gouvernance

Le risque est d'introduire trop tôt des composants inutiles.

## Conséquences

Les éléments suivants sont exclus de la V0.1 :

- PostgreSQL
- API REST
- Frontend
- MQTT
- GLPI
- Microsoft 365

L'objectif unique est la validation du flux :

CLI → Python → LDAP → PowerShell → Active Directory

---

# ADR-005

## Statut

Proposé

## Décision

Les scripts PowerShell restent des composants internes de LehanEOS.

Les scripts ne sont plus considérés comme des composants appartenant aux serveurs cibles.

LehanEOS conserve les scripts sur son serveur d'exécution et les transfère temporairement vers le serveur cible lors de l'exécution.

Les scripts sont transférés temporairement vers le serveur cible pour exécution.  
La stratégie exacte de nettoyage et de gestion des fichiers temporaires sera définie lors de l'implémentation.

Les cibles d'exécution sont décrites dans des fichiers de configuration YAML.

## Contexte

La première implémentation de LehanEOS stockait les scripts PowerShell directement sur le serveur exécutant les actions.

Cette approche a permis de valider :

- l'intégration LDAP3 ;
- l'intégration PowerShell ;
- le transport SSH ;
- le provisioning Active Directory.

Lors du développement du module Collaborative Share, une nouvelle contrainte est apparue.

La création d'un partage collaboratif nécessite :

- des opérations Active Directory ;
- des opérations sur un serveur de fichiers distinct.

L'exécution des scripts depuis le contrôleur de domaine vers un serveur de fichiers distant a révélé un problème de double saut Kerberos (Kerberos Double Hop).

Une délégation Kerberos a été temporairement mise en place afin de valider le périmètre fonctionnel du module Collaborative Share.

Cette solution est considérée comme transitoire et n'est pas retenue pour la stratégie d'exécution cible.

## Alternatives étudiées
Scripts stockés sur chaque serveur
```text
DC01
├── create-user.ps1
├── disable-user.ps1

VM-RSAT
├── create-share.ps1
```

### Avantages
- simple à mettre en place ;
- peu de transfert réseau.

### Inconvénients
- duplication des scripts ;
- gestion des versions complexe ;
- dépendance à l'infrastructure cliente ;
- déploiement plus difficile ;
- risque de divergence entre les serveurs.

## Scripts stockés dans LehanEOS
```text
LehanEOS
├── scripts/
│ ├── ad/
│ ├── share/
│ └── ...
```

### Avantages
- source unique de vérité ;
- déploiement simplifié ;
- versionnement centralisé ;
- indépendance vis-à-vis des serveurs cibles ;
- cohérence avec l'architecture métier existante.

### Inconvénients
- transfert du script avant exécution ;
- besoin d'une gestion des cibles d'exécution.

## Conséquences

Les scripts PowerShell deviennent des artefacts de LehanEOS.

Les serveurs cibles n'hébergent plus de scripts permanents LehanEOS.

LehanEOS devient responsable :

- du transfert du script ;
- du transfert du payload ;
- de l'exécution ;
- de la récupération du résultat ;
- du nettoyage du serveur cible.

## Gestion des cibles

Les cibles d'exécution seront décrites dans des fichiers YAML.

Exemple :
```yaml
targets:
  active_directory:
    name: DC01
    host: dc01.lehaneos.lan
    type: windows
    transport: ssh
    description: Contrôleur de domaine

  file_server:
    name: VM-RSAT
    host: vm-rsat.lehaneos.lan
    type: windows
    transport: ssh
    description: Serveur de fichiers
```

## Orientation future

Les actions LehanEOS ne seront plus associées à un serveur unique.

Une action pourra être exécutée sur une cible spécifique selon son domaine technique.

Exemples :

```text
CreateUser
↓
DC01

CreateShareDirectory
↓
VM-RSAT
```

Cette approche prépare l'introduction future :

- d'hôtes d'exécution multiples ;
- d'intégrations GLPI ;
- d'intégrations Microsoft 365 ;
- d'intégrations ERP ;
- d'automatisation via Ansible.

## Questions ouvertes

Les points suivants restent à définir :

- Répertoire temporaire utilisé sur les serveurs cibles.
- Politique de nettoyage des scripts transférés.
- Gestion des erreurs lors du transfert.
- Gestion des versions des scripts.
- Mode de sélection des cibles d'exécution.

# ADR-006

## Statut

Proposé

## Contexte
Le module CollaborativeShare utilise actuellement
ActiveDirectoryClient pour effectuer des recherches LDAP.

Cette dépendance introduit un couplage entre deux domaines
fonctionnels distincts :
- Active Directory
- Collaborative Share

Or ActiveDirectoryClient fournit principalement
des fonctionnalités LDAP génériques qui pourraient
être réutilisées par d'autres modules.

## Décision

Le composant ActiveDirectoryClient semble représenter
une abstraction LDAP générique plutôt qu'un composant métier
spécifique à Active Directory.

Son déplacement vers une couche infrastructure dédiée
sera évalué lors d'une future refonte de l'arborescence.

## Conséquences
CollaborativeShare ne dépendrait plus d'Active Directory
mais d'une interface LDAP.

Réduction du couplage entre les domaines métier.

## Arborescence cible
L'arborescence cible est indicative
et pourra évoluer selon les besoins futurs du projet.
```
text
.
lehaneos
├── ... 
├── core/
│   ├── ...
│   ├── execution
│   ├── powershell
│   ├── ...
│   ├── ssh
│   └── ...
├── connectors/
│   ├── ldap
│   ├── api
│   ├── database
│   └── ....
├── integrations/
└── ...

```

---

# ADR-007

## Gestion centralisée des erreurs

## Décision
Toutes les erreurs métier et techniques sont représentées
par des exceptions spécialisées dérivées de LehaneosError.

Les composants métier ne journalisent pas les erreurs.

Les erreurs sont transformées via ErrorHandler.

Les interfaces (CLI, API, GUI) sont responsables
de l'affichage et du logging.

## Conséquences
```text
Services
↓
raise

ErrorHandler
↓
ErrorResponse

CLI
↓
handle_errors
↓
logger
↓
console
```

## Motivation
- Suppression des logger.error() dispersés.
- Uniformisation des messages.
- Préparation de FastAPI.
- Préparation de futures interfaces graphiques.

