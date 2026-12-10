# -*- coding: utf-8 -*-
"""Genere carte-modeles-ia.geojson a la racine du depot — carte des modeles IA 2026.

Criteres (Seba, carte Deck 1045, mis a jour 2026-12-10) : modeles de BASE 2026.
Trois niveaux d'acces : poids ouverts (telechargeables), fermes (API
proprietaires de reference), annonces (poids promis, pas encore publies).
Exclus : fine-tunes (Ornith, Luciole Instruct), quantifications (Bonzai),
sorties <= 2025 — exception : la categorie « World model » retient quelques
modeles de reference 2025 (ecosysteme jeune, demande Seba 2026-12-10).
Fournisseurs d'inference (API) ajoutes sur reference du leaderboard
Artificial Analysis (demande Seba 2026-12-10).
Modeles de decision (famille Jev / System One, apparue le 2026-09-15) :
categorie « Decision », demande Seba 2026-12-10.
Un feature = UN LABORATOIRE / ORGANISATION (ou fournisseur d'inference),
decision Seba 2026-12-10 ; les modeles de base sont imbriques dans chaque
feature (famille + categorie).
Sources primeaires verifiees le 2026-12-10.
Unites : Md = milliards (1e9), T = billions (1e12), M = millions (1e6).

Usage : python3 gen-carte-geojson.py  (depuis la racine du depot)
"""
import json
import os

AS_OF = "2026-12-10"

def src(url, label):
    return {"url": url, "label": label, "verifie": AS_OF}

def model(name, date, params, license_, access="open", note=None):
    m = {"name": name, "date": date, "params": params, "license": license_,
         "access": access}
    if note:
        m["note"] = note
    return m

def entry(family, org, category, city, country, coords, licenses, models,
          hardware=None, note=None, sources=None):
    return {
        "family": family,
        "org": org,
        "category": category,
        "city": city,
        "country": country,
        "coords": coords,
        "licenses": licenses,
        "models": models,
        "hardware": hardware,
        "note": note,
        "sources": sources or [],
    }

HANGZHOU = [120.1551, 30.2741]
BEIJING = [116.4074, 39.9042]
SHANGHAI = [121.4737, 31.2304]
PARIS = [2.3422, 48.8606]
MOUNTAIN_VIEW = [-122.0838, 37.3861]
SAN_FRANCISCO = [-122.4194, 37.7749]
PALO_ALTO = [-122.1430, 37.4419]
SEATTLE = [-122.3321, 47.6062]
TORONTO = [-79.3832, 43.6532]
ARMONK = [-73.7204, 41.0411]
MENLO_PARK = [-122.1817, 37.4529]
ABU_DHABI = [54.3773, 24.4539]
FREIBURG = [7.8258, 47.9990]
JERUSALEM = [35.2137, 31.7683]
SANTA_CLARA = [-121.9552, 37.3541]
HEIDELBERG = [8.6724, 49.3988]
BERLIN = [13.4050, 52.5200]
PRAGUE = [14.4378, 50.0755]
ROUBAIX = [3.0842, 50.6942]
ISSY = [2.2710, 48.8250]
SHENZHEN = [114.0579, 22.5431]
AMSTERDAM = [4.8952, 52.3702]
SUNNYVALE = [-122.0363, 37.3688]
SAN_MATEO = [-122.3255, 37.5630]
LIVINGSTON = [-74.3133, 40.7947]
NEW_YORK = [-74.0060, 40.7128]

