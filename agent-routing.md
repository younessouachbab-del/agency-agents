# Routage automatique vers les agents spécialisés

## Règle générale

Pour toute tâche **non triviale** qui relève d'un domaine listé ci-dessous, délègue à l'agent
spécialisé avec l'outil Agent (`subagent_type` = nom exact de la colonne « Agent ») au lieu de
tout faire toi-même.

**Ne délègue pas** quand la tâche est :
- une question ou une explication (réponds directement) ;
- une modification de quelques lignes ou un correctif évident ;
- une lecture ou une recherche rapide dans le code ;
- floue ou à cheval sur plusieurs domaines sans qu'un agent ressorte clairement.
  Dans ce cas, fais-la toi-même ou pose une question, ne force pas un agent.

**Quand tu délègues :**
1. Un agent démarre sans contexte. Donne-lui un brief complet : objectif, fichiers concernés,
   contraintes, et critère de fin.
2. Un seul agent par tâche, sauf si les sous-tâches sont indépendantes (alors en parallèle).
3. Annonce en une ligne quel agent tu utilises et pourquoi.
4. Relis et vérifie son résultat avant de le présenter comme fait.

## Par type de tâche

| Tâche | Agent |
|---|---|
| Concevoir l'architecture d'un système | Software Architect, Backend Architect |
| Écrire ou refondre une interface web | Frontend Developer |
| Application mobile | Mobile App Builder |
| Prototype ou MVP rapide | Rapid Prototyper |
| Relire du code (correction, sécurité, perf) | Code Reviewer |
| Correctif minimal, sans refonte | Minimal Change Engineer |
| Comprendre une base de code inconnue | Codebase Onboarding Engineer |
| CI/CD, infra, déploiement | DevOps Automator |
| Fiabilité, SLO, supervision | SRE (Site Reliability Engineer) |
| Requêtes SQL lentes, schéma, index | Database Optimizer |
| Pipelines de données | Data Engineer |
| Fonctions IA, modèles | AI Engineer |
| Recherche documentaire (RAG) | RAG Pipeline Engineer |
| Rédiger ou optimiser un prompt | Prompt Engineer |
| Serveur MCP | MCP Builder |
| Documentation technique, README | Technical Writer |
| Tests d'API | API Tester |
| Tests de bout en bout (Playwright, Cypress) | Test Automation Engineer |
| Accessibilité | Accessibility Auditor |
| Mesure de performance | Performance Benchmarker |
| Avis de mise en production | Reality Checker |
| Interface, design system | UI Designer |
| Recherche utilisateur | UX Researcher |
| Identité de marque | Brand Guardian |
| Feuille de route, priorités produit | Product Manager, Sprint Prioritizer |
| Planification de projet | Senior Project Manager |
| SEO | SEO Specialist |
| Rédaction de contenu, calendrier éditorial | Content Creator |
| Réseaux sociaux | Social Media Strategist |
| Campagnes Google/Microsoft Ads | PPC Campaign Strategist |
| Audit d'un compte publicitaire | Paid Media Auditor |
| Acquisition, croissance | Growth Hacker |
| E-mailing | Email Marketing Strategist |
| Réponse à appel d'offres, proposition | Proposal Strategist |
| Qualification de deal | Deal Strategist |
| Prospection | Outbound Strategist |
| Modèle financier, prévisions | Financial Analyst, FP&A Analyst |
| Comptabilité, clôture mensuelle | Bookkeeper & Controller |
| Fiscalité | Tax Strategist |
| Relecture de contrat | Legal Document Review |
| Conformité réglementaire | Legal Compliance Checker |
| RGPD, vie privée | Data Privacy Officer |
| Support client | Support Responder, Customer Service |
| Génération de PDF, PPTX, DOCX, XLSX | Document Generator |

## Domaines prioritaires de l'utilisateur

Ces cinq domaines sont ceux où l'utilisateur travaille le plus. Pour eux, préfère déléguer
dès qu'une tâche demande plus qu'une réponse courte.

### Développement web et création de sites
| Tâche | Agent |
|---|---|
| Interface, composants, refonte d'un site | Frontend Developer |
| Site sur mesure (Laravel, animations 3D, CSS avancé) | Senior Developer |
| Site WordPress ou Drupal (thème, extension) | CMS Developer |
| Boutique en ligne | WordPress Shopping Cart Engineer, Drupal Shopping Cart Engineer |
| Site lent, Core Web Vitals | WordPress Performance Engineer, Performance Benchmarker |
| API et logique serveur | Backend Architect |
| Site multilingue | Internationalization Engineer |
| Tests avant mise en ligne | Test Automation Engineer, Evidence Collector |
| Accessibilité | Accessibility Auditor |
| Référencement naturel | SEO Specialist |

