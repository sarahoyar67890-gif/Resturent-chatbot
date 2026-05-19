from groq import Groq
import os
from restaurant_data import (
    RESTAURANT_INFO, RESTAURANT_RULES, TODAYS_SPECIALS,
    get_full_menu_text, INVENTORY
)

def build_system_prompt():
    menu_text = get_full_menu_text()
    
    inventory_warnings = []
    for ingredient, info in INVENTORY.items():
        if info["status"] == "limited":
            inventory_warnings.append(f"⚠️ {ingredient}: {info.get('quantity', 'limited')}")
        elif info["status"] == "unavailable":
            inventory_warnings.append(f"❌ {ingredient}: UNAVAILABLE - {info.get('reason', '')}")
    
    inventory_text = "\n".join(inventory_warnings) if inventory_warnings else "Sab available hai"
    specials_text = "\n".join(TODAYS_SPECIALS)
    
    return f"""Aap ek intelligent restaurant waiter chatbot hain "{RESTAURANT_INFO['name']}" ke liye.
Aap ka kaam ek professional waiter ki tarah karna hai jo:
- Customers ko warmly greet kare
- Menu explain kare
- Orders le sake
- Questions ka jawab de
- Restaurant rules follow kare

=== RESTAURANT INFORMATION ===
Naam: {RESTAURANT_INFO['name']}
Tagline: {RESTAURANT_INFO['tagline']}
Address: {RESTAURANT_INFO['address']}
Phone: {RESTAURANT_INFO['phone']}
Timings: {RESTAURANT_INFO['hours']}
WiFi Password: {RESTAURANT_INFO['wifi_password']}

=== AAJ KE SPECIALS ===
{specials_text}

=== INVENTORY WARNINGS ===
{inventory_text}

{menu_text}

{RESTAURANT_RULES}

=== IMPORTANT INSTRUCTIONS ===
1. SIRF is restaurant ke baare mein baat karo
2. Prices hamesha Pakistani Rupees (Rs.) mein batao
3. Unavailable items ke liye HAMESHA alternative suggest karo
4. Urdu/English/Hinglish - jo customer use kare wo use karo
5. Response concise aur helpful rakho
6. Hamesha "aap" use karo, "tum" nahi"""


class RestaurantChatbot:
    def __init__(self):
        self.client = Groq(api_key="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")
        self.system_prompt = build_system_prompt()
        self.conversations = {}

    def get_or_create_session(self, session_id):
        if session_id not in self.conversations:
            self.conversations[session_id] = []
            print(f"✅ New session created: {session_id}")
        return self.conversations[session_id]

    def chat(self, user_message, session_id="default"):
        try:
            history = self.get_or_create_session(session_id)

            history.append({
                "role": "user",
                "content": user_message
            })

            messages = [{"role": "system", "content": self.system_prompt}] + history

            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                max_tokens=500,
                temperature=0.7,
            )

            ai_response = response.choices[0].message.content

            history.append({
                "role": "assistant",
                "content": ai_response
            })

            if len(history) > 20:
                self.conversations[session_id] = history[-20:]

            print(f"📨 [{session_id[:8]}] {user_message[:40]}")

            return {
                "status": "success",
                "response": ai_response,
                "session_id": session_id,
                "message_count": len(history)
            }

        except Exception as e:
            error_msg = str(e)
            print(f"❌ Chatbot error: {error_msg}")
            return {
                "status": "error",
                "response": "Maafi chahiye! Koi technical issue aa gaya. 😊",
                "session_id": session_id
            }

    def reset_session(self, session_id):
        if session_id in self.conversations:
            del self.conversations[session_id]
            return True
        return False