ENTRIES = [
    # ---------------- LLM ----------------
    entry("DeepSeek", "DeepSeek", "LLM", "Hangzhou", "Chine", HANGZHOU,
          ["MIT"],
          [model("DeepSeek-V4-Pro", "2026-04-24", "1 600 Md total / 49 Md actifs (MoE)", "MIT",
                 "open", "Contexte 1 M tokens"),
           model("DeepSeek-V4-Flash", "2026-04-24", "284 Md total / 13 Md actifs (MoE)", "MIT",
                 "open", "Contexte 1 M tokens"),
           model("DeepSeek-V4.1-Flash", "2026-09-10", "Non communiqué", "MIT",
                 "open",
                 "Mise à jour du checkpoint le 2026-10-17 (DeepSeek-V4.1-Flash-1017) ; "
                 "les anciens checkpoints V4 Flash restent téléchargeables")],
          note="Poids et dépôt sous licence MIT. Décembre 2026 : politique DeepSeek "
               "pouvant restreindre la publication des poids futurs (niveaux L1-L3) ; "
               "les poids existants restent téléchargeables.",
          sources=[src("https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro",
                       "Hugging Face — DeepSeek-V4-Pro"),
                   src("https://huggingface.co/blog/deepseekv4",
                       "Hugging Face Blog — DeepSeek-V4 (2026-04-24)"),
                   src("https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash",
                       "Hugging Face — DeepSeek-V4.1-Flash (2026-09-10, MIT)"),
                   src("https://aiprimetech.io/blog/deepseek-open-weight-release-policy/",
                       "Aiprimetech — politique de publication des poids DeepSeek (2026-12-04)")]),

    entry("GLM", "Z.ai (Zhipu AI)", "LLM", "Pékin", "Chine", BEIJING,
          ["MIT", "Fermé (API)"],
          [model("GLM-5", "2026-02-11", "745 Md total / 44 Md actifs (MoE)", "MIT",
                 "open", "Contexte ~200 K ; SWE-Bench Verified 77,8 %"),
           model("GLM-5.1", "2026-04-03", "754 Md total / 40 Md actifs (MoE)", "MIT",
                 "open", "Contexte 200 K ; exécution autonome ~8 h"),
           model("GLM-5.2", "2026-06-16", "Non communiqué", "MIT", "open"),
           model("GLM-5.3", "2026-08-25", "Non communiqué", "Autre (base) / MIT (Flash)",
                 "open",
                 "Multimodal image-texte ; la variante Flash est sous MIT, la base 5.3 sous licence « other »"),
           model("GLM-5.4", "2026-11-22",
                 "≈750 Md (Loop Transformer, niveau annoncé comparable à 2-3 T)",
                 "Fermé (API) — poids à venir", "pending",
                 "Annoncé le 2026-11-22 ; poids non publiés au 2026-12-10 — "
                 "ouverture annoncée après durcissement sécurité ; disponible via "
                 "API/Coding Plan et Amazon Bedrock depuis décembre 2026 ; "
                 "réutilise 28 couches de la base GLM-5 en boucle")],
          note="Famille GLM : poids ouverts depuis 2024 ; GLM-5 à GLM-5.3 téléchargeables, "
               "GLM-5.4 annoncé sans poids.",
          sources=[src("https://huggingface.co/zai-org/GLM-5", "Hugging Face — zai-org/GLM-5"),
                   src("https://huggingface.co/zai-org/GLM-5.3-Flash",
                       "Hugging Face — zai-org/GLM-5.3-Flash"),
                   src("https://z.ai/blog/glm-5.4", "Z.ai — GLM-5.4 (2026-11-22)")]),

    entry("Kimi", "Moonshot AI", "LLM", "Pékin", "Chine", BEIJING,
          ["MIT modifiée", "Kimi K3.1 Pro License (style MIT)"],
          [model("Kimi K3", "2026-07-27", "2,8 T total / ~104 Md actifs (896 experts, 16 actifs)",
                 "MIT modifiée", "open",
                 "Contexte 1 048 576 tokens ; vision native ; poids MXFP4 (~1,56 To). "
                 "Conditions : attribution si > 100 M utilisateurs actifs/mois ; "
                 "accord commercial si CA > 20 M$ sur 12 mois"),
           model("Kimi K3.1 Pro", "2026-10-23", "2,8 T total / 104 Md actifs (MoE)",
                 "Kimi K3.1 Pro License (style MIT)", "open",
                 "Post-entraîné de K3 (24 des 93 couches passent en Gated DSA) ; contexte 1 M ; "
                 "texte + image ; poids publiés le 2026-11-04 (96 shards, 1,56 To, MXFP4/QAT) ; "
                 "licence style MIT avec conditions à l'échelle ; variante « Highspeed » "
                 "annoncée (checkpoint non confirmé)")],
          sources=[src("https://simonwillison.net/2026/Jul/27/kimi-k3/",
                       "Simon Willison — Kimi K3 weights (2026-07-27)"),
                   src("https://huggingface.co/moonshotai/Kimi-K3.1-Pro",
                       "Hugging Face — moonshotai/Kimi-K3.1-Pro (poids 2026-11-04)")]),

    entry("Qwen", "Alibaba Group", "LLM", "Hangzhou", "Chine", HANGZHOU,
          ["Licence communautaire", "Apache 2.0"],
          [model("Qwen3.8-Flash-Next", "2026-08-26",
                 "125 Md + 51 Md (table n-grammes) + 4 Md MTP / 6 Md actifs par token",
                 "Qwen Community License 1.0", "open",
                 "Contexte 262 K -> 1 M ; multimodal image-texte ; "
                 "avant-première de l'architecture Qwen4"),
           model("Qwen4-35B-A3B", "2026-12-03",
                 "≈35 Md total / ≈3,8 Md actifs (MoE) + 20,5 Md (compression PLE)",
                 "Apache 2.0", "open",
                 "Multimodal ; contexte 1 M ; premier modèle ouvert de la série Qwen4 "
                 "(le flagship Qwen4-Max reste propriétaire)")],
          sources=[src("https://qwen.ai/blog?id=qwen3.8-flash-next",
                       "Blog Qwen — Qwen3.8-Flash-Next"),
                   src("https://huggingface.co/Qwen/Qwen3.8-Flash-Next",
                       "Hugging Face — Qwen/Qwen3.8-Flash-Next"),
                   src("https://huggingface.co/Qwen/Qwen4-35B-A3B",
                       "Hugging Face — Qwen/Qwen4-35B-A3B (2026-12-03, Apache 2.0)")]),

    entry("MiniMax", "MiniMax", "LLM", "Shanghai", "Chine", SHANGHAI,
          ["Non commerciale", "Fermé (API)"],
          [model("MiniMax-M2.7", "2026-03", "230 Md total / 10 Md actifs", "Non commerciale",
                 "open"),
           model("MiniMax-M3", "2026 (début)", "Non communiqué", "Poids ouverts",
                 "open",
                 "Contexte 1 M ; multimodal (architecture MSA) ; licence non précisée par la source"),
           model("MiniMax-M4", "2026-12-02", "2,74 T total / 66 Md actifs (MoE)",
                 "Fermé (API) — poids à venir", "pending",
                 "Annoncé début décembre 2026 (pas de date officielle) ; poids annoncés "
                 "« dans les prochaines semaines » après évaluations sécurité ; contexte 1 M ; "
                 "API 0,80 $/Md tokens en entrée, 3,10 $/Md en sortie")],
          sources=[src("https://artificialanalysis.ai/models/comparisons/minimax-m2-7-vs-nvidia-nemotron-3-nano-30b-a3b-reasoning",
                       "Artificial Analysis — MiniMax-M2.7"),
                   src("https://minimax.io/blog/m4", "MiniMax — annonce M4 (décembre 2026)"),
                   src("https://github.com/MiniMax-AI/MiniMax-M4",
                       "GitHub — MiniMax-AI/MiniMax-M4")]),

    entry("Mistral", "Mistral AI", "LLM", "Paris", "France", PARIS,
          ["MIT modifiée"],
          [model("Mistral Large 4 « Le Chonk »", "2026-10-29", "1 T (multimodal)",
                 "MIT modifiée", "open",
                 "Entraîné en Europe ; meilleur open-weight coding selon l'annonce. "
                 "Libre d'usage, modification, fine-tuning et commercialisation ; "
                 "les fournisseurs de Model-as-a-Service doivent passer par Mistral")],
          sources=[src("https://mistral.ai/news/mistral-large-4-oss/",
                       "Mistral AI — Mistral Large 4 open weights (2026-10-29)")]),

    entry("Gemma", "Google", "LLM", "Mountain View", "États-Unis", MOUNTAIN_VIEW,
          ["Apache 2.0"],
          [model("Gemma 4", "2026-04-02",
                 "E2B (2,3 Md) / E4B (4,5 Md) / 12 Md / 31 Md / 26 Md-A4B (MoE)", "Apache 2.0",
                 "open",
                 "Contexte 128 K-256 K ; + DiffusionGemma 26B-A4B "
                 "(génération de texte par diffusion, 256 K, Apache 2.0)")],
          sources=[src("https://huggingface.co/blog/gemma4", "Hugging Face Blog — Gemma 4"),
                   src("https://huggingface.co/google/gemma-4-E4B", "Hugging Face — google/gemma-4-E4B")]),

    entry("Gemini", "Google", "LLM", "Mountain View", "États-Unis", MOUNTAIN_VIEW,
          ["Fermé (API)"],
          [model("Gemini 3.1 Pro", "2026-02-19", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Modèle phare Google DeepMind ; accessible via API et produits Google. "
                 "Google publie aussi les poids ouverts de la famille Gemma (entrée précédente)"),
           model("Gemini 4 Argon", "2026-10-13", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Modèle frontier (travail de fond : code, finance, droit, cybersécurité, "
                 "science) ; contexte 1 M ; prix d'intro 2 $/Md tokens en entrée et 10 $/Md "
                 "en sortie, puis 4 $/20 $ à partir du 2026-11-30"),
           model("Gemini 4 Carbon", "2026-11-10", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Annoncé le 2026-10-28, généralisé le 2026-11-10 ; modèle le plus capable "
                 "(cybersécurité SOTA, horizon long) ; même prix d'intro qu'Argon"),
           model("Gemini 4 Hydrogen", "2026-11-12", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Exécution rapide pour workflows agentiques du quotidien ; prix plats "
                 "1,50 $/7,50 $ ; contexte 1 M ; ouvert à tous les tiers, utilisateurs "
                 "gratuits compris"),
           model("Gemini 4 Neon", "2026-11-18", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Niveau frontier pour code complexe, analyse et workflows enterprise ; "
                 "quatre niveaux de réflexion dont xhigh ; 3 $/15 $ (entrées cachées 0,15 $) ; "
                 "contexte 1 M")],
          note="Famille Gemini 4 (Argon, Carbon, Hydrogen, Neon) : modèles propriétaires "
               "via API et produits Google (app Gemini, Search, Antigravity). Google publie "
               "aussi les poids ouverts de la famille Gemma (entrée précédente).",
          sources=[src("https://blog.google/products/gemini/gemini-3-1-pro/",
                       "Google — Gemini 3.1 Pro (2026-02-19)"),
                   src("https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/",
                       "Google — Gemini 4 Argon (2026-10-13)"),
                   src("https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/",
                       "Google — Gemini 4 Carbon (annoncé 2026-10-28)"),
                   src("https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/",
                       "Google — Gemini 4 Carbon disponible (2026-11-10)"),
                   src("https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
                       "Google — Gemini 4 Hydrogen (2026-11-12)"),
                   src("https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/",
                       "Google — Gemini 4 Neon (2026-11-18)")]),

    entry("Command", "Cohere", "LLM", "Toronto", "Canada", TORONTO,
          ["Apache 2.0"],
          [model("Command A+", "2026-05-20", "218 Md total / 25 Md actifs (MoE creux)",
                 "Apache 2.0", "open",
                 "128 experts (8 actifs + 1 partagé) ; texte + image ; agentique, "
                 "raisonnement, multilingue")],
          hardware="2x H100 minimum",
          sources=[src("https://cohere.com/blog/command-a-plus", "Cohere — Command A+ (2026-05-20)"),
                   src("https://huggingface.co/CohereLabs/command-a-plus-05-2026-bf16",
                       "Hugging Face — CohereLabs/command-a-plus-05-2026-bf16")]),

    entry("Granite", "IBM", "LLM", "Armonk (New York)", "États-Unis", ARMONK,
          ["Apache 2.0"],
          [model("Granite 4.1", "2026-04-06", "3 Md / 8 Md / 30 Md (denses)", "Apache 2.0",
                 "open"),
           model("Granite Vision 4.1", "2026-04-16", "4 Md", "Apache 2.0", "open",
                 "Image-texte")],
          sources=[src("https://huggingface.co/ibm-granite/granite-4.1-8b",
                       "Hugging Face — ibm-granite/granite-4.1-8b")]),

    entry("Muse", "Meta", "LLM", "Menlo Park", "États-Unis", MENLO_PARK,
          ["Apache 2.0", "Fermé (API)"],
          [model("Muse Glimmer", "2026-08-09", "~30 Md dense + encodeur de perception",
                 "Apache 2.0", "open",
                 "Multimodal image-texte ; distillé de Muse Spark ; "
                 "> 55 Go en BF16, quantification requise pour le matériel grand public"),
           model("Muse Wonder & Muse Wonder Full", "2026-10-12", "Non communiqué",
                 "Fermé (API)", "closed",
                 "Premiers modèles frontier de Meta (Superintelligence Lab) ; performance "
                 "SOTA en tâches agentiques personnelles et professionnelles")],
          hardware="1 GPU grand public (quantisé)",
          sources=[src("https://huggingface.co/meta-models/Muse-Glimmer-30B",
                       "Hugging Face — meta-models/Muse-Glimmer-30B"),
                   src("https://about.fb.com/news/2026/10/introducing-muse-wonder-models/",
                       "Meta — Muse Wonder & Muse Wonder Full (2026-10-12)"),
                   src("https://techcrunch.com/2026/10/12/meta-releases-its-first-frontier-model-muse-wonder/",
                       "TechCrunch — premier modèle frontier de Meta (2026-10-12)")]),

    entry("Falcon", "TII (Technology Innovation Institute)", "LLM", "Abu Dhabi",
          "Émirats arabes unis", ABU_DHABI,
          ["Licence communautaire"],
          [model("Falcon-H1R", "2026-01", "7 Md", "Falcon LLM License 1.0 (base Apache 2.0)",
                 "open", "Modèle de raisonnement")],
          sources=[src("https://venturebeat.com/technology/tiis-falcon-h1r-7b-can-out-reason-models-up-to-7x-its-size-and-its-mostly/",
                       "VentureBeat — Falcon H1R (janvier 2026)")]),

    entry("GPT", "OpenAI", "LLM", "San Francisco", "États-Unis", SAN_FRANCISCO,
          ["Fermé (API)"],
          [model("GPT-6 Sol & Luna", "2026-09-22", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Sortie API le 2026-09-22 ; déployés dans ChatGPT en octobre 2026 ; "
                 "tarifs API réduits de 50 % par rapport à GPT-5.6"),
           model("GPT-6.1 Sol", "2026-09-29", "Non communiqué", "Fermé (API)",
                 "closed", "Mise à jour de la famille GPT-6 annoncée le 2026-09-29"),
           model("GPT-6 Astra", "2026-11", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Modèle le plus capable de la famille GPT-6 ; GPT-6.2 Astra & Sol "
                 "généralisés dans Microsoft Foundry le 2026-11-17")],
          note="Famille GPT-6 (Astra, Sol, Luna, 6.1, 6.2) : modèles propriétaires, "
               "accessibles via API et ChatGPT. Aucun poids publié.",
          sources=[src("https://openai.com/index/introducing-gpt-6-sol-and-luna/",
                       "OpenAI — Introducing GPT-6 Sol and Luna"),
                   src("https://developers.openai.com/api/docs/changelog",
                       "OpenAI — changelog API (GPT-6 Sol/Luna, 2026-09-22)"),
                   src("https://cdn.openai.com/pdf/gpt-6-october.pdf",
                       "OpenAI — GPT-6 Sol & Luna, mise à jour octobre 2026 (system card)")]),

    entry("Claude", "Anthropic", "LLM", "San Francisco", "États-Unis", SAN_FRANCISCO,
          ["Fermé (API)"],
          [model("Claude Opus 4.6", "2026-02-05", "Non communiqué", "Fermé (API)",
                 "closed"),
           model("Claude Opus 5", "2026-07-24", "Non communiqué", "Fermé (API)",
                 "closed"),
           model("Claude Opus 5.5", "2026-09-22", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Premier modèle de la famille Claude 5.5 ; contexte 1 M ; "
                 "4 $/Md tokens en entrée, 20 $/Md en sortie ; mode rapide jusqu'à 2,5×"),
           model("Claude Fable 5.2 & Mythos 5.2", "2026-11-09", "Non communiqué",
                 "Fermé (API)", "closed",
                 "Même modèle sous-jacent : Fable = accès général avec gardes-fous "
                 "cybersécurité/biologie ; Mythos = programmes vérifiés cybersécurité et "
                 "sciences de la vie ; jusqu'à 30 % plus rapide et 20 % moins cher que "
                 "Fable 5.1 ; disponible sur Claude Platform, Amazon Bedrock, Google Cloud "
                 "et Microsoft Foundry")],
          note="La famille Claude comprend aussi Opus 4.8, Sonnet 5.5 et Haiku 5.5 "
               "(référencés par Artificial Analysis, dates non vérifiées). Modèles "
               "propriétaires via API et abonnements ; aucun poids publié.",
          sources=[src("https://www.anthropic.com/claude-opus-5-5",
                       "Anthropic — Introducing Claude Opus 5.5 (2026-09-22)"),
                   src("https://www.anthropic.com/claude-fable-and-mythos-5-2",
                       "Anthropic — Claude Fable 5.2 & Mythos 5.2 (2026-11-09)"),
                   src("https://www.anthropic.com/claude/opus",
                       "Anthropic — page Claude Opus"),
                   src("https://www.anthropic.com/news/models",
                       "Anthropic — newsroom : modèles")]),

    entry("Grok", "SpaceXAI (ex-xAI)", "LLM", "Palo Alto", "États-Unis", PALO_ALTO,
          ["Fermé (API)"],
          [model("Grok 4.7", "2026-09-21", "Non communiqué", "Fermé (API)",
                 "closed",
                 "Positionné coding et knowledge work, même prix et vitesse que Grok 4.6 ; "
                 "Grok 5 annoncé mais non sorti au 2026-12-10")],
          note="SpaceX a acquis xAI le 2026-02-02 (fusion de 1 250 Md$ : SpaceX 1 000 Md$ + "
               "xAI 250 Md$) ; xAI devient une filiale intégrée ; l'entité combinée a coto "
               "en juin 2026. Référencé par Artificial Analysis sous « SpaceXAI ».",
          sources=[src("https://x.ai/news/grok-4-7", "xAI — Grok 4.7 (2026-09-21)"),
                   src("https://en.wikipedia.org/wiki/SpaceXAI",
                       "Wikipedia — SpaceXAI (acquisition de xAI, 2026-02-02)")]),

    entry("Ergo", "Amazon", "LLM", "Seattle", "États-Unis", SEATTLE,
          ["Autre (licence Amazon Ergo)"],
          [model("Ergo", "2026-11-23", "1,1 T (MoE)", "Autre (licence amazon-ergo-open-weight-license)",
                 "open",
                 "Très grand modèle à poids ouverts d'Amazon ; dépôt Hugging Face "
                 "Amazon-FMR/Ergo ; licence propre « amazon-ergo-open-weight-license »")],
          sources=[src("https://huggingface.co/Amazon-FMR/Ergo",
                       "Hugging Face — Amazon-FMR/Ergo (2026-11-23)")]),

    entry("Molmo", "Ai2 (Allen Institute for AI)", "LLM", "Seattle", "États-Unis", SEATTLE,
          ["Apache 2.0"],
          [model("Molmo 3 4B / 8B", "2026-12-02", "4 Md / 8 Md", "Apache 2.0",
                 "open",
                 "Multimodal image-texte ; grounding spatial et segmentation ; "
                 "8B bâti sur Qwen3-8B ; 4B daté du 2026-11-24")],
          sources=[src("https://huggingface.co/allenai/Molmo3-8B",
                       "Hugging Face — allenai/Molmo3-8B (2026-12-02, Apache 2.0)")]),

    entry("Olala", "OVHcloud (OVHai LLM)", "LLM", "Roubaix", "France", ROUBAIX,
          ["Apache 2.0"],
          [model("Olala-v1.0-mini-7A1B", "2026-11-17",
                 "≈6,8 Md total / ≈1 Md actifs (MoE hybride Mamba-3/attention)",
                 "Apache 2.0", "open",
                 "Première famille de LLM d'OVHcloud ; 256 experts (6 actifs + 1 partagé) ; "
                 "contexte 32 K ; 12,8 T tokens ; entraîné sur JUPITER, Jean Zay et MeluXina ; "
                 "dépôt Hugging Face dès le 2026-10-30 ; variantes summarise/translate annoncées")],
          sources=[src("https://corporate.ovhcloud.com/en/newsroom/news/ovh-olala-mini/",
                       "OVHcloud — Olala mini 7A1B (2026-11-17)"),
                   src("https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B",
                       "Hugging Face — OVHaiLLM/Olala-v1.0-mini-7A1B (Apache 2.0)")]),

    entry("Luciole", "OpenLLM-France (LINAGORA)", "LLM", "Issy-les-Moulineaux", "France",
          ISSY,
          ["Apache 2.0"],
          [model("Luciole-1B / 8B / 23B-Base", "2026-02-17", "1 Md / 8 Md / 23 Md",
                 "Apache 2.0", "open",
                 "8B et 23B en architecture hybride Mamba-Transformer ; entraînés sur "
                 "Jean Zay (GENCI/IDRIS) ; projet France 2030/Bpifrance ; "
                 "les variantes Instruct (fine-tunes) sont exclues de la carte")],
          sources=[src("https://huggingface.co/OpenLLM-France/Luciole-8B-Base",
                       "Hugging Face — OpenLLM-France/Luciole-8B-Base (Apache 2.0)")]),

    entry("Kolibri", "Aleph Alpha", "LLM", "Heidelberg", "Allemagne", HEIDELBERG,
          ["Apache 2.0"],
          [model("Kolibri-1", "2026-10-02",
                 "78,1 Md total / ≈3,5 Md actifs (MoE, 384 experts, 6 actifs)",
                 "Apache 2.0", "open", "Modèle de raisonnement multilingue d'Aleph Alpha"),
           model("Kolibri-1.1", "2026-11-20", "≈3,5 Md actifs (MoE)", "Apache 2.0",
                 "open",
                 "Attention creuse ; ≈3,4× moins de temps GPU qu'un modèle dense équivalent ; "
                 "citations améliorées ; plus résistant aux injections de prompt")],
          sources=[src("https://huggingface.co/Aleph-Alpha/Kolibri-1",
                       "Hugging Face — Aleph-Alpha/Kolibri-1 (2026-10-02, Apache 2.0)"),
                   src("https://huggingface.co/Aleph-Alpha/Kolibri-1.1",
                       "Hugging Face — Aleph-Alpha/Kolibri-1.1 (2026-11-20, Apache 2.0)")]),

    entry("Prelude", "OpenEuroLLM (consortium)", "LLM", "Prague", "Tchéquie", PRAGUE,
          ["Apache 2.0"],
          [model("Prelude 9B", "2026-12-03", "9 Md (dense)", "Apache 2.0",
                 "open",
                 "35 langues ; ≈10 T tokens ; entraîné sur Leonardo (Italie) ; "
                 "consortium de 20 institutions européennes coordonnées par l'Université "
                 "Charles (Prague) ; poids, données, code et journaux d'entraînement ouverts")],
          sources=[src("https://huggingface.co/openeurollm",
                       "Hugging Face — openeurollm (Prelude)"),
                   src("https://www.linkedin.com/feed/update/urn:li:activity:7535969108824055808/",
                       "LinkedIn — annonce Prelude 9B (3 décembre 2026)")]),

    entry("Soofi", "Consortium Soofi (KI Bundesverband)", "LLM", "Berlin", "Allemagne",
          BERLIN,
          ["Autre (licence à confirmer)"],
          [model("Soofi S 30B-A3B", "2026-07-01",
                 "31,6 Md total / ≈3,2 Md actifs (MoE hybride Mamba-2/Transformer)",
                 "Autre (licence à confirmer)", "pending",
                 "Allemand + anglais ; ≈27 T tokens ; entraîné sur l'Industrial AI Cloud "
                 "de Deutsche Telekom (Munich) ; beta gated sur Hugging Face — publication "
                 "ouverte annoncée ; consortium allemand (Fraunhofer, DFKI, universités…) "
                 "coordonné par KI Bundesverband")],
          sources=[src("https://arxiv.org/abs/2607.09424",
                       "arXiv — Soofi S 30B-A3B (rapport technique, juillet 2026)"),
                   src("https://huggingface.co/Soofi-Project/Soofi-S-Base",
                       "Hugging Face — Soofi-Project/Soofi-S-Base"),
                   src("https://www.iis.fraunhofer.de/en/ff/amm/allinga/ai-model-factory/soofi.html",
                       "Fraunhofer IIS — page Soofi")]),

    entry("FLUNG", "Black Forest Labs", "LLM", "Fribourg", "Allemagne", FREIBURG,
          ["CC-BY-NC-4.0"],
          [model("FLUNG 8B", "2026-12-04", "≈8 Md", "CC-BY-NC-4.0",
                 "open",
                 "Premier modèle de langage de BFL : décodage parallèle (~128 tokens) "
                 "issu du flow matching ; entraînement ~1 T tokens ; licence non commerciale")],
          sources=[src("https://huggingface.co/black-forest-labs/flung-8b",
                       "Hugging Face — black-forest-labs/flung-8b (2026-12-04)")]),

    entry("Inkling", "Thinking Machines Lab", "LLM", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          ["Apache 2.0"],
          [model("Inkling", "2026-07-15", "975 Md", "Apache 2.0", "open",
                 "Plus grand modèle à poids ouverts hors Chine à sa sortie (devant Nemotron 3 "
                 "Ultra) ; multimodal texte/image/audio ; architecture DeepSeek-V3 avec données "
                 "synthétiques de post-entraînement issues de Kimi K2.5 ; fine-tuning via Tinker"),
           model("Inkling Small", "2026-07-31", "276 Md", "Apache 2.0", "open",
                 "Version distillée, performance comparable à Inkling"),
           model("Inkling 2 Mini", "2026-11", "Non communiqué", "Non communiqué", "open",
                 "Gagnant face à des modèles bien plus grands en ingénierie logicielle et "
                 "usage d'outils")],
          note="Fondé en février 2025 à San Francisco par Mira Murati (ex-CTO d'OpenAI) et "
               "John Schulman (chief scientist) ; levée de 2 Md$ à 12 Md$ de valorisation "
               "(juillet 2025, Andreessen Horowitz) ; benefit corporation.",
          sources=[src("https://en.wikipedia.org/wiki/Thinking_Machines_Lab",
                       "Wikipedia — Thinking Machines Lab"),
                   src("https://thinkingmachines.ai/news/introducing-inkling/",
                       "Thinking Machines — Inkling (2026-07-15)")]),

    entry("Ling", "InclusionAI (Ant Group)", "LLM", "Hangzhou", "Chine", HANGZHOU,
          ["Non précisée"],
          [model("Ling-3.2-flash", "2026-11", "560 Md total / 25 Md actifs (MoE hybrid-linear)",
                 "Non précisée", "open",
                 "Multimodal natif texte/image/vidéo ; contexte 1 M ; 512 experts (8 actifs) ; "
                 "72,1 % sur DeepSWE"),
           model("Ling-3.2-air", "2026-11", "124 Md total / 5,5 Md actifs", "Non précisée",
                 "open", "Open-source ; contexte 1 M ; multimodal natif")],
          note="Série Ling open-sourcée par Ant Group depuis 2025 (Ling 1.0 → 3.2) ; "
               "licence non précisée sur les dépôts Hugging Face au 2026-12-10.",
          sources=[src("https://huggingface.co/inclusionAI/Ling-3.2-flash",
                       "Hugging Face — inclusionAI/Ling-3.2-flash"),
                   src("https://developer.ant-ling.com/en/docs/models/ling",
                       "Documentation Ling — Ant Group")]),

    entry("Hy4", "Tencent", "LLM", "Shenzhen", "Chine", SHENZHEN,
          ["Autre (licence Tencent Hunyuan)"],
          [model("Hy4 (Hunyuan 4)", "2026-11-04", "Non communiqué (MoE)",
                 "Autre (licence Tencent Hunyuan)",
                 "open",
                 "Flagship MoE de Tencent pour raisonnement, code et tâches agentiques ; "
                 "poids publiés dans l'écosystème Hunyuan (correction Seba 2026-12-10 : "
                 "pas close source) ; référencé par le leaderboard fournisseurs "
                 "d'Artificial Analysis")],
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://hy4ai.com/", "hy4ai.com — fiche Hy4 (Tencent Hunyuan 4)")]),

    # ---------------- Image / Vidéo ----------------
    entry("FLUX", "Black Forest Labs", "Image/Vidéo", "Fribourg", "Allemagne", FREIBURG,
          ["Apache 2.0", "Autre (BFL)"],
          [model("FLUX.2 [klein] 4B", "2026-01-14", "4 Md", "Apache 2.0", "open",
                 "Génération et édition d'images"),
           model("FLUX.2 [klein] 9B", "2026-01-14", "9 Md", "Autre (licence BFL)", "open"),
           model("FLUX.3 Image Klein", "2026-10-13", "Non communiqué", "Autre (licence BFL)",
                 "open", "Support jour-zéro dans stable-diffusion.cpp le 2026-10-16")],
          hardware="4B : ~8 Go VRAM ; 9B : ~15-18 Go",
          sources=[src("https://huggingface.co/black-forest-labs/FLUX.2-klein-4B",
                       "Hugging Face — FLUX.2-klein-4B (Apache 2.0)"),
                   src("https://huggingface.co/black-forest-labs/FLUX.2-klein-9B",
                       "Hugging Face — FLUX.2-klein-9B (licence autre)"),
                   src("https://huggingface.co/black-forest-labs/flux-3-image-klein",
                       "Hugging Face — black-forest-labs/flux-3-image-klein (2026-10-13)")]),

    entry("ERNIE", "Baidu", "Image/Vidéo", "Pékin", "Chine", BEIJING,
          ["Apache 2.0"],
          [model("ERNIE-Image", "2026-04-07", "8 Md (DiT single-stream)", "Apache 2.0",
                 "open", "Rendu texte dense ; variante Turbo du 2026-04-02 (~50 pas, DMD+RL)")],
          sources=[src("https://huggingface.co/baidu/ERNIE-Image",
                       "Hugging Face — baidu/ERNIE-Image (Apache 2.0)")]),

    entry("LTX", "Lightricks", "Image/Vidéo", "Jérusalem", "Israël", JERUSALEM,
          ["Licence communautaire"],
          [model("LTX-2", "2026-01-05", "~18,9 Md", "LTX-2 Community License", "open",
                 "Vidéo + audio 4K natif ; gratuit si CA < 10 M$, licence commerciale "
                 "payante au-dessus"),
           model("LTX-2.3", "2026-03", "Non communiqué", "LTX-2.x Community License", "open"),
           model("LTX-2.5", "2026-07-23", "~22 Md (transformeur)",
                 "LTX-2.x Community License", "open",
                 "Accès gated (accord à cliquer sur Hugging Face)")],
          sources=[src("https://huggingface.co/Lightricks/LTX-2", "Hugging Face — Lightricks/LTX-2"),
                   src("https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2",
                       "Licence LTX-2 Community License Agreement (2026-01-05)"),
                   src("https://huggingface.co/Lightricks/LTX-2.5",
                       "Hugging Face — Lightricks/LTX-2.5")]),

    entry("MiniMax", "MiniMax", "Image/Vidéo", "Shanghai", "Chine", SHANGHAI,
          ["Licence communautaire", "Autre (licence MiniMax)"],
          [model("MiniMax-H3", "2026-07-28", "~33 Md (poids Hugging Face)",
                 "MiniMax H3 Community License", "open",
                 "Système omni-modal : comprend texte/image/vidéo/audio, génère vidéo avec "
                 "audio stéréophonique natif, jusqu'à 2K"),
           model("MiniMax-H3-Image", "2026-11-03", "Non communiqué", "Autre (licence MiniMax)",
                 "open",
                 "Variante image du système omni-modal MiniMax-H3 ; support jour-zéro "
                 "stable-diffusion.cpp le 2026-11-11")],
          sources=[src("https://huggingface.co/MiniMaxAI/MiniMax-H3",
                       "Hugging Face — MiniMaxAI/MiniMax-H3"),
                   src("https://huggingface.co/MiniMaxAI/MiniMax-H3-Image",
                       "Hugging Face — MiniMaxAI/MiniMax-H3-Image (2026-11-03)")]),

    entry("MOSS", "OpenMOSS (Fudan / MOSI Intelligence)", "Image/Vidéo", "Shanghai",
          "Chine", SHANGHAI,
          ["Apache 2.0"],
          [model("MOSS-Image-Base", "2026-10-11", "≈5 Md (DiT)", "Apache 2.0",
                 "open",
                 "Génération d'images avec rendu de texte dense et contrôle de mise en "
                 "page ; invites jusqu'à 4 000 tokens ; bilingue EN/CN ; support jour-zéro "
                 "stable-diffusion.cpp le 2026-10-16 ; variante SFT exclue (fine-tune)")],
          sources=[src("https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base",
                       "Hugging Face — OpenMOSS-Team/MOSS-Image-Base (2026-10-11, Apache 2.0)"),
                   src("https://github.com/OpenMOSS/MOSS-Image",
                       "GitHub — OpenMOSS/MOSS-Image")]),

    entry("Ideogram", "Ideogram", "Image/Vidéo", "Toronto", "Canada", TORONTO,
          ["Autre (licence Ideogram)"],
          [model("Ideogram 4", "2026-05-30", "Non communiqué", "Autre (licence Ideogram)",
                 "open", "Rendu de texte dense dans les images ; poids fp8/nf4 sur Hugging Face"),
           model("Ideogram 4.6 dev", "2026-12-01", "Non communiqué",
                 "Autre (licence Ideogram)", "open",
                 "Support jour-zéro dans stable-diffusion.cpp le 2026-12-10")],
          sources=[src("https://huggingface.co/ideogram-ai/ideogram-4-fp8",
                       "Hugging Face — ideogram-ai/ideogram-4-fp8 (2026-05-30)"),
                   src("https://huggingface.co/ideogram-ai/Ideogram-4.6-dev",
                       "Hugging Face — ideogram-ai/Ideogram-4.6-dev (2026-12-01)")]),

    entry("Qwen-Image", "Alibaba Group", "Image/Vidéo", "Hangzhou", "Chine", HANGZHOU,
          ["Autre (licence Qwen)"],
          [model("Qwen-Image-2.1", "2026-09-14", "Non communiqué", "Autre (licence Qwen)",
                 "open", "Support jour-zéro dans stable-diffusion.cpp le 2026-09-20")],
          sources=[src("https://huggingface.co/Qwen/Qwen-Image-2.1",
                       "Hugging Face — Qwen/Qwen-Image-2.1 (2026-09-14)")]),

    # ---------------- ASR ----------------
    entry("Qwen", "Alibaba Group", "ASR", "Hangzhou", "Chine", HANGZHOU,
          ["Apache 2.0"],
          [model("Qwen3-ASR-1.7B / 0.6B", "2026-01-28", "1,7 Md / 0,6 Md", "Apache 2.0",
                 "open",
                 "52 langues (30 langues + 22 dialectes chinois) ; identification de langue ; "
                 "TTFT ~92 ms")],
          sources=[src("https://huggingface.co/Qwen/Qwen3-ASR-1.7B",
                       "Hugging Face — Qwen/Qwen3-ASR-1.7B")]),

    entry("Transcribe", "Cohere", "ASR", "Toronto", "Canada", TORONTO,
          ["Apache 2.0"],
          [model("Cohere Transcribe", "2026-03", "2 Md", "Apache 2.0", "open",
                 "Horodatages mots par mots ; remplacé par Transcribe 2.0"),
           model("Cohere Transcribe 2.0", "2026-12-04", "~2,1 Md", "Apache 2.0",
                 "open", "14 langues ; modes verbatim/clean ; horodatages mots ; alignement forcé"),
           model("Cohere Transcribe 2.0 nano", "2026-12", "0,5 Md", "Apache 2.0",
                 "open", "Variante compacte")],
          sources=[src("https://huggingface.co/CohereLabs/cohere-transcribe-2.0",
                       "Hugging Face — CohereLabs/cohere-transcribe-2.0")]),

    entry("Granite Speech", "IBM", "ASR", "Armonk (New York)", "États-Unis", ARMONK,
          ["Apache 2.0"],
          [model("Granite Speech 4.1", "2026-04-16", "2 Md", "Apache 2.0", "open",
                 "6 langues (en, fr, de, es, pt, ja) ; CTC / non-autorégressif ; "
                 "variantes -plus et -nar")],
          sources=[src("https://huggingface.co/ibm-granite/granite-speech-4.1-2b",
                       "Hugging Face — ibm-granite/granite-speech-4.1-2b")]),

    entry("Nemotron", "NVIDIA", "ASR", "Santa Clara", "États-Unis", SANTA_CLARA,
          ["OpenMDW-1.1"],
          [model("Nemotron 3.5 Transcribe", "2026-10-28",
                 "~34 Md (backbone 30B-A3B + 600 M ASR + ~99 M diarisation)", "OpenMDW-1.1",
                 "open",
                 "40 langues ; attribution des locuteurs ; horodatages mots par mots ; "
                 "instructions en langage naturel")],
          sources=[src("https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B",
                       "Hugging Face — NVIDIA-Nemotron-3.5-Transcribe-30B-A4B")]),

    entry("FireRedASR", "FireRed Team (Xiaohongshu)", "ASR", "Shanghai", "Chine", SHANGHAI,
          ["Apache 2.0"],
          [model("FireRedASR2S", "2026-02", "Non communiqué", "Apache 2.0", "open",
                 "Tout-en-un : ASR + VAD + identification de langue + ponctuation ; "
                 "mandarin (20+ dialectes) + anglais + code-switching ; "
                 "FireRedASR2-AED/-LLM mis à jour le 2026-03-12")],
          sources=[src("https://github.com/FireRedTeam/FireRedASR2S",
                       "GitHub — FireRedTeam/FireRedASR2S"),
                   src("https://huggingface.co/FireRedTeam/FireRedASR2-AED",
                       "Hugging Face — FireRedTeam/FireRedASR2-AED")]),

    # ---------------- World model ----------------
    entry("Genie", "Google", "World model", "Mountain View", "États-Unis", MOUNTAIN_VIEW,
          ["Fermé (recherche)"],
          [model("Genie 3", "2025-08-05", "Non communiqué", "Fermé (recherche)", "closed",
                 "World model généraliste : environnements interactifs générés depuis texte, "
                 "navigation temps réel 24 fps / 720p, consistance ~1 min, « promptable world "
                 "events » ; « limited research preview » — ni poids ni accès public")],
          sources=[src("https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/",
                       "Google DeepMind — Genie 3 (2025-08-05)")]),

    entry("Cosmos", "NVIDIA", "World model", "Santa Clara", "États-Unis", SANTA_CLARA,
          ["OpenMDW-1.1"],
          [model("Cosmos (plateforme)", "2025-01", "Non communiqué", "OpenMDW-1.1", "open",
                 "Plateforme ouverte de world models pour l'IA physique : robotique, véhicules "
                 "autonomes, industrie ; modèles, données et frameworks ; mises à jour "
                 "continues en 2026")],
          sources=[src("https://www.nvidia.com/en-us/ai/cosmos/", "NVIDIA — plateforme Cosmos"),
                   src("https://docs.nvidia.com/cosmos/latest/license.html",
                       "NVIDIA — licence Cosmos OpenMDW-1.1 (page mise à jour 2026-10-30)")]),

    entry("Marble", "World Labs", "World model", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          ["Fermé (produit)"],
          [model("Marble", "2025-11-12", "Non communiqué", "Fermé (produit)", "closed",
                 "Premier produit commercial de world model : environnements 3D persistants "
                 "et navigables depuis texte, image ou croquis ; freemium + offres payantes")],
          note="Fondé en 2024 par Fei-Fei Li (spatial intelligence) avec Justin Johnson, "
               "Christoph Lassner et Ben Mildenhall.",
          sources=[src("https://worldlabs.ai/blog/marble-world-model",
                       "World Labs — Marble (2025-11-12)"),
                   src("https://techcrunch.com/2025/11/12/fei-fei-lis-world-labs-speeds-up-the-world-model-race-with-marble-its-first-commercial-product/",
                       "TechCrunch — Marble (2025-11-12)")]),

    entry("HY-World", "Tencent", "World model", "Shenzhen", "Chine", SHENZHEN,
          ["Autre (licence Tencent)"],
          [model("HY-World 2.x (2.0 → 2.1)", "2026-04", "Composants 1,2 Md – 80 Md",
                 "Autre (licence Tencent)", "open",
                 "World model multi-modal : texte/image/vidéo → mondes 3D navigables "
                 "(3DGS, meshes) ; poids, code et détails techniques ouverts ; comparable à "
                 "Marble (fermé) selon les auteurs ; mise à jour 2.1 en juillet 2026")],
          sources=[src("https://github.com/Tencent-Hunyuan/HY-World-2.0",
                       "GitHub — Tencent-Hunyuan/HY-World-2.0 (poids ouverts mai 2026)"),
                   src("https://arxiv.org/abs/2604.14268",
                       "arXiv — HY-World 2.0 (rapport technique)")]),

    entry("AMI", "AMI Labs", "World model", "Paris", "France", PARIS,
          [],
          [],
          note="Levée de 1,03 Md$ en mars 2026 (valorisation pre-money 3,5 Md$) ; "
               "cofondateurs Yann LeCun (prix Turing), Alexandre LeBrun (CEO), Laurent Solly, "
               "Pascale Fung, Saining Xie, Michael Rabbat ; world models « JEPA » pour "
               "comprendre, prédire, planifier et agir dans le monde physique (santé — premier "
               "partenaire Nabla, robotique, industrie) ; sièges Paris, New York, Montréal, "
               "Singapour ; aucun modèle publié au 2026-12-10.",
          sources=[src("https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/",
                       "TechCrunch — AMI Labs lève 1,03 Md$ (2026-03-09)")]),

    # ---------------- Inférence API (fournisseurs) ----------------
    entry("Fireworks", "Fireworks AI", "Inférence API", "San Mateo", "États-Unis",
          SAN_MATEO,
          [], [],
          note="Plateforme d'inférence rapide pour modèles ouverts et propriétaires ; "
               "fine-tuning et agents ; référencée par le leaderboard fournisseurs "
               "d'Artificial Analysis.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://www.fireworks.ai/", "Fireworks AI — site officiel")]),

    entry("Together", "Together AI", "Inférence API", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          [], [],
          note="Plateforme full-stack IA : inférence serverless de modèles ouverts, "
               "fine-tuning, clusters GPU à la demande ; fondée en 2022.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://www.together.ai/", "Together AI — site officiel")]),

    entry("Groq", "Groq", "Inférence API", "Mountain View", "États-Unis",
          MOUNTAIN_VIEW,
          [], [],
          note="Inférence ultra-rapide sur puces propres LPU (Language Processing Unit) ; "
               "accord de licence ~20 Md$ avec Nvidia annoncé en décembre 2025, la société "
               "reste indépendante.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://en.wikipedia.org/wiki/Groq", "Wikipedia — Groq")]),

    entry("Cerebras", "Cerebras", "Inférence API", "Sunnyvale", "États-Unis", SUNNYVALE,
          [], [],
          note="Inférence sur processeurs wafer-scale (wafer-scale engine) ; sert rapidement "
               "des modèles ouverts.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://www.cerebras.ai/", "Cerebras — site officiel")]),

    entry("Baseten", "Baseten", "Inférence API", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          [], [],
          note="Plateforme d'inférence production pour modèles ouverts et propriétaires.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://www.baseten.co/", "Baseten — site officiel")]),

    entry("Nebius", "Nebius", "Inférence API", "Amsterdam", "Pays-Bas", AMSTERDAM,
          [], [],
          note="Cloud IA full-stack ; siège Amsterdam, cotée au Nasdaq (NBIS) ; datacenters "
               "en Europe, aux États-Unis et en Israël.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://nebius.com/about", "Nebius — à propos (siège Amsterdam)")]),

    entry("Scaleway", "Scaleway", "Inférence API", "Paris", "France", PARIS,
          [], [],
          note="Cloud français (groupe Iliad) : serveurs, GPU et inférence managée ; "
               "héberge des modèles ouverts.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://www.scaleway.com/", "Scaleway — site officiel")]),

    entry("DigitalOcean", "DigitalOcean", "Inférence API", "New York", "États-Unis",
          NEW_YORK,
          [], [],
          note="Cloud public US : GPU Droplets et inférence managée pour modèles ouverts.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://www.digitalocean.com/", "DigitalOcean — site officiel")]),

    entry("Databricks", "Databricks", "Inférence API", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          [], [],
          note="Plateforme data+AI ; inférence de modèles ouverts et propriétaires ; "
               "créateur du modèle ouvert DBRX (2024).",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://www.databricks.com/", "Databricks — site officiel")]),

    entry("CoreWeave", "CoreWeave", "Inférence API", "Livingston (New Jersey)",
          "États-Unis", LIVINGSTON,
          [], [],
          note="Cloud GPU spécialisé ; datacenters au New Jersey et expansion "
               "internationale ; inférence et entraînement de modèles.",
          sources=[src("https://artificialanalysis.ai/leaderboards/providers",
                       "Artificial Analysis — LLM API Providers Leaderboard (2026-12-10)"),
                   src("https://en.wikipedia.org/wiki/CoreWeave", "Wikipedia — CoreWeave")]),

    # ---- Modeles de decision (famille Jev / System One, depuis 2026-09-15) ----
    # Demande Seba 2026-12-10 ; sources primaires verifiees le 2026-12-10.

    entry("Jev", "TypeSafe AI", "Décision", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          ["Fermé (API)"],
          [model("Jev 1.13 / 1.14", "2026-09-15",
                 "Non publiée (« neither small nor an LLM »)", "Fermé (API)",
                 "closed",
                 "Premier modèle de décision (« System One ») : état + questions "
                 "typées (choice / score / noul) en entrée, probabilités "
                 "calibrées en sortie — aucun texte généré. Jev 1.13 (stable) "
                 "et 1.14 (2026-10-14, alias jev-preview). API à 0,042 $/M "
                 "jetons en entrée, sortie gratuite ; texte seul, 64 000 jetons "
                 "par requête.")],
          note="Société fondée en 2024 ; seed de 40 M$ menée par DCVC (annoncé "
               "le 2026-09-15). Poids non publiés — accès API uniquement. "
               "SDK Python/JavaScript sous MIT.",
          sources=[src("https://en.wikipedia.org/wiki/Jev_(AI_model)",
                       "Wikipedia — Jev (AI model)"),
                   src("https://arxiv.org/abs/2609.37647",
                       "arXiv — Evaluating and Benchmarking the System One "
                       "Model Jev (2026-09-29)"),
                   src("https://quelleia.com/modeles-de-decision/",
                       "QUELLE IA — dossier Modèles de décision (relevés du "
                       "2026-12-07)")]),

    entry("Clef", "Cloudflare", "Décision", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          ["Apache 2.0"],
          [model("Clef (27B)", "2026-10-01",
                 "27 Md (base Qwen3.8-27B gelée + tête de routage)",
                 "Apache 2.0", "open",
                 "Décision multimodale (texte, JSON, images, vidéo), contexte "
                 "64 000 jetons ; compatible API Jev ; hébergé Workers AI."),
           model("Clef-flash (9B)", "2026-10-01",
                 "9 Md (base Qwen3.5-9B gelée + tête de routage)",
                 "Apache 2.0", "open",
                 "Variante rapide (médiane 38,8 ms) pour les décisions en "
                 "chaud ; même API que Clef.")],
          note="Premiers modèles de décision entraînés par Cloudflare, ouverts "
               "(poids Apache 2.0 sur Hugging Face). Clef-omni (30B MoE, 3 Md "
               "actifs, entrée audio) documenté dans la doc Workers AI. "
               "Entraînement : post-entraînement LoRA + RLCD (Reinforcement "
               "Learning for Calibrated Decisions).",
          sources=[src("https://blog.cloudflare.com/clef-decision-models/",
                       "Cloudflare — Introducing Clef (2026-10-01)"),
                   src("https://developers.cloudflare.com/workers-ai/concepts/"
                       "decision-models/",
                       "Cloudflare Workers AI — doc Decision models")]),

    entry("Nimble", "Bespoke Labs", "Décision", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          ["Apache 2.0", "CC-BY-NC-4.0"],
          [model("Nimble-9B (v1 → v4.1)", "2026-09-18",
                 "9 Md (LoRA sur Qwen3.5-9B) ; v4-max : 27 Md",
                 "Apache 2.0", "open",
                 "« Open Jev » : adaptateur LoRA + données (2 676 exemples "
                 "d'entraînement) + recette d'entraînement publiés, sans "
                 "distillation. v4.1-max (27 Md) : poids sur Hugging Face ; "
                 "variante v3 sous CC BY-NC 4.0. Disponible sur Ollama "
                 "(ollama pull nimble).")],
          note="Bespoke Labs : laboratoire de data curation et d'environnements "
               "RL (OpenThoughts, Curator), siège à San Francisco.",
          sources=[src("https://github.com/bespokelabsai/nimble",
                       "GitHub — bespokelabsai/nimble (modèle, données, recette)"),
                   src("https://huggingface.co/bespokelabs/Bespoke-Nimble-9B",
                       "Hugging Face — Bespoke-Nimble-9B"),
                   src("https://pitchbook.com/profiles/company/651710-80",
                       "PitchBook — Bespoke Labs (siège San Francisco)")]),

    entry("Mammoth & Elephant", "Baseten", "Décision", "San Francisco",
          "États-Unis", SAN_FRANCISCO,
          ["Apache 2.0 + MIT"],
          [model("Mammoth-1 (27B)", "2026-10-21",
                 "27 Md (post-entraînement de Qwen3.5-27B)",
                 "Apache 2.0 + MIT", "open",
                 "N° 1 du Jev Decision Index 0.4 (71,24 sur 208 modèles) ; "
                 "entrées texte + images ; contexte 16 384 jetons ; poids sur "
                 "Hugging Face (baselabs/mammoth-1)."),
           model("Elephant-1 (9B)", "2026-10-21",
                 "9 Md (post-entraînement de Qwen3.5-9B)",
                 "Apache 2.0 + MIT", "open",
                 "Meilleur modèle de moins de 15 Md au Jev Decision Index "
                 "(62,65) ; à égalité avec d1-ultra sur l'Artificial Analysis "
                 "Decision Index (65).")],
          note="Base Labs = laboratoire de recherche interne de Baseten ; "
               "licence : modifications Baseten sous MIT, base Qwen3.5 sous "
               "Apache 2.0.",
          sources=[src("https://labs.baseten.co/articles/mammoth-1-and-elephant-1"
                       "-frontier-decision-models",
                       "Base Labs — rapport Mammoth-1 & Elephant-1 (oct. 2026)"),
                   src("https://huggingface.co/baselabs/mammoth-1",
                       "Hugging Face — baselabs/mammoth-1 (licence)"),
                   src("https://artificialanalysis.ai/articles/decision-index-v2",
                       "Artificial Analysis — Decision Index v2 (2026-11-08)")]),

    entry("Decisions API", "OpenAI", "Décision", "San Francisco", "États-Unis",
          SAN_FRANCISCO,
          ["Fermé (API)"],
          [model("Decisions API (GPT-6 Luna)", "2026-10-22",
                 "GPT-6 Luna (paramètres non communiqués)", "Fermé (API)",
                 "closed",
                 "Généralisée le 2026-10-22 (bêta publique le 2026-10-06) ; "
                 "POST /v1/decisions ; réponses typées predicate / choice / "
                 "score, jusqu'à 400 questions par requête ; 0,10 $/M jetons "
                 "en entrée, sortie non facturée ; intégration native GPT-Live ; "
                 "10× plus rapide que GPT-6 Luna via Responses API.")],
          note="Interface de décision construite sur GPT-6 Luna — pas un modèle "
               "de base distinct.",
          sources=[src("https://openai.com/index/decisions-api/",
                       "OpenAI — Decisions API (2026-10-22)"),
                   src("https://developers.openai.com/api/docs/guides/decisions",
                       "OpenAI — guide Decisions (API)")]),

    entry("DiffusionGemma", "Google", "Décision", "Mountain View",
          "États-Unis", MOUNTAIN_VIEW,
          ["Apache 2.0"],
          [model("DiffusionGemma 26B-A4B", "2026-06-10",
                 "≈26 Md MoE / 3,8 Md actifs", "Apache 2.0", "open",
                 "Modèle de diffusion texte expérimental (blocs générés en "
                 "parallèle ; images et vidéo en entrée) ; devenu moteur de "
                 "décision open de référence via le mode structured-read de "
                 "vLLM : une passe = probabilités calibrées par emplacement. "
                 "Validé Red Hat AI (checkpoints FP8/NVFP4).")],
          note="Base Gemma 4 ; qualité globale inférieure aux Gemma 4 "
               "autorégressifs — positionné pour la vitesse et les workflows "
               "interactifs.",
          sources=[src("https://blog.google/innovation-and-ai/technology/"
                       "developers-tools/diffusion-gemma-faster-text-generation/",
                       "Google — Introducing DiffusionGemma (2026-06-10)"),
                   src("https://developers.redhat.com/articles/2026/09/28/"
                       "run-decision-model-vllm-and-red-hat-ai",
                       "Red Hat Developer — Run decision models on vLLM "
                       "using DiffusionGemma (2026-09-28)")]),
]

