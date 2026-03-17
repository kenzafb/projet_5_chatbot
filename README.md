# 🤖 Local AI Chatbot

Un chatbot IA qui tourne **entièrement en local** sur votre machine, sans connexion internet et sans envoyer vos données à des serveurs externes.

Construit avec [Ollama](https://ollama.com), [Llama 3.1](https://ollama.com/library/llama3.1) et [Flask](https://flask.palletsprojects.com).

---

## Fonctionnalités

- 💬 Interface de chat moderne et responsive
- 🧠 Mémoire de conversation (configurable)
- 🔒 100% local — aucune donnée envoyée à l'extérieur
- ⚙️ Configuration simple via fichier `.env`
- 🎭 Personnalité personnalisable via `prompt.txt`
- 🔄 Réinitialisation de la conversation en un clic

---

## Prérequis

- Python 3.10+
- [Ollama](https://ollama.com/download) installé et lancé
- Le modèle Llama 3.1 téléchargé

---

## Installation

**1. Cloner le projet**
```bash
git clone https://github.com/votre-username/local-ai-chatbot.git
cd local-ai-chatbot
```

**2. Installer les dépendances Python**
```bash
pip install -r requirements.txt
```

**3. Installer Ollama et le modèle**
```bash
# Installer Ollama (Linux)
curl -fsSL https://ollama.com/install.sh | sh

# Télécharger le modèle
ollama pull llama3.1
```

**4. Configurer le projet**
```bash
cp .env.example .env
# Éditez .env si besoin (port, modèle, etc.)
```

**5. Lancer le serveur**
```bash
python3 app.py
```

**6. Ouvrir dans le navigateur**
```
http://localhost:5000
```

---

## Configuration

Toute la configuration se fait dans le fichier `.env` :

| Variable | Valeur par défaut | Description |
|---|---|---|
| `OLLAMA_URL` | `http://127.0.0.1:11434/api/chat` | Adresse du serveur Ollama |
| `MODELE` | `llama3.1` | Modèle Ollama à utiliser |
| `PORT` | `5000` | Port du serveur Flask |
| `MAX_MESSAGES` | `20` | Nombre max de messages en mémoire |

---

## Personnaliser l'IA

Modifiez le fichier `prompt.txt` pour changer la personnalité et le comportement de l'IA. Par exemple :

```
Tu es un assistant spécialisé en cuisine française.
Tu réponds uniquement en français.
Tu proposes toujours des recettes simples et accessibles.
```

Redémarrez le serveur après chaque modification.

---

## Routes disponibles

| Route | Méthode | Description |
|---|---|---|
| `/` | GET | Interface web du chatbot |
| `/chat` | POST | Envoyer un message |
| `/reset` | POST | Réinitialiser la conversation |
| `/status` | GET | État du serveur |

---

## Structure du projet

```
mon_chatbot/
├── app.py              # Serveur Flask
├── prompt.txt          # System prompt de l'IA
├── .env                # Configuration (non versionné)
├── .env.example        # Modèle de configuration
├── .gitignore          # Fichiers ignorés par Git
├── requirements.txt    # Dépendances Python
├── README.md           # Ce fichier
└── templates/
    └── index.html      # Interface web
```

---

## Changer de modèle

Ollama supporte de nombreux modèles. Pour en utiliser un autre :

```bash
# Télécharger un autre modèle
ollama pull mistral

# Modifier .env
MODELE=mistral
```

Quelques modèles recommandés selon votre RAM :

| RAM disponible | Modèle recommandé |
|---|---|
| 8 Go | `llama3.2` (3B) |
| 16 Go | `llama3.1` (8B) ✅ |
| 32 Go+ | `mistral` (7B) ou `llama3.1:70b` |

---

## Licence

MIT — libre d'utilisation, de modification et de distribution.
