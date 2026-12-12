# TODO - LehanEOS

**Version :** 2.0  
**Statut :** Backlog opérationnel  
**Périmètre :** V1 et préparation des prochaines évolutions

> Ce document contient uniquement des travaux identifiés. Les décisions d'architecture sont consignées dans les ADR ; les pistes non engagées dans IDEAS.md.

## En cours : refactoring IAM

- [x] Terminer `feature/iam-restructuring` : imports, tests et vérification des commandes CLI IAM et Collaborative Share.
- [x] Vérifier l'absence de références à l'ancien package `active_directory`.
- [x] Valider puis intégrer à `develop`.

## Prochain chantier : consultation de l'annuaire (READ ONLY)

- [ ] Créer le domaine de consultation `iam/directory/` lors de la première fonctionnalité.
- [ ] Lister les utilisateurs, avec filtrage pertinent (notamment OU).
- [ ] Consulter la fiche d'un utilisateur.
- [ ] Lister les groupes de sécurité d'une OU ciblée (notamment les sous-OU de `LehanEOS_France/Groups`).
- [ ] Lister les membres d'un groupe de sécurité.
- [ ] Définir les schémas de sortie réutilisables par CLI et future API.
- [ ] Ajouter les tests de lecture LDAP et les cas d'erreur.

## Qualité et cohérence V1

- [ ] Ajouter au modèle `Job` une validation Pydantic v2 : exactement l'un des champs `service` ou `department` doit être renseigné.
- [ ] Distinguer le poste introuvable du poste existant mais mal configuré (exception métier dédiée).
- [ ] Enrichir les tests pytest des exceptions métier et techniques critiques.
- [ ] Vérifier les commandes CLI après les refactorings transversaux.
- [ ] Revoir l'aide CLI : catalogue de commandes lisible, sans supprimer l'aide détaillée par commande.

## Backlog technique non prioritaire

- [ ] Évaluer le remplacement des modèles génériques du cycle de vie (`UserIdentityLifecycle`) par des contrats dédiés (`UserDeletion`, `UserLifecycleMove`) **après vérification de leur présence et de leurs usages actuels**.
- [ ] Étudier l'extraction des opérations LDAP génériques vers `connectors/ldap/`, ainsi que la séparation des mappers et exceptions techniques (ADR-006, statut proposé).
- [ ] Étendre l'ajout et la suppression des membres de partages à plusieurs utilisateurs par opération.
- [ ] Étudier le contrôle d'existence des scripts sur les serveurs distants ; ne pas utiliser de test d'existence local pour un chemin Windows distant.

## Évolutions planifiées : jalons, sans dates garanties

### FastAPI + Next.js + SIRH
- [ ] Définir les contrats API autour des services existants.
- [ ] Concevoir le modèle de données SIRH et la persistance PostgreSQL / SQLAlchemy.
- [ ] Définir authentification, autorisations et RBAC ; évaluer JWT et SSO selon les besoins.
- [ ] Connecter l'interface Next.js aux services exposés.
- [ ] Concevoir les workflows d'arrivée et de départ des collaborateurs.

### SSAP
- [ ] Cadrer le catalogue applicatif, les demandes, les validations et les déploiements.

### Ansible
- [ ] Évaluer l'intégration au moteur d'exécution pour la mise à jour des VM.
- [ ] Étudier ensuite les scénarios de création et migration de VM.

## Points à explorer avant décision

- Cycle de vie des propriétaires métier de partages : détecter un propriétaire désactivé, signaler le partage, organiser sa réaffectation et distinguer propriétaire métier, propriétaire NTFS et membres RW/RO.
- Exécution multi-canaux : PowerShell, Bash, Python, REST, MQTT, WebSocket. **N'introduire un nouveau runner que pour un cas d'usage confirmé.**
- GLPI / inventaire d'actifs : évaluer l'intérêt après le socle SIRH et SSAP.

## Références

- ADR-005 : stratégie cible d'exécution et gestion des scripts.
- ADR-006 : découplage des connecteurs LDAP (proposé).
- ADR-007 : gestion centralisée des erreurs.
- `IAM.md` : comportement IAM documenté.
- `IDEAS.md` : idées non engagées.
