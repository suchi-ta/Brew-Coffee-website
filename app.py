from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from pymongo import MongoClient
from bson.objectid import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from dotenv import load_dotenv
from chatbot import BrewBot
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

client = MongoClient(os.getenv("MONGO_URI"))
db = client["brew_cafe"]
users_col = db["users"]
orders_col = db["orders"]
menu_col = db["menu"]

# Initialize chatbot
bot = BrewBot()

# Seed menu if empty
def seed_menu():
    if menu_col.count_documents({}) == 0:
        menu_items = [
            # Hot Drinks
            {"name": "Classic Espresso", "category": "Hot Drinks", "price": 180, "description": "Rich, bold single shot of our signature blend", "emoji": "☕", "popular": True, "tags": ["espresso", "strong", "classic"]},
            {"name": "Cappuccino", "category": "Hot Drinks", "price": 220, "description": "Perfectly steamed milk foam over espresso", "emoji": "☕", "popular": True, "tags": ["cappuccino", "milk", "creamy"]},
            {"name": "Caffè Latte", "category": "Hot Drinks", "price": 240, "description": "Smooth espresso with silky steamed milk", "emoji": "☕", "popular": False, "tags": ["latte", "milk", "smooth"]},
            {"name": "Flat White", "category": "Hot Drinks", "price": 230, "description": "Velvety microfoam over a double ristretto", "emoji": "☕", "popular": False, "tags": ["flat white", "strong", "milk"]},
            {"name": "Americano", "category": "Hot Drinks", "price": 190, "description": "Espresso diluted with hot water — pure and simple", "emoji": "☕", "popular": False, "tags": ["americano", "black", "simple"]},
            {"name": "Hazelnut Latte", "category": "Hot Drinks", "price": 260, "description": "Latte kissed with roasted hazelnut syrup", "emoji": "☕", "popular": True, "tags": ["latte", "hazelnut", "sweet"]},

            # Cold Drinks
            {"name": "Cold Brew", "category": "Cold Drinks", "price": 280, "description": "12-hour steeped cold brew — smooth and bold", "emoji": "🧊", "popular": True, "tags": ["cold brew", "cold", "strong", "black"]},
            {"name": "Iced Caramel Latte", "category": "Cold Drinks", "price": 290, "description": "Espresso, milk and house caramel over ice", "emoji": "🧊", "popular": True, "tags": ["iced", "caramel", "latte", "sweet"]},
            {"name": "Iced Matcha Latte", "category": "Cold Drinks", "price": 300, "description": "Ceremonial matcha whisked with oat milk", "emoji": "🍵", "popular": False, "tags": ["matcha", "iced", "oat milk", "green"]},
            {"name": "Vanilla Frappé", "category": "Cold Drinks", "price": 310, "description": "Blended coffee with vanilla and whipped cream", "emoji": "🥤", "popular": True, "tags": ["frappe", "vanilla", "blended", "sweet"]},
            {"name": "Mango Cold Brew", "category": "Cold Drinks", "price": 320, "description": "Cold brew swirled with fresh mango purée", "emoji": "🧃", "popular": False, "tags": ["cold brew", "mango", "fruity"]},

            # Teas
            {"name": "Masala Chai", "category": "Teas", "price": 160, "description": "Spiced Indian chai brewed with ginger and cardamom", "emoji": "🫖", "popular": True, "tags": ["chai", "masala", "spiced", "hot"]},
            {"name": "Earl Grey", "category": "Teas", "price": 170, "description": "Classic bergamot black tea, served with lemon", "emoji": "🫖", "popular": False, "tags": ["earl grey", "black tea", "bergamot"]},
            {"name": "Mint Green Tea", "category": "Teas", "price": 165, "description": "Refreshing green tea with fresh mint leaves", "emoji": "🍃", "popular": False, "tags": ["green tea", "mint", "refreshing"]},

            # Food
            {"name": "Butter Croissant", "category": "Food", "price": 120, "description": "Flaky, golden croissant baked fresh every morning", "emoji": "🥐", "popular": True, "tags": ["croissant", "pastry", "buttery"]},
            {"name": "Avocado Toast", "category": "Food", "price": 220, "description": "Sourdough with smashed avo, chilli flakes & seeds", "emoji": "🥑", "popular": False, "tags": ["avocado", "toast", "healthy"]},
            {"name": "Blueberry Muffin", "category": "Food", "price": 130, "description": "Moist muffin packed with fresh blueberries", "emoji": "🫐", "popular": True, "tags": ["muffin", "sweet", "blueberry"]},
            {"name": "Grilled Panini", "category": "Food", "price": 240, "description": "Toasted panini with mozzarella and sun-dried tomato", "emoji": "🥪", "popular": False, "tags": ["panini", "savory", "sandwich"]},
            {"name": "Chocolate Brownie", "category": "Food", "price": 150, "description": "Dense, fudgy brownie — dangerously good with coffee", "emoji": "🍫", "popular": True, "tags": ["brownie", "chocolate", "sweet", "dessert"]},
        ]
        menu_col.insert_many(menu_items)
        print("✅ Menu seeded")

seed_menu()

# ─── HELPERS ────────────────────────────────────────────────────────────────

def current_user():
    if "user_id" in session:
        return users_col.find_one({"_id": ObjectId(session["user_id"])})
    return None

