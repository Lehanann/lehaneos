# Ideas - LehanEOS

**Document :** IDEAS  
**Version :** 1.1  
**Statut :** Réservoir d'idées, sans engagement de réalisation  
**Auteur :** Yohan Grondin

## Règles

Une idée peut être évaluée, fusionnée, supprimée ou promue dans le TODO et la roadmap. Sa présence ici ne constitue **ni une décision d'architecture ni un engagement de développement**.

Les travaux déjà décidés sont suivis dans `TODO.md` ; l'existant dans `IAM.md` et les décisions durables dans les ADR.

## Plateforme et Core

- Domain Events et Event Bus interne.
- Notifications transversales.
- Architecture de plugins et chargement dynamique.
- Gestion des dépendances de modules et éventuelle marketplace communautaire.
- Mécanismes de workflows et d'orchestration interdomaines.

## RH / SIRH

- Organigramme dynamique.
- Formations, compétences, habilitations et entretiens annuels.
- Mutations internes et historisation des changements organisationnels.
- Dossier collaborateur et gestion documentaire.
- Archivage automatique et génération de dossiers employés.
- Identifiant RH pseudonymisé (UUID ou autre format à évaluer).
- Portails collaborateur, manager et RH.

## IAM et accès

- Profils métiers et affectation automatique de groupes.
- Comptes temporaires et gestion des prestataires.
- Workflow d'approbation des accès.
- Provisionnement dédié des comptes administratifs.
- Accès Just-In-Time, sous réserve d'une étude de sécurité.
- Synchronisation et réconciliation des identités entre référentiels.

## Collaborative Share

- Inventaire des partages et des responsables métier.
- Détection des responsables désactivés ou ayant quitté l'entreprise.
- Proposition et validation d'un nouveau responsable.
- Analyse des droits RW/RO et des écarts de gouvernance.
- Historisation des changements de responsabilité.

## Assets et GLPI

- Affectation automatique de postes et téléphones.
- Stocks, seuils d'alerte et prévisions d'achats.
- Cycle de vie et réservation d'équipements.
- Synchronisation des actifs GLPI et création d'incidents.
- Évaluation d'un référentiel léger avant l'intégration GLPI.

## SSAP et agents

- Catalogue applicatif validé par le SI, décliné par métier, site et service.
- Installation, désinstallation et mises à jour à distance.
- Validation des demandes logicielles.
- Conformité, versions autorisées, logiciels obsolètes ou interdits.
- Gestion des packages et installations lors de l'affectation d'un poste.
- Agent Python léger, inventaire local et contrôles périodiques.
- Communication MQTT et remontée d'état des agents.

## Automatisation et infrastructure

- Scénarios Ansible avancés de provisioning et migration de VM.
- Déclenchement d'actions selon des événements métier.
- Exécution multi-canaux (Bash, Python, REST, MQTT, WebSocket) selon besoins avérés.
- Ordonnancement et automatisation de workflows.

## Intégrations externes

- Microsoft 365 : comptes, licences, groupes, boîtes partagées, Teams et offboarding (dépend d'un tenant disponible).
- ServiceNow : incidents et demandes.
- ERP et CRM : synchronisation et reporting.

## Reporting, monitoring et gouvernance

- Dashboards RH, IT et direction.
- KPI d'onboarding, offboarding et qualité des données.
- Monitoring métier, score de santé SI et corrélation d'événements.
- Réduction du bruit des alertes et gestion des faux positifs.
- Audit centralisé, journal des changements et traçabilité des opérations.
- Approbations et validation des workflows.

## Sécurité avancée

- PKI interne et signature des scripts PowerShell.
- Bastion d'administration, PAM et JIT.
- Coffre de secrets, rotation des certificats et certification des agents.
- Audit de conformité.

## Expérience utilisateur et long terme

- Intranet et portail unifiés.
- Centre de documentation et annonces internes.
- Recherche transversale et annuaire d'entreprise.
- Assistant d'administration et recherche documentaire intelligente.
- Résumé d'alertes, génération de procédures et recommandations d'onboarding.

## Notes de gouvernance documentaire

- Les sujets FastAPI, Next.js, SIRH, SSAP et Ansible déjà retenus comme orientations sont suivis dans le TODO / la roadmap ; seules leurs extensions exploratoires restent ici.
- Les évolutions des connecteurs LDAP sont suivies dans l'ADR-006 et le backlog technique, pas dupliquées comme idée libre.