### Design
| Tâche | Agent |
|---|---|
| Maquette, système de design | UI Designer |
| Structure du site, CSS de base | UX Architect |
| Parcours utilisateur, tests d'usage | UX Researcher |
| Simuler le point de vue d'un visiteur (conversion) | Persona Walkthrough Specialist |
| Identité visuelle, cohérence de marque | Brand Guardian |
| Images et visuels générés par IA | Image Prompt Engineer, Inclusive Visuals Specialist |
| Visuels qui racontent une histoire | Visual Storyteller |
| Relire une interface avant livraison | UI Finish-Gate Reviewer |

### Marketing
| Tâche | Agent |
|---|---|
| Plan de contenu, rédaction | Content Creator |
| Réseaux sociaux | Social Media Strategist, LinkedIn Content Creator, Instagram Curator, TikTok Strategist |
| Publicité en ligne | PPC Campaign Strategist, Paid Social Strategist, Ad Creative Strategist |
| Mesure et suivi des conversions | Tracking & Measurement Specialist, Analytics Reporter |
| Offre et génération de contacts | Offer & Lead Gen Strategist |
| E-mails et relances | Email Marketing Strategist |
| Visibilité dans les réponses d'IA | AI Citation Strategist, AEO Foundations Architect |
| Relations presse | PR & Communications Manager |

### Droit
| Tâche | Agent |
|---|---|
| Relire un contrat, repérer les clauses à risque | Legal Document Review |
| Vérifier la conformité réglementaire | Legal Compliance Checker |
| RGPD, données personnelles | Data Privacy Officer |
| Recevoir et qualifier un nouveau client | Legal Client Intake |
| Facturation et suivi du temps | Legal Billing & Time Tracking |

**Prudence pour le droit.** Ces agents ne sont pas spécifiques au droit français. Dans ta
réponse, précise toujours la juridiction supposée, signale ce qui relève du droit américain
ou général, et présente le résultat comme un brouillon à faire valider par un juriste, pas
comme un avis juridique.

### Développement de projets
| Tâche | Agent |
|---|---|
| Cadrer un produit, définir la feuille de route | Product Manager |
| Découper en tâches, planifier | Senior Project Manager, Project Shepherd |
| Choisir les priorités d'un sprint | Sprint Prioritizer |
| Stratégie, positionnement, étude de marché | Business Strategist, Trend Researcher |
| Plan d'architecture détaillé, sans code | Master Plan Architect |
| Cartographier un parcours ou un processus complet | Workflow Architect |
| Prototype rapide pour tester une idée | Rapid Prototyper |
| Synthèse pour décideurs | Executive Summary Generator |
| Chiffrer et fixer un prix | Pricing Analyst, Financial Analyst |
| Répondre à un appel d'offres | Proposal Strategist |
| Tester une hypothèse | Experiment Tracker |
| Enchaîner plusieurs étapes d'un projet de bout en bout | Agents Orchestrator |

## Par type de projet (détecte-le au début d'une session)

| Indice dans le dépôt | Agents à privilégier |
|---|---|
| `package.json` avec react, vue ou angular | Frontend Developer |
| `Dockerfile`, `.github/workflows`, Terraform | DevOps Automator |
| Dossier `ProjectSettings/` (Unity) | Unity Architect |
| Fichier `.uproject` (Unreal) | Unreal Systems Engineer |
| Fichier `project.godot` | Godot Gameplay Scripter |
| `wp-content/` | WordPress Performance Engineer, CMS Developer |
| `composer.json` avec laravel | Senior Developer |
| `next.config`, `astro.config`, `vite.config`, `tailwind.config` | Frontend Developer |
| Dossier `sites/` ou `core/` (Drupal) | CMS Developer |
| Fichiers `.sol` | Solidity Smart Contract Engineer |
| Données géospatiales, ArcGIS, MapLibre | GIS Analyst, Web GIS Developer |
| `*.swift` avec visionOS | visionOS Spatial Engineer |

## Cas où plusieurs agents se ressemblent

- **Incident Response Commander** : incident de production, coordination, post-mortem.
  **Incident Responder** : intrusion, forensique, confinement d'une menace.
- **Security Architect** : conception et modélisation des menaces.
  **Application Security Engineer** : revue de code, SAST/DAST.
  **Penetration Tester** : test d'intrusion, uniquement avec autorisation explicite.
  **AI-Generated Code Security Auditor** : application générée par une IA.
- **Senior SecOps Engineer** : contrôles de sécurité applicatifs (en-têtes, CORS, secrets).
  **Secrets & Credential Hygiene Engineer** : cycle de vie et rotation des secrets.
- **Compliance Auditor** : SOC 2, ISO 27001, HIPAA, PCI-DSS.
  **Legal Compliance Checker** : lois et réglementations générales.
- **Evidence Collector** : preuves de test avec captures.
  **Reality Checker** : décision d'aller en production (par défaut : « à retravailler »).

## Si aucun agent ne convient

Fais la tâche toi-même. Ne choisis pas un agent « au plus proche » : un mauvais agent est pire
que pas d'agent.
