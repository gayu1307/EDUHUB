from config import db, bucket

class FirebaseService:

    @staticmethod
    def get_all_notes(subject=None):
        try:
            collection_ref = db.collection("notes")

            if subject:
                query = collection_ref.where("subject", "==", subject)
            else:
                query = collection_ref

            docs = query.stream()

            notes = []
            for doc in docs:
                data = doc.to_dict()
                data["id"] = doc.id
                notes.append(data)

            return notes

        except Exception as e:
            print("Firestore error:", e)
            return []   # 🔴 prevents 500 crash