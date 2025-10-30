from flask import Flask, render_template, abort
from pathlib import Path

app = Flask(__name__, template_folder="templates")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/onayno")
def onayno():
    return render_template("onayno.html")

@app.route("/arac-takip")
def arac_takip():
    return render_template("aractakip.html")

@app.route("/lastik-takip")
def lastik_takip():
    return render_template("lastiktakip.html")

@app.route("/arac-satis")
def arac_satis():
    return render_template("aracsatis.html")

@app.route("/arac-teslim")
def arac_teslim():
    return render_template("aracteslim.html")

@app.route("/ikame")
def ikame():
    return render_template("ikame.html")
@app.route("/sayfa/<ad>")
def sayfa(ad):
    fname = f"{ad}.html"
    p = Path(app.template_folder or "templates") / fname
    if p.exists():
        return render_template(fname)
    abort(404)
@app.errorhandler(404)
def not_found(e):
    try:
        return render_template("404.html"), 404
    except Exception:
        return "404 | Sayfa bulunamadı", 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
