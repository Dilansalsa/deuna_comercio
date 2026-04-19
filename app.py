from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "deuna_comercio_2024"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/cashback-promo", methods=["GET", "POST"])
def cashback_promo():
    if request.method == "POST":
        porcentaje = int(request.form.get("porcentaje", 5))
        session["promo"] = {"porcentaje": porcentaje}
        return redirect(url_for("qr_promo"))
    return render_template("promo.html")

@app.route("/qr-promo")
def qr_promo():
    promo = session.get("promo", {"porcentaje": 5})
    return render_template("qr.html", promo=promo)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
