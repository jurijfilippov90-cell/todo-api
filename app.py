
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




# Löscht eine komplette Todo-Liste mit allen Einträgen
@app.route('/todo-list/<list_id>', methods=['DELETE'])
def delete_todo_list(list_id):
    # Passende Todo-Liste suchen
    todo_list = next((liste for liste in todo_lists if liste["id"] == list_id), None)

    # Wenn keine Liste gefunden wurde: Fehler zurückgeben
    if todo_list is None:
        return jsonify({"message": "Fehlerhafte ID"}), 404

    # Todo-Liste löschen
    todo_lists.remove(todo_list)

    # Alle Einträge dieser Liste löschen
    todo_entries[:] = [entry for entry in todo_entries if entry["list_id"] != list_id]

    # Erfolgsmeldung zurückgeben
    return jsonify({"message": "Todo-Liste gelöscht"}), 204




# Fügt einen neuen Eintrag zu einer bestehenden Todo-Liste hinzu
@app.route('/todo-list/<list_id>', methods=['POST'])
def create_todo_entry(list_id):
    # Passende Todo-Liste suchen
    todo_list = next((liste for liste in todo_lists if liste["id"] == list_id), None)

    # Wenn keine Liste gefunden wurde: Fehler zurückgeben
    if todo_list is None:
        return jsonify({"message": "Fehlerhafte ID"}), 404

    # JSON-Daten aus dem Request lesen
    data = request.get_json()

    # Prüft, ob JSON-Daten vorhanden sind und ein Name übergeben wurde
    if not data or 'name' not in data:
        return jsonify({"message": "Fehlerhafte Daten"}), 406

    # Neuen Todo-Eintrag mit UUID erstellen
    new_entry = {
        "id": str(uuid.uuid4()),
        "name": data["name"],
        "description": data.get("description", ""),
        "list_id": list_id
    }

    # Neuen Eintrag im Speicher ablegen
    todo_entries.append(new_entry)

    # Neuen Eintrag zurückgeben
    return jsonify(new_entry), 201





# Aktualisiert einen bestehenden Todo-Eintrag
@app.route('/entry/<entry_id>', methods=['PATCH'])
def update_todo_entry(entry_id):
    # Passenden Eintrag suchen
    entry = next((eintrag for eintrag in todo_entries if eintrag["id"] == entry_id), None)

    # Wenn kein Eintrag gefunden wurde: Fehler zurückgeben
    if entry is None:
        return jsonify({"message": "Fehlerhafte ID"}), 404

    # JSON-Daten aus dem Request lesen
    data = request.get_json()

    # Prüft, ob JSON-Daten vorhanden sind
    if not data:
        return jsonify({"message": "Fehlerhafte Daten"}), 406

    # Nur vorhandene Felder aktualisieren
    if "name" in data:
        entry["name"] = data["name"]

    if "description" in data:
        entry["description"] = data["description"]

    # Aktualisierten Eintrag zurückgeben
    return jsonify(entry), 200





# Löscht einen einzelnen Todo-Eintrag
@app.route('/entry/<entry_id>', methods=['DELETE'])
def delete_todo_entry(entry_id):
    # Passenden Eintrag suchen
    entry = next((eintrag for eintrag in todo_entries if eintrag["id"] == entry_id), None)

    # Wenn kein Eintrag gefunden wurde: Fehler zurückgeben
    if entry is None:
        return jsonify({"message": "Fehlerhafte ID"}), 404

    # Eintrag aus dem Speicher löschen
    todo_entries.remove(entry)

    # Erfolgsmeldung zurückgeben
    return jsonify({"message": "Todo-Eintrag gelöscht"}), 204





# Flask-Server starten
if __name__ == '__main__':
    app.run(debug=True)
