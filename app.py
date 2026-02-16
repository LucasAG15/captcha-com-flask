from flask import Flask, render_template, request, session, redirect, url_for, send_file
from captcha import gerar_texto, gerar_captcha
from io import BytesIO

app = Flask(__name__)
app.secret_key = "segredo"


@app.route("/", methods=["GET", "POST"])
def index():
    mensagem = ""   # ← IMPORTANTE

    if request.method == "POST":
        digitado = request.form.get("captcha")
        if digitado == session.get("captcha_texto"):
            mensagem = " CAPTCHA correto!"
        else:
            mensagem = " CAPTCHA incorreto!"

    texto = gerar_texto()
    session["captcha_texto"] = texto

    return render_template("index.html", mensagem=mensagem)


@app.route("/captcha")
def captcha():
    texto = session.get("captcha_texto")
    imagem = gerar_captcha(texto)

    buffer = BytesIO()
    imagem.save(buffer, format="PNG")
    buffer.seek(0)

    return send_file(buffer, mimetype="image/png")


if __name__ == "__main__":
    app.run(debug=True)
