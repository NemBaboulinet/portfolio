# Reprise — refonte du portfolio (branche `grep`)

> **COMMIT PROVISOIRE** : il sera supprimé dès sa récupération sur l'autre PC.
> Il ne doit pas être fusionné dans `main`.
>
> Sur l'autre PC, sur la branche `grep` :
> ```
> git pull
> git reset HEAD~1                  # retire le commit, garde les fichiers
> git push --force-with-lease       # le retire aussi de GitHub
> ```
> Vérifier avant que le dernier commit est bien « wip: note de reprise (provisoire) ».
> Sur le premier PC, au retour : `git fetch` puis `git reset --keep origin/grep` (retire aussi ces fichiers, inutile de les supprimer avant).

Note du 30/12/2026. Pour reprendre : « Lis REPRISE.md et on continue. »

## But
Le site visait des recruteurs dev. Avec Grep Studio, la landing s'adresse à toute personne qui cherche un développeur, sans connaissance technique. On garde la DA (noir/vert, particules, fenêtres), sans que ça fasse « IA ».

## Décidé
- `kevinbytebier.fr` : landing Grep Studio (QR actuel et cartes de visite).
- `/developpeur` : page recruteurs (poste et missions freelance).
- `/cv` : redirection vers `/developpeur`, pour le QR des prochains CV.
- Pas de portail de choix, pas de second domaine pour le moment (budget).
- Lien discret « Profil développeur » sur la landing (menu et pied de page).
- Landing en français courant, sans commandes de terminal. Le terminal va sur `/developpeur`.

## Répartition
| Sujet | Landing | `/developpeur` |
|---|---|---|
| Services | en besoins | simple lien vers la landing |
| Projets | problème et résultat | stack, choix, GitHub |
| Qui je suis | court, avec photo | parcours complet |
| Historique Git, CV | non | oui |

Données partagées : `src/data/projects.ts`, `src/data/contact.ts`, même composant de formulaire.

## Textes de la landing (premier jet)
1. Accueil : « Des sites et des outils sur mesure pour votre activité » + bouton « Parlons de votre projet ».
2. Besoins : Être visible en ligne · Ne plus tout faire à la main · Un outil pour votre métier · Réparer l'existant.
3. Réalisations : portail de suivi agricole (formulaire de tâches refondu) · export des statistiques vers Excel. Serveur Ark écarté.
4. Étapes : on en discute · proposition (contenu, délai, prix) · réalisation avec suivi · mise en ligne et prise en main.
5. Qui suis-je : « Du brûleur au clavier ».
6. Contact : « Et si on en parlait ? »

## À confirmer
- Premier échange gratuit ? Suivi après livraison ?
- Droit de citer le client Dubrulle-Downs, et un résultat concret ?
- D'autres réalisations (proche, asso, commerce) ? Des photos personnelles ?

## Où on en est
5 maquettes dans `maquettes/` (ouvrir `index.html` ; générées par `gen.py`). Choix en attente.
Suggestion de Claude : la 2 (Avant / après), avec la photo juste après l'accueil.

Ensuite : choisir, penser la version mobile d'abord, puis coder dans `src/`. Aucun code du site n'a été modifié.
