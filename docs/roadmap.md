# Roadmap LehanEOS

**Version :** 2.0  
**Auteur :** Yohan Grondin  
**Statut :** Orientation produit, jalons sans engagement calendaire

## Vision
LehanEOS vise une plateforme d'orchestration d'entreprise avec des services métier réutilisables par le CLI, une API et un portail Web. La priorité actuelle est de consolider le socle IAM et de construire une expérience SIRH utile.

## V0.1 - Fondations (jalon historique)
- Structure modulaire Python, configuration, Typer.
- LDAP en lecture, PowerShell en écriture, transport SSH.
- Premières commandes IAM et réponse JSON des scripts.

Ce jalon n'est plus le périmètre actif de développement.

## V1 - Socle fonctionnel et consolidation (actuel)
### Capacités fonctionnelles existantes
- Cycle de vie des comptes IAM : création, désactivation, réactivation, suppression, réinitialisation de mot de passe.
- Partages collaboratifs : création et gestion des membres RW/RO.
- Moteur d'exécution `ExecutionAction` / `ExecutionTarget` / `ExecutionPlan` / `ExecutionRunner`.
- Gestion centralisée des exceptions, réponses d'erreur et présentation CLI.

### Consolidation en cours / prochaine
- Finaliser la restructuration du package `integrations/iam/`.
- Ajouter les consultations READ ONLY : utilisateurs, groupes de sécurité, membres et filtres par OU.
- Renforcer les tests de non-régression et les validations des référentiels.
- Améliorer l'aide et la navigation CLI.
- Aligner documentation et conventions.

## Prochain grand jalon - Portail et SIRH
- FastAPI : exposer les services métier existants.
- PostgreSQL et SQLAlchemy : persistance des données RH, après décision sur les sources de vérité.
- Authentification et autorisations : RBAC ; évaluer JWT / SSO et la gestion sécurisée des sessions.
- Next.js : utiliser l'agencement UI/UX déjà réfléchi (sidebar, en-tête, pied de page et espace central).
- SIRH : fiches collaborateurs, entrées/sorties, workflows d'onboarding et offboarding.

## Jalon suivant - SSAP
- Catalogue applicatif, demandes, validations et déploiements.
- Définir les contrats d'exécution et l'intégration éventuelle d'agents.

## Jalon suivant - Ansible et automatisation
- Premier cas d'usage : mise à jour de VM.
- Évolution possible : création de VM et scénarios de migration.
- Étendre le moteur d'exécution seulement selon les besoins validés.

## Évolutions conditionnelles
- Assets / GLPI : à cadrer selon les besoins du SIRH et du SSAP.
- Microsoft 365 : reporté tant qu'aucun tenant de développement n'est disponible.
- MQTT, reporting avancé, ERP, CRM, gouvernance et PAM : pistes futures, non engagées.

## Principes de pilotage
- Une capacité de lecture réutilisable est prioritaire avant la multiplication des automatisations d'écriture.
- Les nouvelles interfaces réutilisent les services et contrats du Core.
- Ne pas confondre une décision acceptée, une implémentation effective et une idée.
- Le suivi des tâches concrètes est dans `TODO.md` ; les idées non engagées dans `IDEAS.md`.
