import os
from flask import Flask, render_template_string, request

# Inicializacia servera
app = Flask(__name__)


#Nastavenie kodu
TAJNY_PIN = "0000"

#2. Vzhlad aplikacie pre mobil (HTML + CSS + JAVASCRIPT)
HTML_STRANKA = """
<!DOCTYPE html>
<html lang="sk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ovládanie PC</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            display: flex; flex-direction: column; align-items: center; justify-content: center;
            height: 100vh; background-color: #121212; color: #ffffff; margin: 0;
        }
        h2 { margin-bottom: 20px; font-weight: 500; }
        input {
            padding: 15px; font-size: 18px; border-radius: 12px; border: 1px solid #333;
            background: #1e1e1e; color: white; margin-bottom: 20px; text-align: center;
            width: 80%; max-width: 280px; outline: none;
        }
        button {
            width: 85%; max-width: 310px; padding: 18px; margin: 8px; font-size: 18px;
            border: none; border-radius: 12px; cursor: pointer; font-weight: bold;
            transition: transform 0.1s;
        }
        button:active { transform: scale(0.97); }
        .sleep { background-color: #2563eb; color: white; }
        .shutdown { background-color: #dc2626; color: white; }
        #status { margin-top: 20px; font-size: 16px; color: #a3a3a3; min-height: 24px; }
    </style>
</head>
<body>
    <h2>💻 Ovládanie PC</h2>
    <input type="password" id="pin" inputmode="numeric" placeholder="Zadaj PIN">
    <button class="sleep" onclick="posliPrikaz('/sleep')">💤 Uspať PC</button>
    <button class="shutdown" onclick="posliPrikaz('/shutdown')">🛑 Vypnúť PC</button>
    <p id="status"></p>

    <script>
        function posliPrikaz(cesta) {
            const zadanyPin = document.getElementById('pin').value;
            const statusText = document.getElementById('status');
            statusText.innerText = "Odosielam...";

            // Odošle skrytú požiadavku (POST) na náš Python server
            fetch(cesta, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ pin: zadanyPin })
            })
            .then(odpoved => odpoved.text())
            .then(sprava => statusText.innerText = sprava)
            .catch(chyba => statusText.innerText = "❌ Chyba spojenia s PC");
        }
    </script>
</body>
</html>
"""

@app.route('/')
def domov():
    return render_template_string(HTML_STRANKA)

# Cesta mobil vola  na konkretnu adresu
@app.route('/sleep', methods=['POST'])
def uspat():
    data = request.get_json()
    if not data or data.get('pin') != TAJNY_PIN:
        return "Nespravny PIN!"

    #Prikaz pre WIndows na okamzite uspanie
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    return "ZZZ PC sa uspava..."

@app.route('/shutdown', methods=['POST'])
def vypnut():
    data = request.get_json()
    if not data or data.get('pin') != TAJNY_PIN:
        return "Nespravny PIN!"

    #prikaz pre windows na vypnutie
    os.system("shutdown /s /t 3")
    return "PC sa vypne o 3 sekundy..."

# Spustenie servera
if __name__ == '__main__':
    #host='0.0.0.0' znamena pocuvaj na vsetkych sietovych kartach a teda aj na wifi
    #port=5000 je cislo portu cez ktore bude mobil komunikovat
    app.run(host='0.0.0.0', port=5000)