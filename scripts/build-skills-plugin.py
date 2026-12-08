#!/usr/bin/env python3
"""Regenerate plugins/agency-skills (5 domain skills) from the agent files.

Run after adding or editing agents:  python3 scripts/build-skills-plugin.py
"""
import glob, json, os, re, shutil, sys

REPO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "plugins", "agency-skills")

SKIP_TOP = {"scripts", "integrations", "examples", "strategy", "plugins"}

DOMAINS = {
  "developpement-web-sites": {
    "title": "Développement web et création de sites",
    "description": "Spécialistes du développement web et de la création de sites : interfaces (React, Vue, Angular, Tailwind, Next, Astro, Vite), sites WordPress, Drupal et Laravel, boutiques en ligne, API et back-end, performance et Core Web Vitals, accessibilité, référencement technique, tests avant mise en ligne, sécurité du code. À utiliser dès que l'utilisateur crée, refond, corrige, optimise ou audite un site ou une application web, même s'il ne cite aucun métier précis.",
    "agents": ["Frontend Developer","Senior Developer","CMS Developer","WordPress Shopping Cart Engineer","Drupal Shopping Cart Engineer","WordPress Performance Engineer","Drupal Performance Engineer","Performance Benchmarker","Backend Architect","Software Architect","Internationalization Engineer","Test Automation Engineer","Evidence Collector","Accessibility Auditor","SEO Specialist","Code Reviewer","Rapid Prototyper","DevOps Automator","Database Optimizer","API Tester","Technical Writer","Application Security Engineer","AI-Generated Code Security Auditor"],
  },
  "design-ui-ux": {
    "title": "Design d'interface et d'expérience",
    "description": "Spécialistes du design d'interface et d'expérience utilisateur : maquettes et systèmes de design, structure et CSS de base, recherche utilisateur, parcours et tests d'usage, identité de marque, visuels et images générés par IA, relecture d'une interface avant livraison. À utiliser quand l'utilisateur conçoit, critique ou améliore un design, une maquette, une identité visuelle ou un parcours utilisateur.",
    "agents": ["UI Designer","UX Architect","UX Researcher","Persona Walkthrough Specialist","Brand Guardian","Image Prompt Engineer","Inclusive Visuals Specialist","Visual Storyteller","UI Finish-Gate Reviewer","Whimsy Injector"],
  },
  "marketing-croissance": {
    "title": "Marketing et croissance",
    "description": "Spécialistes du marketing : stratégie de contenu et rédaction, référencement (SEO), réseaux sociaux (LinkedIn, Instagram, TikTok), publicité en ligne (Google, Meta), mesure et suivi des conversions, e-mailing, génération de contacts et offres, relations presse, visibilité dans les réponses des IA. À utiliser quand l'utilisateur prépare, lance, mesure ou audite une action de marketing ou de communication.",
    "agents": ["Content Creator","Social Media Strategist","LinkedIn Content Creator","Instagram Curator","TikTok Strategist","PPC Campaign Strategist","Paid Social Strategist","Ad Creative Strategist","Paid Media Auditor","Tracking & Measurement Specialist","Analytics Reporter","Offer & Lead Gen Strategist","Email Marketing Strategist","AI Citation Strategist","AEO Foundations Architect","PR & Communications Manager","SEO Specialist","Growth Hacker"],
  },
  "droit-conformite": {
    "title": "Droit et conformité",
    "description": "Spécialistes juridiques : relecture de contrats et repérage des clauses à risque, conformité réglementaire, RGPD et données personnelles, qualification d'un nouveau client, facturation d'un cabinet. À utiliser quand l'utilisateur travaille sur un contrat, des conditions générales, une mise en conformité ou une question juridique. Le résultat est toujours un brouillon à faire valider par un juriste, avec la juridiction supposée indiquée : ces agents ne sont pas spécifiques au droit français.",
    "agents": ["Legal Document Review","Legal Compliance Checker","Data Privacy Officer","Legal Client Intake","Legal Billing & Time Tracking"],
    "extra": "## Prudence obligatoire\n\nCes spécialistes ne sont pas conçus pour le droit français : plusieurs raisonnent en droit américain ou général (par exemple les comptes de fiducie du spécialiste de facturation).\n\nÀ chaque réponse :\n1. Indique la **juridiction supposée** (France, UE, États-Unis…) et dis si l'utilisateur ne l'a pas précisée.\n2. Signale ce qui relève d'un autre droit que le droit français.\n3. Présente le résultat comme un **brouillon à faire valider par un juriste**, jamais comme un avis juridique.\n4. Si tu n'es pas sûr d'une règle ou d'un article, dis-le au lieu de l'inventer.\n\n",
  },
  "developpement-projets": {
    "title": "Développement de projets et de produits",
    "description": "Spécialistes du développement de projets et de produits : cadrage produit et feuille de route, planification et découpage en tâches, priorités de sprint, stratégie et étude de marché, plan d'architecture, cartographie de processus, prototype rapide, synthèse pour décideurs, chiffrage et prix, réponse à un appel d'offres, tests d'hypothèses. À utiliser quand l'utilisateur lance, cadre, planifie ou fait avancer un projet ou un produit.",
    "agents": ["Product Manager","Senior Project Manager","Project Shepherd","Sprint Prioritizer","Business Strategist","Trend Researcher","Feedback Synthesizer","Master Plan Architect","Workflow Architect","Software Architect","Rapid Prototyper","Executive Summary Generator","Pricing Analyst","Financial Analyst","FP&A Analyst","Proposal Strategist","Experiment Tracker","Agents Orchestrator"],
  },
}

