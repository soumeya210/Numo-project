# Numo – Frontend

Application React + TypeScript + Vite (Tailwind 4) qui consomme l'API Django existante.
**Le backend est en lecture seule : ce dossier ne le modifie jamais.**

> État : Étapes 1 à 4 terminées (mise en place, couche API, mise en page des 4 tableaux de bord,
> authentification et routes protégées). **Les tableaux de bord n'affichent pas encore de données**
> (« — » et états vides) : l'intégration des endpoints et le CRUD viennent à l'étape suivante.

## Routes

| Route | Accès |
|---|---|
| `/` | site vitrine (français) |
| `/login` | connexion (`POST /auth/api/auth/login/`) |
| `/parent`, `/educator`, `/admin`, `/system` | tableau de bord du rôle `parent`, `educator`, `admin`, `system_admin` ; un autre rôle est redirigé vers son propre tableau de bord, sans session → `/login` |

## Lancer

```bash
cd frontend
npm install
cp .env.example .env.local     # optionnel, les valeurs par défaut suffisent
npm run dev                    # http://localhost:5173
```

Autres commandes : `npm run typecheck`, `npm test`, `npm run build`, `npm run preview`.

## Connexion à l'API

Le backend n'envoie aucun en-tête CORS. En développement, Vite sert de proxy (même origine) :

| Le navigateur appelle | Vite transmet à (`VITE_PROXY_TARGET`, défaut `http://127.0.0.1:8080`) |
|---|---|
| `/auth/api/auth/login/` | Traefik → service d'authentification (Traefik retire `/auth`) |
| `/api/<ressource>/`     | Traefik → service API métier |

Prérequis : la pile backend (Traefik, services auth/API, MySQL, RabbitMQ) doit tourner.
Pour la production, servir ce frontend derrière la même passerelle Traefik, ou demander
à l'équipe backend d'activer CORS. Les chemins `/api` et `/auth` sont réservés (pas de route
React avec ces préfixes).

## Structure

```
frontend/
├── design-references/      exports de maquettes d'origine (copies intactes)
├── src/
│   ├── api/                types (depuis les serializers), services, capabilities (miroir de permissions.py)
│   ├── auth/               AuthContext (expiration du jeton), RequireRole, LoginPage
│   ├── layout/             DashboardLayout (sidebar + en-tête), contexte d'en-tête
│   ├── dashboards/         navigation par rôle (config.ts), pages d'accueil, pages ressources
│   ├── components/         icônes (tirées des maquettes), composants d'interface partagés
│   ├── lib/                apiClient (point d'accès réseau unique), session, rôles, queryClient
│   ├── config/env.ts       URLs de base
│   ├── marketing/          site vitrine (contenu inchangé, page « / »)
│   └── styles/             index.css (Tailwind + jetons numo-*), dashboard.css (styles des tableaux de bord, sous .numo-app)
├── scripts/                outil ponctuel utilisé pour isoler le CSS du site vitrine (non utilisé au build)
```

## Authentification

- `POST /auth/api/auth/login/` → jeton JWT de 15 min, stocké dans `sessionStorage`.
- Aucun endpoint de refresh ni de déconnexion : une session expirée ou invalide est effacée et
  l'utilisateur est renvoyé vers la connexion ; « se déconnecter » = effacer la session côté client.
- Rôles : `parent`, `educator`, `admin`, `system_admin`.

## Absences : « envoyée » ≠ « confirmée »

`POST /absence-requests/` répond `202 queued` : la demande est **acceptée pour traitement en
arrière-plan**. Le worker se contente de l'enregistrer dans les logs : aucune absence n'est
enregistrée, aucun e-mail n'est envoyé. L'interface devra le dire clairement.

## Exclus volontairement

Médias (écart possible serializer/modèle), gestion des utilisateurs/personnel, métriques plateforme,
journaux/incidents, paramètres, permissions, paiement en ligne, téléversement de fichiers, messagerie.

## À vérifier (avec le backend réellement lancé)

1. Une erreur de jeton arrive-t-elle en **403** (probable : `JWTAuthentication` n'a pas d'en-tête
   `WWW-Authenticate`) ? Le client gère déjà 401 **et** 403 « Token has expired / Invalid token ».
2. Les listes sont-elles des tableaux simples (aucune pagination configurée) ?
3. Valeurs autorisées des colonnes à valeurs limitées (statut de présence, type de repas, quantité
   mangée, statut de paiement, genre…) : elles sont définies dans le schéma MySQL, absent du dépôt.
   Elles sont typées `string` en attendant.
4. L'administrateur système peut-il créer enfants/groupes/menus ? (`creche` est en lecture seule
   dans `ChildSerializer`.) Il ne peut pas écrire les présences, rapports, repas ni siestes.
5. Les messages d'erreur de validation DRF sont en anglais ; les messages génériques du client sont en français.
