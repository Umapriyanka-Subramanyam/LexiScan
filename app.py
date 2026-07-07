from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from nlp_engine import extract_entities

# Serve files from ./frontend under Flask's /static/ by default.
# This lets templates link to the existing `frontend/style.css`.
app = Flask(__name__, static_folder="frontend", static_url_path="/static")
CORS(app)


@app.route("/", methods=["GET"])
def index():
    """Serve the main HTML template"""
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Analyze contract text and extract entities.
    
    Expected JSON body: { "text": "..." }
    Returns: JSON with extracted entities
    """
    try:
        data = request.get_json()
        
        # Validate request
        if not data or "text" not in data:
            return jsonify({"error": "Missing 'text' field in request"}), 400
        
        text = data.get("text", "").strip()
        
        if not text:
            return jsonify({"error": "Text field cannot be empty"}), 400
        
        # Extract entities
        result = extract_entities(text)
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({"error": f"Server error: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
