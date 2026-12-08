# agency-skills

Cinq skills par domaine, fondés sur les agents d'`agency-agents`. Ils permettent d'utiliser les
spécialistes sur n'importe quel appareil, sans copier de fichiers à la main.

| Skill | Spécialistes | Domaine |
|---|---|---|
| `developpement-web-sites` | 23 | Interfaces, WordPress/Drupal/Laravel, boutiques, performance, accessibilité, tests, sécurité |
| `design-ui-ux` | 10 | Maquettes, système de design, recherche utilisateur, identité de marque, visuels |
| `marketing-croissance` | 18 | Contenu, SEO, réseaux sociaux, publicité, mesure, e-mailing, relations presse |
| `droit-conformite` | 5 | Contrats, conformité, RGPD, qualification client, facturation |
| `developpement-projets` | 18 | Produit, planification, stratégie, chiffrage, appels d'offres |

Chaque skill contient un `SKILL.md` court (chargé seulement quand la tâche correspond) et un
dossier `references/` avec la fiche complète de chaque spécialiste, lue à la demande.

## Installation dans Claude Code (n'importe quel appareil)

Avec Claude Code 2.1.275 ou plus récent :

```
/plugin install agency-skills --marketplace younessouachbab-del/agency-agents
```

Sur une version plus ancienne, en deux temps :

```
/plugin marketplace add younessouachbab-del/agency-agents
/plugin install agency-skills@agency-agents
```

Ouvrez ensuite une nouvelle session. Pour mettre à jour : `/plugin marketplace update`.

## Installation dans Claude.ai (web, bureau, mobile)

Chaque dossier de `skills/` peut être compressé en `.zip` (le dossier du skill à la racine de
l'archive) puis ajouté dans les réglages de Claude, rubrique des capacités / skills. La
disponibilité et les limites dépendent de votre offre et de votre version de l'application.

## Différence avec les agents installés dans `~/.claude/agents/`

- Un **agent** (sous-agent) travaille dans un contexte séparé et rend un résultat.
- Un **skill** donne à Claude la méthode du spécialiste, et Claude travaille lui-même dans la
  conversation en cours.

Les deux peuvent coexister. Les skills sont plus légers à charger : seule leur courte description
l'est en permanence, les fiches ne sont lues que si la tâche les demande.

## Prudence : droit

Les agents juridiques ne sont pas spécifiques au droit français. Le skill `droit-conformite`
impose d'indiquer la juridiction supposée et de présenter tout résultat comme un brouillon à
faire valider par un juriste.

## Mise à jour

Les fiches de `references/` sont des copies des agents du dépôt. Après avoir modifié ou ajouté
un agent, régénérez les skills depuis la racine du dépôt :

```
python3 scripts/build-skills-plugin.py
```

Le contenu des agents provient d'`agency-agents` (licence MIT, voir `LICENSE`).
