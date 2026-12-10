# TODO:

Add Pydantic validator to ensure a job defines either:

 - a service
 - or a department

but never neither.

---

Backlog technique
-----------------
- Ajouter un model_validator sur Job
    * service OU department obligatoire
    * service ET department interdits simultanément
-----------------
- refactor/iam-domain
  * introduire UserDeletion
  * introduire UserLifecycleMove
  * supprimer UserIdentityLifecycle générique

----------------
- Réduire le couplage entre les domaines Active Directory et Collaborative Share
  * Extraire les composants LDAP génériques vers une couche de connecteurs partagés.
  * Évaluer l'introduction d'un package connectors/ pour les accès aux systèmes externes (LDAP, API, Database...).

---------------
Créer une exception métier dédiée aux jobs invalides/incomplets.

---

Backlog architecture
-----------------

- Exécution multi-canaux
    - Le moteur d'exécution repose actuellement sur :
        - Action
        - Target
        - SSH
        - PowerShell

Cette approche couvre les besoins actuels de LehanEOS.

Une évolution future pourrait nécessiter plusieurs moteurs d'exécution selon le type de cible :
- PowerShell
- Bash
- Python
- API REST
- MQTT
- WebSocket

Exemple :
```text
create_user 
    ↓ 
   SSH 
    ↓ 
PowerShell
```
```text
create_ticket 
    ↓ 
  HTTPS 
    ↓ 
 API REST
```
Cette évolution n'est pas nécessaire à ce stade du projet.
Le besoin devra être validé par un cas d'usage réel (GLPI, Microsoft 365, agent MQTT, etc.) avant toute implémentation.

Amélioration
------------
Prise en charge de l'ajout et de la suppression groupés de membres pour les partages collaboratifs.

✅ SUCCESS
❌ ERROR
⚠️ WARNING
💥 CRITICAL / UNHANDLED EXCEPTION
ℹ️ INFO
🔎 DEBUG / SEARCH
🚀 START / EXECUTION
🔒 SECURITY
📄 REPORT
🎯 ACTION