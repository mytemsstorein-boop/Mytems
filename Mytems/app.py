from flask import Flask, render_template, request, redirect, url_for, session
from flask_dance.contrib.google import make_google_blueprint, google
import os

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Optional: Google login setup (you can remove this if not using)
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'
google_bp = make_google_blueprint(
    client_id="your_client_id",
    client_secret="your_client_secret",
    redirect_to="home"
)
app.register_blueprint(google_bp, url_prefix="/login")

# Core Routes
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/cart")
def cart():
    return render_template("cart.html")

@app.route("/wishlist")
def wishlist():
    return render_template("wishlist.html")

@app.route("/orders")
def orders():
    return render_template("orders.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

@app.route("/product")
def product():
    return render_template("product.html")

@app.route("/pay")
def pay():
    return render_template("pay.html")

@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)
