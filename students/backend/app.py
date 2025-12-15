from dotenv import load_dotenv
load_dotenv()

from flask import Flask, jsonify
from flask_cors import CORS

from routes.upload_routes import upload_bp
from routes.ai_routes import ai_bp
from routes.hub_routes import hub_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(upload_bp, url_prefix="/api/upload")
app.register_blueprint(ai_bp, url_prefix="/api/ai")
app.register_blueprint(hub_bp, url_prefix="/api/hub")

@app.route("/")
def home():
    return jsonify({"message": "API is running"}), 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)