# ---- Regroupement par laboratoire (organisation) ----
CAT_ORDER = ["LLM", "Image/Vidéo", "ASR", "World model", "Décision", "Inférence API"]
ACCESS_ORDER = ["open", "pending", "closed"]

def group_by_org(entries):
    groups = {}
    order = []
    for e in entries:
        g = groups.get(e["org"])
        if g is None:
            g = {
                "org": e["org"], "city": e["city"], "country": e["country"],
                "coords": e["coords"], "categories": [], "licenses": [],
                "models": [], "accesses": [], "hardware": [], "notes": [],
                "sources": [],
            }
            groups[e["org"]] = g
            order.append(e["org"])
        else:
            assert g["city"] == e["city"] and g["country"] == e["country"], \
                "ville/pays incoherents pour " + e["org"]
        for m in e["models"]:
            g["models"].append({"family": e["family"], "category": e["category"], **m})
        for l in e["licenses"]:
            if l not in g["licenses"]:
                g["licenses"].append(l)
        for m in e["models"]:
            a = m.get("access", "open")
            if a not in g["accesses"]:
                g["accesses"].append(a)
        if e["category"] not in g["categories"]:
            g["categories"].append(e["category"])
        if e.get("hardware") and e["hardware"] not in g["hardware"]:
            g["hardware"].append(e["hardware"])
        if e.get("note") and e["note"] not in g["notes"]:
            g["notes"].append(e["note"])
        seen = {s["url"] for s in g["sources"]}
        for s in e["sources"]:
            if s["url"] not in seen:
                g["sources"].append(s)
                seen.add(s["url"])
    labs = []
    for org in order:
        g = groups[org]
        # categorie dominante : nb de familles distinctes par categorie,
        # egalite -> ordre CAT_ORDER (LLM d'abord)
        fams = {}
        for m in g["models"]:
            fams.setdefault(m["category"], set()).add(m["family"])
        if fams:
            primary = max(CAT_ORDER, key=lambda c: len(fams.get(c, ())))
        else:
            # feature sans modele (ex. AMI Labs, fournisseurs d'inference) :
            # categorie principale = seule categorie de l'entree
            primary = g["categories"][0] if g["categories"] else CAT_ORDER[0]
        g["categories"].sort(key=CAT_ORDER.index)
        g["accesses"].sort(key=ACCESS_ORDER.index)
        g["primary_category"] = primary
        labs.append({
            "type": "Feature",
            "properties": {
                "org": g["org"],
                "city": g["city"],
                "country": g["country"],
                "categories": g["categories"],
                "primary_category": primary,
                "licenses": g["licenses"],
                "accesses": g["accesses"],
                "models": g["models"],
                "hardware": g["hardware"],
                "notes": g["notes"],
                "sources": g["sources"],
            },
            "geometry": {"type": "Point", "coordinates": None},  # rempli ci-dessous
        })
    # coords par org (depuis les entries)
    coord_by_org = {e["org"]: e["coords"] for e in entries}
    for ft in labs:
        ft["geometry"]["coordinates"] = coord_by_org[ft["properties"]["org"]]
    return labs

