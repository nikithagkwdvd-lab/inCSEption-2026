from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from logic import SchemeMatcher

app = Flask(__name__)
CORS(app)

matcher = SchemeMatcher()

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        user_profile = request.json
        if user_profile is None:
            return jsonify({"error": "Invalid input"}), 400

        if not str(user_profile.get("name", "")).strip():
            return jsonify({"error": "Please enter your Full Name to proceed."}), 400
            
        aadhaar = user_profile.get("aadhaar", "")
        if not aadhaar:
            return jsonify({"error": "Aadhaar Number is mandatory for verification."}), 400
        if len(str(aadhaar)) != 12 or not str(aadhaar).isdigit():
            return jsonify({"error": "Invalid Aadhaar! Please enter a 12-digit numeric Aadhaar number."}), 400
            
        age = user_profile.get("age")
        if age is None or str(age) == "" or int(age) == 0:
            return jsonify({"error": "Please provide your Age for scheme eligibility matching."}), 400
            
        income = user_profile.get("income")
        if income is None or str(income) == "":
            return jsonify({"error": "Income field is missing"}), 400
            
        if not user_profile.get("category", ""):
            return jsonify({"error": "Please select your Category (General/SC/ST/OBC/EWS)."}), 400
        
        result = matcher.analyze(user_profile)
        
        has_subsidy = any(m.get("type", "") == "Subsidy" for m in result.get("matches", []))
        if len(result.get("matches", [])) > 0 and has_subsidy:
            result["eligibility"] = "Eligible"
            result["message"] = ""
        else:
            result["eligibility"] = "Not Eligible"
            result["message"] = "Income exceeds the maximum threshold for available social welfare programs."
        
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
