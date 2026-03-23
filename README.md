# OpenClaw

Agent IA entrepreneur autonome propulsé par Claude (Anthropic).
Objectif : partir de 100€ et atteindre 10 000€/mois en 12 mois.

## Architecture

```
openclaw/
├── agent/
│   ├── brain.py        # Client Anthropic, logique de pensée
│   └── memory.py       # Mémoire persistante SQLite (50 messages)
├── tg/
│   └── bot.py          # Bot Telegram (commandes + notifications)
├── scheduler/
│   └── jobs.py         # Jobs planifiés (APScheduler)
├── data/
│   └── logs/           # Logs journaliers
├── main.py             # Point d'entrée
└── .env.example        # Template de configuration
```

## Fonctionnalités

- **Boucle principale** toutes les 30 minutes : analyse et action prioritaire
- **Rapport quotidien** à 20h00
- **Rapport hebdomadaire** le dimanche à 19h00
- **Commandes Telegram** :
  - `/status` → état actuel de l'agent
  - `/pause` → suspend la boucle principale
  - `/resume` → reprend la boucle principale

## Installation

### Prérequis

- Python 3.12+
- Compte Anthropic (API key)
- Bot Telegram (token via @BotFather)

### Étapes

```bash
# 1. Cloner le repo
git clone https://github.com/<votre-user>/openclaw.git
cd openclaw

# 2. Créer le venv
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows

# 3. Installer les dépendances
pip install anthropic "python-telegram-bot[job-queue]" apscheduler python-dotenv

# 4. Configurer l'environnement
cp .env.example .env
# Éditer .env avec vos clés

# 5. Lancer
python main.py
```

## Configuration

Copier `.env.example` en `.env` et remplir :

```env
ANTHROPIC_API_KEY=sk-ant-...
TELEGRAM_BOT_TOKEN=123456:ABC...
TELEGRAM_CHAT_ID=votre_chat_id
```

Pour obtenir le `TELEGRAM_CHAT_ID` : envoyer un message à `@userinfobot` sur Telegram.

## Déploiement serveur

```bash
# Depuis votre machine locale
scp -r ./openclaw user@serveur:~/openclaw

# Sur le serveur
cd ~/openclaw
python3 -m venv venv
source venv/bin/activate
pip install anthropic "python-telegram-bot[job-queue]" apscheduler python-dotenv
python main.py
```

Pour lancer en arrière-plan avec persistance :

```bash
nohup python main.py > data/logs/nohup.log 2>&1 &
```

## Stratégie de l'agent

| Phase | Durée | Objectif |
|---|---|---|
| Discovery | 7 jours max | Explorer les opportunités |
| Testing | 2 semaines max/idée | Tester, observer les signaux |
| Focus | — | 3 signaux positifs sur 7 jours OU 50€/semaine |
| Scale | — | 15h/jour, suggestion délégation à 500€/mois |

**Règle des 20%** : chaque bénéfice alimente automatiquement un wallet sécurité.