labs = group_by_org(ENTRIES)
total_models = sum(len(l["properties"]["models"]) for l in labs)

geojson = {
    "type": "FeatureCollection",
    "metadata": {
        "nom": "Carte des modèles IA 2026",
        "as_of": AS_OF,
        "couverture": "2026",
        "critere_inclusion": (
            "Modèles de base 2026 : poids ouverts (téléchargeables), modèles "
            "propriétaires de référence (API) et modèles annoncés en cours "
            "d'ouverture des poids. Exclus : fine-tunes, quantifications, "
            "sorties antérieures à 2026 — exception : la catégorie « World model » "
            "retient quelques modèles de référence 2025 (écosystème jeune). "
            "Fournisseurs d'inférence (API) référencés via Artificial Analysis. "
            "Modèles de décision (famille Jev / System One, catégorie « Décision » "
            "créée le 2026-12-10) intégrés sur demande."
        ),
        "mainteneur": "Rock Robot",
        "format": "GeoJSON (RFC 7946) — un feature = un laboratoire, une entreprise "
                  "ou un fournisseur d'inférence",
        "nb_laboratoires": len(labs),
        "nb_modeles": total_models,
    },
    "features": labs,
}

REPO = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(REPO, "carte-modeles-ia.geojson")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump(geojson, f, ensure_ascii=False, indent=2)
    f.write("\n")

with open(out, encoding="utf-8") as f:
    gj = json.load(f)
print("OK", out)
print("laboratoires:", len(gj["features"]), "| modeles:", total_models)
print("pays:", sorted({ft["properties"]["country"] for ft in gj["features"]}))
lic = sorted({l for ft in gj["features"] for l in ft["properties"]["licenses"]})
print("licences:", lic)
txt = json.dumps(gj, ensure_ascii=False)
bad = [ch for ch in txt if '\u4e00' <= ch <= '\u9fff' or '\u3040' <= ch <= '\u30ff']
print("CJK chars:", len(bad))
print("[0,0] present:", "[0, 0]" in txt or "[0.0, 0.0]" in txt)
prim = {}
for ft in gj["features"]:
    prim[ft["properties"]["primary_category"]] = prim.get(ft["properties"]["primary_category"], 0) + 1
print("categories dominantes:", prim)
acc = {}
for ft in gj["features"]:
    for a in ft["properties"]["accesses"]:
        acc[a] = acc.get(a, 0) + 1
print("labs par acces:", acc)
print("labs:", [ft["properties"]["org"] for ft in gj["features"]])
