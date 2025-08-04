from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/portfolio")
def portfolio():
    return render_template("portfolio.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        # Save to file, send email, or log it — for now, just print
        print(f"[📨 New Message] From {name} ({email}): {message}")

        return render_template("contact.html", success=True)

    return render_template("contact.html", success=False)

if __name__ == "__main__":
    app.run(debug=True)

