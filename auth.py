from flask import Blueprint, request, jsonify
from database import get_db_connection, get_user_column


auth_bp = Blueprint("auth", __name__)


def extract_user_identifier(data):
    return (data.get("username") or data.get("email") or "").strip()

# ==================== SIGNUP ====================
@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    print("Signup Data:", data)   # 🔍 debug

    if not data:
        return jsonify({"error": "No data received"}), 400

    identifier = extract_user_identifier(data)
    password = (data.get("password") or "").strip()

    if not identifier or not password:
        return jsonify({"error": "Username/email and password are required"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        user_field = get_user_column("username" if data.get("username") else "email")

        cursor.execute(f"SELECT * FROM users WHERE {user_field}=%s", (identifier,))
        existing_user = cursor.fetchone()

        if existing_user:
            return jsonify({"error": "User already exists"}), 400

        cursor.execute(
            f"INSERT INTO users ({user_field}, password) VALUES (%s, %s)",
            (identifier, password)
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Signup successful"}), 201

    except Exception as e:
        print("Signup Error:", str(e))
        return jsonify({"error": "Signup failed"}), 500

# ==================== LOGIN ====================
@auth_bp.route("/login", methods=["POST"])
def login():
    """Authenticate user and return token"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({"message": "Invalid JSON data"}), 400

        identifier = extract_user_identifier(data)
        password = (data.get("password") or "").strip()

        if not identifier or not password:
            return jsonify({"message": "Username/email and password are required"}), 400

        conn = get_db_connection()
        cursor = conn.cursor()

        try:
            user_field = get_user_column("username" if data.get("username") else "email")
            cursor.execute(
                f"SELECT id, password FROM users WHERE {user_field} = %s",
                (identifier,)
            )
            user = cursor.fetchone()
            conn.close()

            if user and user[1] == password:  # Simple check (use bcrypt in production)
                return jsonify({
                    "message": "Login successful",
                    "token": f"token_{user[0]}",
                    "user_id": user[0],
                    "username": identifier
                }), 200
            else:
                return jsonify({"message": "Invalid username or password"}), 401

        except Exception as e:
            conn.close()
            return jsonify({"message": f"Database error: {str(e)}"}), 500

    except Exception as e:
        return jsonify({"message": f"Server error: {str(e)}"}), 500