def frontmatter(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---\n", txt, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                fm.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return fm

index = {}
for p in glob.glob(os.path.join(REPO, "*", "*.md")):
    if os.path.relpath(p, REPO).split(os.sep)[0] in SKIP_TOP:
        continue
    fm = frontmatter(p)
    if "name" in fm:
        index[fm["name"]] = (p, fm.get("description", ""))

def short(desc, n=150):
    desc = re.sub(r"\s+", " ", desc).strip()
    if len(desc) <= n:
        return desc
    cut = desc[:n].rsplit(" ", 1)[0]
    return cut.rstrip(",;:.") + "…"

missing = [(d, a) for d, c in DOMAINS.items() for a in c["agents"] if a not in index]
if missing:
    print("NOMS INTROUVABLES:", missing); sys.exit(1)

# Only remove what this script generates, so a hand-written README.md survives.
for generated in ("skills", ".claude-plugin"):
    shutil.rmtree(os.path.join(OUT, generated), ignore_errors=True)
os.makedirs(os.path.join(OUT, ".claude-plugin"))

for slug, cfg in DOMAINS.items():
    assert len(slug) <= 64 and re.fullmatch(r"[a-z0-9-]+", slug), slug
    assert len(cfg["description"]) <= 1024, (slug, len(cfg["description"]))
    sdir = os.path.join(OUT, "skills", slug)
    rdir = os.path.join(sdir, "references")
    os.makedirs(rdir)
    rows = []
    for name in cfg["agents"]:
        p, desc = index[name]
        base = os.path.basename(p)
        shutil.copyfile(p, os.path.join(rdir, base))
        rows.append(f"| {name} | {short(desc)} | `references/{base}` |")
    body = f"""---
name: {slug}
description: {cfg['description']}
---

# {cfg['title']}

Ce skill regroupe {len(cfg['agents'])} spécialistes. Chacun a une fiche de référence complète
(rôle, méthode, livrables, critères de réussite) dans le dossier `references/`.

## Comment l'utiliser

1. Identifie la tâche demandée et repère dans le tableau ci-dessous le ou les spécialistes adaptés.
2. **Lis en entier la fiche** du spécialiste choisi (colonne « Fiche ») avant de commencer. Ne lis
   que les fiches nécessaires, pas tout le dossier.
3. Travaille selon sa méthode, ses livrables et ses critères de réussite.
4. Annonce en une ligne quel spécialiste tu appliques et pourquoi.
5. Si la tâche est triviale (question courte, correction de quelques lignes), réponds directement
   sans charger de fiche.
6. Si aucun spécialiste ne correspond clairement, fais la tâche toi-même : n'en choisis pas un
   « au plus proche ».

{cfg.get('extra', '')}## Spécialistes

| Spécialiste | Domaine (description d'origine, en anglais) | Fiche |
|---|---|---|
""" + "\n".join(rows) + "\n"
    open(os.path.join(sdir, "SKILL.md"), "w", encoding="utf-8").write(body)

json.dump({
  "name": "agency-skills",
  "description": "Spécialistes issus d'agency-agents regroupés en 5 skills par domaine : développement web, design, marketing, droit, développement de projets.",
  "version": "1.0.0",
  "author": {"name": "younessouachbab-del"},
  "license": "MIT",
  "repository": "https://github.com/younessouachbab-del/agency-agents",
}, open(os.path.join(OUT, ".claude-plugin", "plugin.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

os.makedirs(os.path.join(REPO, ".claude-plugin"), exist_ok=True)
json.dump({
  "name": "agency-agents",
  "owner": {"name": "younessouachbab-del"},
  "metadata": {"description": "Skills par domaine (web, design, marketing, droit, projets) fondés sur les agents d'agency-agents."},
  "plugins": [{
    "name": "agency-skills",
    "source": "./plugins/agency-skills",
    "description": "5 skills par domaine (web, design, marketing, droit, projets) fondés sur les agents d'agency-agents.",
  }],
}, open(os.path.join(REPO, ".claude-plugin", "marketplace.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print("OK", {s: len(c["agents"]) for s, c in DOMAINS.items()})
