Guide de déploiement sur Render (FR)

Ce document explique comment déployer le prototype web F1 Race Replay sur Render en utilisant le Dockerfile et le workflow GitHub Actions inclus dans ce dépôt.

Pré-requis
- Avoir un compte Render (https://render.com)
- Le dépôt du projet sur GitHub
- Droits d'administration sur le dépôt GitHub pour ajouter des secrets

Étapes pour déployer

1) Créer un service Web sur Render
- Connecte ton compte GitHub à Render (via l'interface Render -> New -> Web Service -> Connect Repository).
- Sélectionne le dépôt et la branche (par défaut `main`).
- Choisis **Environment: Docker** (le Dockerfile à la racine du dépôt sera utilisé).
- Active **Auto Deploys** si tu souhaites que chaque push sur `main` déclenche un déploiement automatique.

2) Obtenir un Render API key
- Dans Render, va dans **Account Settings -> API Keys** et crée une nouvelle API key (type: "Service" ou "Account API Key").
- Copie la clé (valeur longue). Elle sera utilisée comme secret GitHub `RENDER_API_KEY`.

3) Récupérer le Service ID de ton service Render
- Une fois le service créé, ouvre la page du service dans Render.
- Dans l'URL ou dans les paramètres du service tu trouveras un identifiant (`SERVICE_ID`) du service (ex: `srv-xxxxxxx`).
- Copie cet identifiant (c'est la valeur à mettre dans le secret `RENDER_SERVICE_ID`).

4) Ajouter les secrets GitHub
- Ouvre ton dépôt sur GitHub → Settings → Secrets and variables → Actions → New repository secret.
- Ajoute ces deux secrets:
  - `RENDER_API_KEY` : la clé API générée à l'étape 2
  - `RENDER_SERVICE_ID` : l'identifiant du service Render (étape 3)

5) Tester le déploiement automatique
- Push une branche ou merge sur `main`. Le workflow GitHub Actions (`.github/workflows/deploy-to-render.yml`) construit une image Docker et la pousse sur GitHub Container Registry. Si les deux secrets sont présents, il déclenche ensuite la création d'un déploiement sur Render via l'API.
- Sur GitHub: va dans **Actions** → clique sur la run correspondante pour voir les logs.
- Sur Render: va dans la page du service → onglet **Deploys** pour suivre l'évolution et voir les logs de démarrage.

Dépannage rapide
- Si l'Action GitHub échoue: vérifie les logs pour voir si l'erreur est une étape `docker/build` ou l'appel à l'API Render. Assure-toi que le secret `RENDER_API_KEY` est valide.
- Si Render déploie mais l'app ne démarre: consulte les logs sur Render (Startup logs). Certaines dépendances natives peuvent manquer; ajoute des paquets dans le `Dockerfile` si nécessaire.
- Pour forcer une recomputation des données FastF1: supprime le contenu du dossier `computed_data/` ou relance le backend avec l'option `--refresh-data`.

Notes de sécurité
- Garde `RENDER_API_KEY` confidentiel (ne le commite jamais dans le repo).
- Le workflow utilise `GITHUB_TOKEN` pour push sur GHCR; aucun autre secret n'est nécessaire sauf pour déclencher le déploiement Render.

Support
- Si tu veux, je peux t'aider à finaliser le service Render (par ex. config d'environnement, variables supplémentaires), ou préparer un Pull Request avec quelques améliorations de démarrage. Dis-moi si tu veux que je m'en occupe et donne-moi ton pseudo GitHub si tu veux que je crée une PR directement.
