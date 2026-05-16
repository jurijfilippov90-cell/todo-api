
import uuid
from flask import Flask, request, jsonify

# Flask-App erstellen
app = Flask(__name__)

# Speicher für Todo-Listen
todo_lists = []

# Speicher für Todo-Einträge
todo_entries = []

# Test-Route: Prüft, ob der Server läuft
@app.route('/')
def index():
    return "Server läuft"

# Flask-Server starten
if __name__ == '__main__':
    app.run(debug=True)
