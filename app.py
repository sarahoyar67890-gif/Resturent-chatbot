from dotenv import load_dotenv
load_dotenv()
from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid
import time
import traceback

from chatbot import RestaurantChatbot
from restaurant_data import MENU, TODAYS_SPECIALS, RESTAURANT_INFO

# ============================================================
# APP SETUP
# ============================================================

app = Flask(__name__)
CORS(app)

chatbot = RestaurantChatbot()

print("🍽️  Karachi Dastarkhan Chatbot Server starting...")


# ============================================================
# CHAT ENDPOINT
# ============================================================

@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({
                "status": "error",
                "response": "Invalid JSON request"
            }), 400

        user_message = data.get("message", "").strip()
        session_id = data.get("session_id", str(uuid.uuid4()))

        if not user_message:
            return jsonify({
                "status": "error",
                "response": "Message required"
            }), 400

        if len(user_message) > 1000:
            return jsonify({
                "status": "error",
                "response": "Message too long"
            }), 400

        # AI processing
        start_time = time.time()
        result = chatbot.chat(user_message, session_id)
        response_time = round(time.time() - start_time, 2)

        # ensure safe response structure
        if not isinstance(result, dict):
            result = {
                "status": "success",
                "response": str(result)
            }

        result["response_time"] = response_time

        print(f"📨 [{session_id[:8]}] {user_message[:40]} | ⏱️ {response_time}s")

        return jsonify(result)

    except Exception as e:
        print("❌ ERROR:", e)
        traceback.print_exc()

        return jsonify({
            "status": "error",
            "response": "Server error occurred. Please try again later."
        }), 500


# ============================================================
# MENU ENDPOINT
# ============================================================

@app.route("/api/menu", methods=["GET"])
def get_menu():
    try:
        return jsonify({
            "status": "success",
            "menu": MENU,
            "specials": TODAYS_SPECIALS,
            "restaurant": RESTAURANT_INFO
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": "Menu load failed"
        }), 500


# ============================================================
# RESET SESSION
# ============================================================

@app.route("/api/reset", methods=["POST"])
def reset_chat():
    try:
        data = request.get_json(silent=True)
        session_id = data.get("session_id") if data else None

        if session_id:
            chatbot.reset_session(session_id)

        return jsonify({
            "status": "success",
            "message": "Conversation reset!"
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": "Reset failed"
        }), 500


# ============================================================
# HEALTH CHECK
# ============================================================

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "running",
        "restaurant": RESTAURANT_INFO.get("name", "Restaurant"),
        "active_sessions": len(getattr(chatbot, "conversations", {}))
    })


# ============================================================
# HOME
# ============================================================

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": f"Welcome to {RESTAURANT_INFO['name']} API!",
        "endpoints": {
            "chat": "POST /api/chat",
            "menu": "GET /api/menu",
            "reset": "POST /api/reset",
            "health": "GET /api/health"
        }
    })


# ============================================================
# RUN SERVER
# ============================================================

if __name__ == "__main__":
    print("✅ Server running on http://localhost:5000")
    print("📋 Open frontend/index.html in browser")
    print("=" * 50)

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )