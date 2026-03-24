# ☕ Brew Café — Full Stack Coffee Website

A premium Starbucks-inspired coffee ordering website built with **Flask + MongoDB + Python**.

---

## 🗂️ Project Structure

```
brew/
├── app.py               # Main Flask app — all routes
├── chatbot.py           # BrewBot — rule-based AI order assistant
├── requirements.txt     # Python dependencies
├── templates/
│   ├── base.html        # Shared navbar, footer, chatbot widget
│   ├── home.html        # Landing page
│   ├── menu.html        # Full menu with search & category filter
│   ├── cart.html        # Cart with live quantity controls
│   ├── login.html       # Login page
│   ├── signup.html      # Sign up page
│   ├── profile.html     # User profile + order history
│   └── about.html       # About / Contact page
└── static/
    ├── css/style.css    # All styles — warm cream/espresso palette
    └── js/main.js       # Cart logic + chatbot UI
```

---

## ⚙️ Setup & Run

### 1. Install MongoDB
Make sure MongoDB is running locally on port 27017.
- **Windows**: Download from https://www.mongodb.com/try/download/community
- **macOS**: `brew install mongodb-community`
- **Linux**: `sudo apt install mongodb`

Start MongoDB:
```bash
# macOS/Linux
mongod --dbpath /data/db

# Windows (as a service — usually starts automatically)
net start MongoDB
```

### 2. Install Python dependencies
```bash
cd brew
pip install -r requirements.txt
```

### 3. Run the app
```bash
python app.py
```

Open your browser at: **http://localhost:5000**

---

## ✨ Features

| Feature | Details |
|---|---|
| 🏠 Home Page | Hero section, popular picks, why-Brew section |
| 📋 Menu | 19 items across 4 categories, search + filter |
| 🛒 Cart | Live add/remove/quantity update without page reload |
| ✅ Checkout | Places order, saves to MongoDB |
| 👤 Auth | Signup, login, logout with password hashing |
| 📦 Order History | Full past orders on profile page |
| ☕ BrewBot | Rule-based chatbot — menu help, recommendations, hours |
| 📱 Responsive | Mobile-friendly layout |

---

## 🤖 BrewBot — What It Can Answer

- "What's on the menu?"
- "What cold drinks do you have?"
- "Recommend something strong / sweet / light"
- "How much does a latte cost?"
- "When are you open?"
- "Do you have WiFi?"
- "How do I pay?"
- "Where are you located?"

---

## 🗃️ MongoDB Collections

| Collection | Purpose |
|---|---|
| `brew_cafe.menu` | All menu items (auto-seeded on first run) |
| `brew_cafe.users` | Registered users (passwords hashed) |
| `brew_cafe.orders` | Placed orders with items, totals, timestamps |

---

## 🎨 Design

- **Fonts**: Playfair Display (headings) + DM Sans (body)
- **Palette**: Cream `#faf5ef`, Espresso `#2c1810`, Amber `#c8742a`
- **Style**: Warm, premium, Starbucks-inspired

---

## 🔧 Customisation Tips

- Add more menu items in `app.py` → `seed_menu()`
- Teach BrewBot new responses in `chatbot.py` → `self.intents`
- Change colours in `static/css/style.css` → `:root` variables
- Change MongoDB URI in `app.py` → `MongoClient("...")`
