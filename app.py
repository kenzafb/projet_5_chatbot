import os
import requests
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv

# ─────────────────────────────────────────────
# CHARGEMENT DE LA CONFIG
# load_dotenv() lit le fichier .env et rend
# ses valeurs accessibles via os.getenv()
# ─────────────────────────────────────────────
load_dotenv()

OLLAMA_URL   = os.getenv("OLLAMA_URL",   "http://127.0.0.1:11434/api/chat")
MODELE       = os.getenv("MODELE",       "llama3.1")
PORT         = int(os.getenv("PORT",     5000))
MAX_MESSAGES = int(os.getenv("MAX_MESSAGES", 20))

# ─────────────────────────────────────────────
# CHARGEMENT DU SYSTEM PROMPT
# On lit le fichier prompt.txt une seule fois
# au démarrage du serveur.
# Si le fichier n'existe pas, on met un prompt
# de secours pour éviter un crash.
# ─────────────────────────────────────────────
def charger_prompt():
    try:
        with open("prompt.txt", "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        print("⚠️  prompt.txt introuvable, utilisation du prompt par défaut.")
        return "Tu es une assistante IA utile qui parle français."

SYSTEM_PROMPT = charger_prompt()

# ─────────────────────────────────────────────
# VÉRIFICATION QU'OLLAMA EST BIEN LANCÉ
# On fait un simple ping au démarrage.
# Si Ollama ne répond pas, on prévient
# l'utilisateur tout de suite.
# ─────────────────────────────────────────────
def verifier_ollama():
    try:
        requests.get("http://127.0.0.1:11434", timeout=3)
        print("✅ Ollama détecté et opérationnel.")
    except requests.exceptions.ConnectionError:
        print("❌ ATTENTION : Ollama ne semble pas lancé !")
        print("   Lance-le avec : ollama serve")

verifier_ollama()

# ─────────────────────────────────────────────
# INITIALISATION FLASK
# ─────────────────────────────────────────────
app = Flask(__name__)
historique = []

# ─────────────────────────────────────────────
# ROUTE PRINCIPALE
# ─────────────────────────────────────────────
@app.route("/")
def accueil():
    return render_template("index.html")

# ─────────────────────────────────────────────
# ROUTE CHAT
# ─────────────────────────────────────────────
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data or not data.get("message", "").strip():
        return jsonify({"erreur": "Message vide"}), 400

    message_utilisateur = data["message"].strip()

    # Ajout du message à l'historique
    historique.append({
        "role": "user",
        "content": message_utilisateur
    })

    # ── Limite de mémoire ──────────────────────
    # Si l'historique dépasse MAX_MESSAGES, on
    # supprime les 2 messages les plus anciens
    # (1 user + 1 assistant) pour garder le fil
    # sans que ça grossisse à l'infini.
    # ──────────────────────────────────────────
    while len(historique) > MAX_MESSAGES:
        historique.pop(0)
        historique.pop(0)

    # Envoi à Ollama
    try:
        reponse_ollama = requests.post(
            OLLAMA_URL,
            json={
                "model": MODELE,
                "system": SYSTEM_PROMPT,
                "messages": historique,
                "stream": False
            },
            timeout=60
        )
        reponse_ollama.raise_for_status()

    except requests.exceptions.ConnectionError:
        historique.pop()
        return jsonify({"erreur": "Ollama n'est pas lancé. Lance : ollama serve"}), 503

    except requests.exceptions.Timeout:
        historique.pop()
        return jsonify({"erreur": "Ollama met trop de temps à répondre."}), 504

    except requests.exceptions.RequestException as e:
        historique.pop()
        return jsonify({"erreur": f"Erreur inattendue : {str(e)}"}), 500

    # Extraction de la réponse
    texte_reponse = reponse_ollama.json()["message"]["content"]

    historique.append({
        "role": "assistant",
        "content": texte_reponse
    })

    return jsonify({"reponse": texte_reponse})

# ─────────────────────────────────────────────
# ROUTE RESET
# ─────────────────────────────────────────────
@app.route("/reset", methods=["POST"])
def reset():
    historique.clear()
    return jsonify({"status": "ok"})

# ─────────────────────────────────────────────
# ROUTE STATUS
# Utile pour vérifier que le serveur tourne
# depuis l'extérieur (monitoring, debug)
# ─────────────────────────────────────────────
@app.route("/status")
def status():
    return jsonify({
        "status": "ok",
        "modele": MODELE,
        "messages_en_memoire": len(historique),
        "max_messages": MAX_MESSAGES
    })

# ─────────────────────────────────────────────
# DÉMARRAGE
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print(f"\n🚀 Chatbot démarré sur http://localhost:{PORT}")
    print(f"📋 Modèle : {MODELE}")
    print(f"🧠 Mémoire : {MAX_MESSAGES} messages max\n")
    app.run(debug=False, port=PORT)
