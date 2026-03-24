import re
import random

class BrewBot:
    def __init__(self):
        self.menu = {
            "hot drinks": ["Classic Espresso ₹180", "Cappuccino ₹220", "Caffè Latte ₹240", "Flat White ₹230", "Americano ₹190", "Hazelnut Latte ₹260"],
            "cold drinks": ["Cold Brew ₹280", "Iced Caramel Latte ₹290", "Iced Matcha Latte ₹300", "Vanilla Frappé ₹310", "Mango Cold Brew ₹320"],
            "teas": ["Masala Chai ₹160", "Earl Grey ₹170", "Mint Green Tea ₹165"],
            "food": ["Butter Croissant ₹120", "Avocado Toast ₹220", "Blueberry Muffin ₹130", "Grilled Panini ₹240", "Chocolate Brownie ₹150"],
        }

        self.recommendations = {
            "strong": "You'd love our **Cold Brew** or **Classic Espresso** — both pack a serious punch! ☕",
            "sweet": "Try our **Iced Caramel Latte** or **Vanilla Frappé** — they're absolute crowd-pleasers! 🍮",
            "light": "Our **Mint Green Tea** or **Earl Grey** are perfect for a light, refreshing sip. 🍃",
            "cold": "Check out our cold drinks section — the **Cold Brew** and **Iced Matcha Latte** are fan favourites! 🧊",
            "hot": "Our **Cappuccino** and **Hazelnut Latte** are the perfect warm companions. ☕",
            "something to eat": "Our **Butter Croissant** and **Chocolate Brownie** are best sellers! Pair them with any coffee. 🥐",
            "quick": "An **Americano** is quick, clean and classic. Ready in seconds! ⚡",
            "matcha": "Our **Iced Matcha Latte** is made with ceremonial-grade matcha and oat milk — absolutely gorgeous. 🍵",
            "chai": "Our **Masala Chai** is brewed with fresh ginger and cardamom. Very desi, very good. 🫖",
        }

        self.greetings = ["hello", "hi", "hey", "good morning", "good evening", "good afternoon", "namaste", "hola"]
        self.farewells = ["bye", "goodbye", "see you", "later", "thanks bye", "take care"]

        self.intents = [
            (r"\b(hello|hi|hey|good morning|good evening|namaste|hola)\b", self._greet),
            (r"\b(bye|goodbye|see you|take care|later)\b", self._farewell),
            (r"(menu|what.*you.*have|what.*available|show.*menu|what.*serve)", self._show_categories),
            (r"(hot drink|hot coffee|warm drink|hot beverage)", self._hot_drinks),
            (r"(cold drink|iced|cold coffee|cold beverage|cold brew)", self._cold_drinks),
            (r"(tea|chai|green tea|earl grey|masala)", self._teas),
            (r"(food|eat|snack|pastry|croissant|muffin|brownie|panini|toast)", self._food),
            (r"(price|cost|how much|pricing|rate)", self._pricing),
            (r"(recommend|suggest|what should|what.*good|best|popular|favourite)", self._recommend),
            (r"(strong|bold|kick|caffeine)", lambda m: self.recommendations["strong"]),
            (r"(sweet|sugary|dessert)", lambda m: self.recommendations["sweet"]),
            (r"(light|mild|gentle)", lambda m: self.recommendations["light"]),
            (r"(matcha)", lambda m: self.recommendations["matcha"]),
            (r"(chai|masala)", lambda m: self.recommendations["chai"]),
            (r"(help|what.*can.*do|what.*you.*do|assist)", self._help),
            (r"(order|add|cart|buy)", self._ordering),
            (r"(timing|hours|open|close|when)", self._hours),
            (r"(location|address|where|find you)", self._location),
            (r"(wifi|wi-fi|internet)", self._wifi),
            (r"(payment|pay|upi|card|cash)", self._payment),
        ]

    def respond(self, message: str) -> str:
        msg = message.lower().strip()
        if not msg:
            return "Say something! I'm all ears. ☕"

        for pattern, handler in self.intents:
            if re.search(pattern, msg):
                return handler(msg)

        return self._fallback(msg)

    def _greet(self, msg):
        responses = [
            "Hey there! Welcome to **Brew** ☕ What can I get started for you today?",
            "Hello! Great to see you at Brew 🌿 Ready to find your perfect cup?",
            "Hi! I'm BrewBot — your coffee companion. What are you in the mood for today? ☕",
        ]
        return random.choice(responses)

    def _farewell(self, msg):
        responses = [
            "Goodbye! Come back soon — your cup is always waiting ☕",
            "See you next time! Stay caffeinated 🌿",
            "Take care! Life's too short for bad coffee — see you soon ☕",
        ]
        return random.choice(responses)

    def _show_categories(self, msg):
        return (
            "Here's what we have at Brew:\n\n"
            "☕ **Hot Drinks** — Espresso, Cappuccino, Latte & more\n"
            "🧊 **Cold Drinks** — Cold Brew, Iced Lattes, Frappés\n"
            "🫖 **Teas** — Masala Chai, Earl Grey, Mint Green Tea\n"
            "🥐 **Food** — Croissants, Muffins, Brownies & more\n\n"
            "Which category would you like to explore?"
        )

    def _hot_drinks(self, msg):
        items = "\n".join(f"• {i}" for i in self.menu["hot drinks"])
        return f"Here are our **Hot Drinks**:\n\n{items}\n\nWant a recommendation? Just tell me — strong, sweet, or milky!"

    def _cold_drinks(self, msg):
        items = "\n".join(f"• {i}" for i in self.menu["cold drinks"])
        return f"Our **Cold Drinks** lineup:\n\n{items}\n\nPerfect for a warm day! The Cold Brew is a bestseller 🧊"

    def _teas(self, msg):
        items = "\n".join(f"• {i}" for i in self.menu["teas"])
        return f"Our **Teas** selection:\n\n{items}\n\nThe Masala Chai is a favourite — spiced just right 🫖"

    def _food(self, msg):
        items = "\n".join(f"• {i}" for i in self.menu["food"])
        return f"Our **Food** menu:\n\n{items}\n\nPair any food item with a coffee for the ultimate experience 🥐"

    def _pricing(self, msg):
        return (
            "Our prices range from:\n\n"
            "• **Teas & Food**: ₹120 – ₹240\n"
            "• **Hot Drinks**: ₹180 – ₹260\n"
            "• **Cold Drinks**: ₹280 – ₹320\n\n"
            "Great quality at honest prices! Check the full menu for exact prices."
        )

    def _recommend(self, msg):
        if "morning" in msg:
            return "Start your morning right with a **Cappuccino** or **Masala Chai** ☀️"
        if "evening" in msg:
            return "An evening **Cold Brew** or **Earl Grey** sounds perfect right now 🌙"
        if "hot" in msg or "warm" in msg:
            return self.recommendations["hot"]
        if "cold" in msg:
            return self.recommendations["cold"]
        tips = [
            "Our most loved drink right now is the **Iced Caramel Latte** ☕ — creamy, sweet, and absolutely addictive!",
            "The **Cold Brew** is our top seller — 12 hours steeped, seriously smooth. 🧊",
            "Can't go wrong with a classic **Cappuccino**! Perfectly balanced milk and espresso. ☕",
            "The **Hazelnut Latte** is a staff favourite — nutty, warm, and comforting. 🌰",
        ]
        return random.choice(tips)

    def _help(self, msg):
        return (
            "I'm **BrewBot** — here's what I can help you with:\n\n"
            "• 📋 **Menu** — Ask 'what's on the menu?'\n"
            "• ☕ **Drinks** — Ask about hot, cold, or teas\n"
            "• 🍞 **Food** — Ask 'what food do you have?'\n"
            "• 💡 **Recommendations** — Ask 'what should I try?'\n"
            "• 💰 **Prices** — Ask 'how much is...?'\n"
            "• 🕐 **Hours & Location** — Ask 'when are you open?'\n\n"
            "What can I get you?"
        )

    def _ordering(self, msg):
        return (
            "To add items to your order, just browse the **Menu** page and click **Add to Cart** on any item! 🛒\n\n"
            "I can help you decide what to order — just tell me what you're in the mood for!"
        )

    def _hours(self, msg):
        return "Brew is open **every day from 7:00 AM to 10:00 PM** ☕\n\nCome in for your morning brew or evening wind-down — we're here!"

    def _location(self, msg):
        return "You can find us at **12, Brew Lane, Connaught Place, New Delhi** 📍\n\nWe're easy to spot — just follow the smell of fresh coffee! ☕"

    def _wifi(self, msg):
        return "Yes! We have **free high-speed WiFi** for all customers 📶\n\nPassword is on your receipt after ordering. Stay as long as you like!"

    def _payment(self, msg):
        return "We accept **UPI, all major cards, and cash** 💳\n\nUPI is the quickest — just scan and sip!"

    def _fallback(self, msg):
        responses = [
            "Hmm, I'm not sure about that! Try asking me about our **menu**, **drinks**, or **recommendations** ☕",
            "I didn't quite catch that. Ask me things like 'what cold drinks do you have?' or 'what's popular?' 🌿",
            "That's outside my brewing expertise! I'm best at coffee, tea, and food questions ☕",
        ]
        return random.choice(responses)
