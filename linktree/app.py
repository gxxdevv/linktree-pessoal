import json
from pathlib import Path
from threading import Lock

from flask import Flask, render_template, redirect, abort

app = Flask(__name__)
ARQUIVO = Path(__file__).parent / "cliques.json"
trava = Lock()

LINKS = {
    "github": "https://github.com/gxxdevv",
    "instagram": "https://instagram.com/guxtav09._",
    "tiktok": "https://tiktok.com/@gtx09._",
    "lockedin": "https://open.spotify.com/playlist/4X4qAqK9QJbhjiszclZFJ7",
    "rap": "https://open.spotify.com/playlist/771IctsJfF0FLfD264SCN9",
}


def ler_cliques():
    if not ARQUIVO.exists():
        return {}
    return json.loads(ARQUIVO.read_text(encoding="utf-8"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ir/<nome>")
def ir(nome):
    if nome not in LINKS:
        abort(404)

    with trava:
        cliques = ler_cliques()
        cliques[nome] = cliques.get(nome, 0) + 1
        ARQUIVO.write_text(json.dumps(cliques), encoding="utf-8")

    return redirect(LINKS[nome])


@app.route("/stats")
def stats():
    return ler_cliques()


if __name__ == "__main__":
    app.run()