def cart_count():
    cart = session.get("cart", [])
    return sum(item["qty"] for item in cart)

app.jinja_env.globals.update(cart_count=cart_count, current_user=current_user)

# ─── ROUTES ─────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    popular = list(menu_col.find({"popular": True}).limit(6))
    for item in popular:
        item["_id"] = str(item["_id"])
    return render_template("home.html", popular=popular)

@app.route("/menu")
def menu():
    category = request.args.get("category", "All")
    search = request.args.get("search", "")
    categories = ["All", "Hot Drinks", "Cold Drinks", "Teas", "Food"]

    query = {}
    if category != "All":
        query["category"] = category
    if search:
        query["$or"] = [
            {"name": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}},
        ]

    items = list(menu_col.find(query))
    for item in items:
        item["_id"] = str(item["_id"])

    return render_template("menu.html", items=items, categories=categories, active_cat=category, search=search)

@app.route("/cart")
def cart():
    cart_items = session.get("cart", [])
    subtotal = sum(i["price"] * i["qty"] for i in cart_items)
    tax = round(subtotal * 0.05, 2)
    total = subtotal + tax
    return render_template("cart.html", cart_items=cart_items, subtotal=subtotal, tax=tax, total=total)

@app.route("/add_to_cart", methods=["POST"])
def add_to_cart():
    data = request.get_json()
    item_id = data.get("item_id")
    item = menu_col.find_one({"_id": ObjectId(item_id)})
    if not item:
        return jsonify({"success": False})

    cart = session.get("cart", [])
    for ci in cart:
        if ci["item_id"] == item_id:
            ci["qty"] += 1
            session["cart"] = cart
            session.modified = True
            return jsonify({"success": True, "cart_count": cart_count()})

    cart.append({
        "item_id": item_id,
        "name": item["name"],
        "price": item["price"],
        "emoji": item["emoji"],
        "qty": 1
    })
    session["cart"] = cart
    session.modified = True
    return jsonify({"success": True, "cart_count": cart_count()})

@app.route("/update_cart", methods=["POST"])
def update_cart():
    data = request.get_json()
    item_id = data.get("item_id")
    action = data.get("action")
    cart = session.get("cart", [])

    for i, ci in enumerate(cart):
        if ci["item_id"] == item_id:
            if action == "increase":
                ci["qty"] += 1
            elif action == "decrease":
                ci["qty"] -= 1
                if ci["qty"] <= 0:
                    cart.pop(i)
            break

    session["cart"] = cart
    session.modified = True
    subtotal = sum(i["price"] * i["qty"] for i in cart)
    tax = round(subtotal * 0.05, 2)
    return jsonify({"success": True, "cart_count": cart_count(), "subtotal": subtotal, "tax": tax, "total": subtotal + tax})

@app.route("/remove_from_cart", methods=["POST"])
def remove_from_cart():
    data = request.get_json()
    item_id = data.get("item_id")
    cart = session.get("cart", [])
    session["cart"] = [ci for ci in cart if ci["item_id"] != item_id]
    session.modified = True
    subtotal = sum(i["price"] * i["qty"] for i in session["cart"])
    tax = round(subtotal * 0.05, 2)
    return jsonify({"success": True, "cart_count": cart_count(), "subtotal": subtotal, "tax": tax, "total": subtotal + tax})

@app.route("/checkout", methods=["POST"])
def checkout():
    if not current_user():
        flash("Please login to place an order.", "warning")
        return redirect(url_for("login"))
    cart_items = session.get("cart", [])
    if not cart_items:
        return redirect(url_for("cart"))

    subtotal = sum(i["price"] * i["qty"] for i in cart_items)
    tax = round(subtotal * 0.05, 2)
    total = subtotal + tax

    order = {
        "user_id": session["user_id"],
        "items": cart_items,
        "subtotal": subtotal,
        "tax": tax,
        "total": total,
        "status": "Confirmed",
        "placed_at": datetime.now()
    }
    orders_col.insert_one(order)
    session["cart"] = []
    session.modified = True
    flash("Order placed successfully! ☕", "success")
    return redirect(url_for("profile"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = users_col.find_one({"email": email})
        if user and check_password_hash(user["password"], password):
            session["user_id"] = str(user["_id"])
            flash("Welcome back! ☕", "success")
            return redirect(url_for("home"))
        flash("Invalid email or password.", "error")
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if users_col.find_one({"email": email}):
            flash("Email already registered.", "error")
            return render_template("signup.html")

        users_col.insert_one({
            "name": name,
            "email": email,
            "password": generate_password_hash(password),
            "joined": datetime.now()
        })
        flash("Account created! Please login.", "success")
        return redirect(url_for("login"))
    return render_template("signup.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out. See you soon! ☕", "info")
    return redirect(url_for("home"))

@app.route("/profile")
def profile():
    user = current_user()
    if not user:
        return redirect(url_for("login"))
    orders = list(orders_col.find({"user_id": session["user_id"]}).sort("placed_at", -1))
    for o in orders:
        o["_id"] = str(o["_id"])
    return render_template("profile.html", user=user, orders=orders)

@app.route("/about")
def about():
    return render_template("about.html")

# ─── CHATBOT API ─────────────────────────────────────────────────────────────

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    response = bot.respond(user_message)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
