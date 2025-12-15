import os
from firebase_admin import credentials, initialize_app, firestore, storage

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------- GEMINI API KEY ----------
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ---------- FIREBASE ----------
cred = credentials.Certificate(
    os.path.join(BASE_DIR, "serviceAccountKey.json")
)

initialize_app(cred, {
    "storageBucket": "eduhub-108cb.appspot.com"
})

db = firestore.client()
bucket = storage.bucket()