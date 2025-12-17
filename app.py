from flask import Flask, request, render_template_string, redirect
import requests
import os

app = Flask(__name__)

# 👉 Discord Webhook (als ENV empfohlen!)
DISCORD_WEBHOOK_URL = os.getenv(
    "DISCORD_WEBHOOK_URL",
    "https://discord.com/api/webhooks/DEIN_WEBHOOK"
)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<title>Verification</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&display=swap');

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    height: 100vh;
    font-family: 'Orbitron', sans-serif;
    background: radial-gradient(circle at top, #1b004b, #050010 70%);
    overflow: hidden;
    color: white;
}

/* GLOW BACKGROUND */
.glow {
    position: absolute;
    width: 600px;
    height: 600px;
    background: radial-gradient(circle, rgba(140,0,255,0.35), transparent 70%);
    animation: float 8s infinite alternate;
}

.glow.two {
    left: 60%;
    top: 40%;
    animation-duration: 10s;
}

@keyframes float {
    from { transform: translateY(0px); }
    to { transform: translateY(-60px); }
}

.container {
    position: relative;
    z-index: 10;
    height: 100%;
    display: flex;
    justify-content: center;
    align-items: center;
}

.card {
    background: rgba(10, 10, 30, 0.85);
    border-radius: 20px;
    padding: 40px;
    width: 420px;
    text-align: center;
    box-shadow: 0 0 40px rgba(140,0,255,0.6);
}

h1 {
    margin-bottom: 20px;
    font-size: 26px;
    text-shadow: 0 0 10px #a855ff;
}

p {
    font-size: 14px;
    opacity: 0.9;
}

label {
    display: block;
    margin: 25px 0;
    font-size: 13px;
}

input[type="checkbox"] {
    transform: scale(1.3);
    margin-right: 8px;
}

/* GEILER BUTTON */
button {
    margin-top: 15px;
    padding: 14px 35px;
    border: none;
    border-radius: 50px;
    font-size: 15px;
    font-weight: bold;
    cursor: pointer;
    color: white;
    background: linear-gradient(135deg, #8f00ff, #c77dff);
    box-shadow: 0 0 20px #8f00ff;
    transition: all 0.3s ease;
}

button:hover {
    transform: scale(1.08);
    box-shadow: 0 0 35px #c77dff;
}
</style>
</head>

<body>
<div class="glow"></div>
<div class="glow two"></div>

<div class="container">
    <div class="card">
        <h1>🔐 Discord Verification</h1>
        <p>
            Durch die Bestätigung erklärst du dich einverstanden,
            dass deine IP-Adresse zu Sicherheitszwecken erfasst
            und automatisiert verarbeitet wird.
        </p>

        <form method="POST">
            <label>
                <input type="checkbox" name="consent" required>
                Ich stimme der Verarbeitung meiner IP-Adresse zu
            </label>

            <button type="submit">✅ Verify</button>
        </form>
    </div>
</div>
</body>
</html>
"""

@app.route("/callback", methods=["GET", "POST"])
def callback():
    if request.method == "POST":
        if "consent" not in request.form:
            return "Zustimmung erforderlich", 403

        ip = request.headers.get("X-Forwarded-For", request.remote_addr)

        payload = {
            "content": f"✨ **Verification bestätigt**\n🌐 IP: `{ip}`"
        }

        requests.post(DISCORD_WEBHOOK_URL, json=payload)

        return redirect("/success")

    return render_template_string(HTML_PAGE)


@app.route("/success")
def success():
    return "<h2 style='color:white;text-align:center;margin-top:20%'>✅ Erfolgreich verifiziert</h2>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
