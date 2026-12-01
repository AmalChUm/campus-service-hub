from pathlib import Path
import json
import os
from flask import Flask, jsonify, request

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = Path(os.environ.get("SERVICES_FILE", BASE_DIR / "services.json"))


def load_services():
    with DATA_FILE.open(encoding="utf-8") as handle:
        return json.load(handle)


app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/services")
def services():
     # Load all service records from the JSON file
    records = load_services()

    #  Get query parameters, if any, to filter the records
    category = request.args.get("category")
    search = request.args.get("search")
    sort = request.args.get("sort") 

    

    # filter services by category
    if category:
        records = [r for r in records if r["category"].lower() == category.lower()]
   
   # Search services by ID or name
    if search:
        query = search.lower()
        records = [r for r in records if query in r["id"].lower() or query in r["name"].lower()]
    
    # Define supported sorting fields and directions
    allowed_sort_options = ( "name", "-name")
    # Apply sorting only when a sort parameter is provided
    if sort:
        # Reject unsupported sorting options
        if sort not in allowed_sort_options:
            return jsonify({"error": "Invalid sort parameter"}), 400

       # Remove the "-" sign to identify the field being sorted
        sort_field = sort.lstrip("-")
         # Check if sorting should be in descending order (Z to A)
        descending_order = sort.startswith("-")

        # Sort the records alphabetically without considering letter case
         # Use sorted() to create a new list without modifying the original data
        records = sorted(
            records,
            key=lambda service: str(service.get(sort_field, "")).casefold(),
            reverse=descending_order
        )
    return jsonify(records)


@app.get("/services/<service_id>")
def service_by_id(service_id):
    record = next((r for r in load_services() if r["id"] == service_id), None)
    if record is None:
        return jsonify({"error": "service not found", "id": service_id}), 404
    return jsonify(record)


@app.get("/services/count")
def service_count():
    return jsonify({"count": len(load_services())})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
