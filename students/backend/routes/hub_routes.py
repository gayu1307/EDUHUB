from flask import Blueprint, request, jsonify
from services.firebase_service import FirebaseService

hub_bp = Blueprint("hub", __name__)

@hub_bp.route("/notes", methods=["GET"])
def get_notes():
    subject = request.args.get("subject")

    notes = FirebaseService.get_all_notes(subject)

    return jsonify({
        "success": True,
        "data": notes
    }), 200