# Sécurité LehanEOS

**Version :** 1.1  
**Auteur :** Yohan Grondin  
**Statut :** Principes V1 et contrôles à confirmer

## Objectif
Appliquer la sécurité par conception et le moindre privilège aux opérations IAM, LDAP, SSH, PowerShell et aux futures interfaces API et Web.

## Principes
- Séparer comptes humains, comptes de service et privilèges d'administration.
- Ne pas utiliser de compte Domain Admin pour les opérations applicatives courantes.
- Accorder des permissions minimales sur les OU, groupes, serveurs et partages concernés.
- Traiter l'identité de l'opérateur, l'autorisation d'agir et la traçabilité comme des sujets distincts.
- Ne pas présenter comme déployé un mécanisme encore prévu ou à vérifier.

## Secrets et configuration
- Aucun mot de passe, token, secret JWT, clé privée ou chaîne de connexion sensible dans Git.
- `.env` et variables d'environnement pour le développement, avec exclusion Git et permissions locales adaptées ; un coffre de secrets est à évaluer pour les environnements durables.
- Générer des secrets aléatoires adaptés, limiter leur exposition, planifier leur rotation et révoquer immédiatement tout secret divulgué.
- Ne jamais logger les payloads de provisioning contenant des mots de passe temporaires.
### Protection des données sensibles de provisioning

Les modèles de provisioning peuvent contenir des mots de passe
temporaires et d'autres données sensibles.

Ces informations ne doivent pas être journalisées, exposées dans
les messages d'erreur ou transmises à des composants non autorisés.

Toute sérialisation de ces modèles doit être contrôlée afin de
limiter l'exposition des secrets.

## LDAP et Active Directory
- Compte de lecture LDAP dédié ; compte d'exécution des écritures distinct selon le modèle de délégation.
- Protéger les identifiants et les connexions LDAP (TLS et validation du certificat selon la configuration retenue).
- Ne pas confondre authentification au domaine et autorisation d'effectuer une action.
- Vérifier les délégations réellement déployées ; les noms de comptes et groupes figurent dans `ACTIVE-DIRECTORY.md`.
### Sécurisation des recherches LDAP

Les valeurs dynamiques utilisées dans les filtres LDAP
sont échappées avant la construction des requêtes.

Les noms utilisés pour construire des DN doivent être
validés et échappés selon les règles propres aux DN LDAP.

Les connexions LDAP utilisent des comptes techniques
dédiés et doivent être fermées après utilisation.

## SSH
- Authentification par clé lorsque adaptée ; clé privée protégée, accès restreint, rotation et révocation prévues.
- **Point de vigilance actuel :** le code `SSHManager` présenté utilise `AutoAddPolicy()` de Paramiko. Cette acceptation automatique des clés d'hôte doit être remplacée par une vérification explicite des hôtes approuvés avant une exposition élargie.
- Prévoir délais d'attente, fermeture des connexions et traitement des erreurs sans divulguer hôtes, comptes ou chemins sensibles à l'opérateur.

## PowerShell et exécution
- Scripts minimaux, opérations ciblées, résultats JSON standardisés.
- Les chemins de scripts dans `actions.yaml` sont actuellement des chemins **distants** ; le transfert temporaire des scripts est une évolution, pas une capacité acquise.
- Vérifier l'intégrité et l'origine des scripts ; évaluer signature et politiques d'exécution plus restrictives.
- Ne pas confondre succès du transport SSH et succès de la commande distante.
- Éviter l'injection de commande lors de la construction des appels distants ; contrôler les entrées et les chemins autorisés.

## Gestion des erreurs et journaux
- Les erreurs BUSINESS, TECHNICAL et UNKNOWN sont normalisées via `ErrorHandler` et `ErrorResponse`.
- Les détails de traceback sont réservés aux journaux protégés, notamment pour les erreurs inconnues.
- Restreindre les permissions, la conservation et l'accès aux logs ; éviter les données personnelles non nécessaires.
- Les messages destinés à l'opérateur ne doivent pas divulguer de secrets ou de paramètres d'infrastructure sensibles.

## Avant FastAPI / Next.js / SIRH
- Définir authentification, autorisations par rôle et contrôles au niveau des opérations.
- Évaluer SSO, sessions et JWT selon l'architecture réellement retenue.
- Sécuriser les accès à PostgreSQL, les migrations et les sauvegardes.
- Protéger les données RH par minimisation, permissions, traçabilité et politique de conservation.
- Prévoir audit des opérations sensibles et prévention des abus.

## Contrôles prioritaires
- [ ] Vérifier les délégations AD et les comptes de service effectifs.
- [ ] Remplacer ou justifier la politique d'acceptation automatique des clés SSH.
- [ ] Vérifier l'absence de secrets dans les logs, exemples et historique Git.
- [ ] Vérifier le traitement des codes retour PowerShell et des réponses invalides.
- [ ] Définir la politique de permissions et de conservation des journaux.
- [ ] Concevoir RBAC et audit avant l'ouverture de l'API.

## Évolutions non implémentées
PKI interne, signature des scripts, bastion, PAM, JIT, coffre de secrets centralisé et rotation automatisée.
