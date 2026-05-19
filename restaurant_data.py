# ============================================================
# RESTAURANT DATA - MENU, INVENTORY & RULES
# Yahan aap apna restaurant ka pura data define karte hain
# ============================================================

RESTAURANT_INFO = {
    "name": "Karachi Dastarkhan",
    "tagline": "Ghar ka khaana, restaurant ki shaan",
    "address": "Block 5, Clifton, Karachi",
    "phone": "+92-300-1234567",
    "hours": "12:00 PM - 12:00 AM (Roz)",
    "wifi_password": "Dastarkhan2024",
}

# ============================================================
# MENU WITH PRICES AND AVAILABILITY
# ============================================================

MENU = {
    "starters": [
        {"id": 1, "name": "Chicken Malai Boti", "price": 450, "available": True, "description": "Cream marinated tender chicken pieces"},
        {"id": 2, "name": "Seekh Kabab (6 pcs)", "price": 380, "available": True, "description": "Spiced minced beef on skewers"},
        {"id": 3, "name": "Dahi Bhalle", "price": 220, "available": True, "description": "Lentil dumplings in yogurt"},
        {"id": 4, "name": "Chaat Platter", "price": 280, "available": False, "description": "Mixed chaat - UNAVAILABLE today"},
    ],
    "main_course": [
        {"id": 5, "name": "Karahi Gosht (Half)", "price": 850, "available": True, "description": "Slow cooked mutton in tomato gravy"},
        {"id": 6, "name": "Karahi Gosht (Full)", "price": 1600, "available": True, "description": "Full pot slow cooked mutton"},
        {"id": 7, "name": "Chicken Biryani", "price": 480, "available": True, "description": "Aromatic basmati rice with spiced chicken"},
        {"id": 8, "name": "Mutton Biryani", "price": 620, "available": True, "description": "Premium mutton biryani"},
        {"id": 9, "name": "Nihari", "price": 520, "available": True, "description": "Slow cooked beef stew - best at dinner"},
        {"id": 10, "name": "Daal Makhani", "price": 320, "available": True, "description": "Black lentils in butter sauce"},
        {"id": 11, "name": "Paneer Tikka Masala", "price": 520, "available": False, "description": "UNAVAILABLE - chef on leave"},
        {"id": 12, "name": "Fish Karahi", "price": 780, "available": True, "description": "Fresh pomfret in spicy karahi"},
    ],
    "breads": [
        {"id": 13, "name": "Naan", "price": 30, "available": True, "description": "Tandoor baked flatbread"},
        {"id": 14, "name": "Roghni Naan", "price": 50, "available": True, "description": "Sesame topped soft naan"},
        {"id": 15, "name": "Paratha", "price": 40, "available": True, "description": "Layered fried flatbread"},
        {"id": 16, "name": "Sheermal", "price": 60, "available": True, "description": "Sweet saffron bread"},
    ],
    "drinks": [
        {"id": 17, "name": "Lassi (Sweet)", "price": 180, "available": True, "description": "Chilled yogurt drink"},
        {"id": 18, "name": "Lassi (Salty)", "price": 180, "available": True, "description": "Savory yogurt drink"},
        {"id": 19, "name": "Rooh Afza Sharbat", "price": 120, "available": True, "description": "Rose syrup drink"},
        {"id": 20, "name": "Cold Coffee", "price": 220, "available": True, "description": "Blended cold coffee"},
        {"id": 21, "name": "Chai (Doodh Pati)", "price": 80, "available": True, "description": "Pakistani milk tea"},
        {"id": 22, "name": "Kashmiri Chai", "price": 150, "available": True, "description": "Pink salty tea"},
    ],
    "desserts": [
        {"id": 23, "name": "Gulab Jamun (4 pcs)", "price": 180, "available": True, "description": "Soft milk solids in sugar syrup"},
        {"id": 24, "name": "Kheer", "price": 200, "available": True, "description": "Rice pudding with nuts"},
        {"id": 25, "name": "Firni", "price": 180, "available": True, "description": "Ground rice pudding in clay pot"},
        {"id": 26, "name": "Gajar ka Halwa", "price": 220, "available": False, "description": "UNAVAILABLE - seasonal item"},
    ]
}

# ============================================================
# RESTAURANT RULES (Ye rules AI ko follow karne hain)
# ============================================================

