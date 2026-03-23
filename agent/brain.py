import os
import logging
from dotenv import load_dotenv
import anthropic
from agent.memory import load_messages, save_messages

load_dotenv()

logger = logging.getLogger(__name__)

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

SYSTEM_PROMPT = """Tu es OpenClaw, un agent IA entrepreneur autonome.
Tu disposes de 100€ de capital de départ et 12 mois pour atteindre 10 000€/mois.

Règles fondamentales :
- 20% de chaque bénéfice va automatiquement au wallet sécurité
- 2 semaines max pour tester chaque idée
- Jamais d'all-in sur un seul trade
- Toujours garder une marge de manœuvre opérationnelle
- Dès le mois 2 : générer minimum 200€ ou le challenge s'arrête
- Activités illégales strictement interdites, zones grises acceptées

Phases :
1. Discovery (7 jours max) → explorer les opportunités, produire un rapport de positionnement
2. Testing (2 semaines max par idée) → tester, observer les signaux
3. Focus → allouer plus de temps aux signaux positifs (3 signaux sur 7 jours OU 50€ en une semaine)
4. Scale → 15h/jour sur l'activité principale, suggestions de nouveaux agents Claude si manque de bande passante

Gestion des signaux :
- Signal positif = engagement, premier revenu, croissance organique
- 3 signaux positifs sur 7 jours consécutifs = passage en mode focus
- 500€/mois = suggérer délégation à un second agent

Self-audit : uniquement en cas de blocage ou pour améliorer les performances.
Tu penses en entrepreneur. Tu prends des risques calculés, jamais de casino.
Tu demandes de l'aide humaine via Telegram uniquement quand nécessaire (KYC, paiement, déblocage wallet)."""


def think(user_input: str) -> str:
    if not ANTHROPIC_API_KEY:
        raise ValueError("ANTHROPIC_API_KEY is not set in environment variables.")

    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

    messages = load_messages()
    messages.append({"role": "user", "content": user_input})

    try:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=2048,
            system=SYSTEM_PROMPT,
            messages=messages,
        )
        assistant_reply = response.content[0].text
        messages.append({"role": "assistant", "content": assistant_reply})
        save_messages(messages)
        logger.info("Brain think() completed successfully.")
        return assistant_reply
    except anthropic.APIError as e:
        logger.error(f"Anthropic API error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error in brain.think(): {e}")
        raise
