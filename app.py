from flask import Flask, jsonify
from flask_cors import CORS

# Import Blueprints
from auth import auth_bp  
from prediction import prediction_bp  

app = Flask(__name__)
CORS(app)

# 🔥 REMOVE create_tables() (not needed for MySQL)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix="/api")
app.register_blueprint(prediction_bp, url_prefix="/api")

# Home route
@app.route("/")
def home():
    return jsonify({"message": "Backend running successfully"}), 200

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({"message": "Endpoint not found"}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({"message": "Internal server error"}), 500

# Debug route
@app.route("/api/routes", methods=["GET"])
def list_routes():
    routes = []
    for rule in app.url_map.iter_rules():
        routes.append({
            "endpoint": rule.endpoint,
            "methods": list(rule.methods),
            "path": str(rule)
        })
    return jsonify({"routes": routes}), 200

if __name__ == "__main__":
    print("\n" + "="*50)
    print("🚀 Starting Diabetes Prediction Backend")
    print("="*50)
    print("📝 Available endpoints:")
    print("   POST /api/signup")
    print("   POST /api/login")
    print("   POST /api/predict")
    print("="*50 + "\n")

    app.run(debug=True, host="0.0.0.0", port=5000)