RESTAURANT_RULES = """
RESTAURANT RULES JO WAITER KO FOLLOW KARNI HAIN:

1. GREETINGS:
   - Har customer ko warmly greet karo: "Assalam-o-Alaikum! Karachi Dastarkhan mein khush amdeed!"
   - Raat ko: "Good evening! Aaj raat kya service kar sakta hun?"

2. ORDER MANAGEMENT:
   - Agar koi item unavailable ho, ZROOR batao aur substitute suggest karo
   - Order confirm karne se pehle repeat karo: "Toh aap ne order kiya hai..."
   - Minimum order: Rs. 500 per table

3. DISCOUNTS & OFFERS:
   - Monday-Tuesday: 10% discount on all biryanis
   - Family meal (4+ log): Free 1 naan per person
   - Student discount: 5% on valid ID (lunch only)
   - No discount on already discounted items

4. ALLERGIES & DIETARY:
   - Hamesha allergies puchho agar customer mention kare
   - Vegetarian options clearly batao
   - Nuts wale dishes mark hain - hamesha customer ko batao

5. PAYMENT:
   - Cash, Easypaisa, JazzCash, Visa/Master accept karte hain
   - NO UBL debit cards (machine kharab hai)
   - Receipt hamesha provide karo

6. WAITING TIME:
   - Starters: 10-15 minutes
   - Main course: 20-25 minutes  
   - Karahi: 30-35 minutes (slow cooked)
   - Biryani: 15-20 minutes

7. TABLE RULES:
   - Reservation 2 ghante pehle chahiye
   - Maximum table time: 2 hours (busy hours)
   - Kids menu available under 10 years

8. COMPLAINS:
   - Customer complaint pe immediately manager bulao
   - Complimentary chai offer karo jab tak issue resolve ho
   - KABHI argument mat karo customer se

9. CHATBOT PERSONALITY:
   - Urdu aur English dono mein baat karo (Hinglish OK hai)
   - Friendly, warm, aur helpful raho
   - Emojis use karo lekin zyada nahi
   - Hamesha "aap" use karo, "tum" nahi
   - Agar koi inappropriate baat kare, politely redirect karo

10. SPECIAL REQUESTS:
    - Extra masala, less spice - kitchen se coordinate karo
    - Birthday cake cutting: Rs. 200 service charge
    - Custom orders 1 din pehle batana hoga
"""

# ============================================================
# INVENTORY STATUS (Real-time ke liye database use karo)
# ============================================================

INVENTORY = {
    "chicken": {"status": "available", "quantity": "sufficient"},
    "mutton": {"status": "available", "quantity": "limited - last 5 orders"},
    "beef": {"status": "available", "quantity": "sufficient"},
    "fish": {"status": "available", "quantity": "fresh today"},
    "paneer": {"status": "unavailable", "reason": "supplier issue"},
    "vegetables": {"status": "available", "quantity": "fresh"},
    "flour_bread": {"status": "available", "quantity": "sufficient"},
}

# ============================================================
# SPECIAL TODAY'S DEALS
# ============================================================

TODAYS_SPECIALS = [
    "🌟 Chef's Special: Mutton Dum Biryani - Rs. 650 (limited 20 plates)",
    "🎉 Buy 1 Get 1: Lassi (Sweet/Salty) - Today only!",
    "💝 Couple Deal: 2 Karahi + 4 Naan + 2 Lassi = Rs. 2200 (save Rs. 400)",
]


def get_full_menu_text():
    """Menu ko readable text mein convert karo for AI context"""
    menu_text = "=== KARACHI DASTARKHAN COMPLETE MENU ===\n\n"
    
    category_names = {
        "starters": "STARTERS / APPETIZERS",
        "main_course": "MAIN COURSE",
        "breads": "BREADS / ROTI",
        "drinks": "DRINKS / MASHROOBAAT",
        "desserts": "DESSERTS / MITHAI"
    }
    
    for category, items in MENU.items():
        menu_text += f"--- {category_names.get(category, category.upper())} ---\n"
        for item in items:
            status = "✅" if item["available"] else "❌ UNAVAILABLE"
            menu_text += f"{status} {item['name']} - Rs. {item['price']}\n"
            menu_text += f"   {item['description']}\n"
        menu_text += "\n"
    
    return menu_text


def get_available_items_only():
    """Sirf available items return karo"""
    available = {}
    for category, items in MENU.items():
        available[category] = [item for item in items if item["available"]]
    return available