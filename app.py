import os
import json
from flask import Flask, render_template, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "supersecretkey"   # Needed for sessions

# Load products once from JSON
def load_products():
    json_path = os.path.join(app.root_path, "data.json")
    with open(json_path, "r", encoding="utf-8-sig") as f:
        data = json.load(f)
    return data["data"]

# Redirect root to marketing page
@app.route("/")
def home():
    return redirect(url_for("marketing"))

# Marketing page now also receives the session’s selected product
@app.route("/marketing")
def marketing():
    products = load_products()
    selected = session.get("selected_product")
    # Passing products in a "data" key and the selected product.
    return render_template("marketing.html", data={'data': products}, selected=selected)

@app.route("/select/<item_code>")
def select_product(item_code):
    """Store selected product in session"""
    products = load_products()
    selected = next((p for p in products if p.get("item_code") == item_code), None)

    if selected:
        session["selected_product"] = selected

    return redirect(url_for("show_selected"))

@app.route("/selected")
def show_selected():
    """Show the selected product from session"""
    product = session.get("selected_product")
    return render_template("selected.html", product=product)

if __name__ == "__main__":
    app.run(debug=True)
