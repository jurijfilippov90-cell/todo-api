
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


# Liefert alle Einträge einer bestimmten Todo-Liste zurück
@app.route('/todo-list/<list_id>', methods=['GET'])
def get_list_entries(list_id):
    return jsonify([entry for entry in todo_entries if entry['list_id'] == list_id]), 200


# Erstellt eine neue Todo-Liste
@app.route('/todo-list', methods=['POST'])
def create_todo_list():
    data = request.get_json()

    # Prüft, ob JSON-Daten vorhanden sind und ein Name übergeben wurde
    if not data or 'name' not in data:
        return jsonify({"message": "Fehlerhafte Daten"}), 406

    # Neue Todo-Liste mit UUID erstellen
    new_list = {
        "id": str(uuid.uuid4()),
        "name": data["name"]
    }

    # Neue Liste im Speicher ablegen
    todo_lists.append(new_list)

    # Neue Liste zurückgeben
    return jsonify(new_list), 201


# Flask-Server starten
if __name__ == '__main__':
    app.run(debug=True)
