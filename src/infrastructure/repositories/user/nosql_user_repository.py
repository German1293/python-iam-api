from datetime import datetime, timezone
from bson import ObjectId
from domain.user.user_repository import UserRepository
from domain.user.entity import User
from domain.shared.email import Email
from infrastructure.database.mongodb_client import MongoDBClient

# Filtro para excluir documentos con borrado lógico
NOT_DELETED = {"deleted_at": {"$exists": False}}


class NOSQLUserRepository(UserRepository):
    def __init__(self, mongo_client: MongoDBClient):
        self.fake_db = []
        self.mongo = mongo_client
        self.collection = self.mongo.db["users"]

    def create(self, user: User):
        self.collection.insert_one(user.to_dict())
        return "User created successfully"

    def find_by_id(self, user_id: str) -> User | None:
        try:
            doc = self.collection.find_one({"_id": ObjectId(user_id), **NOT_DELETED})
        except Exception:
            return None
        if not doc:
            return None
        return self._doc_to_user(doc)

    def _doc_to_user(self, doc: dict) -> User:
        return User(
            user_id=str(doc["_id"]),
            name=doc.get("name", ""),
            email=Email(doc.get("email", "")),
            last_name=doc.get("last_name", ""),
            address=doc.get("address", ""),
            zip_code=doc.get("zip_code", ""),
            created_by=doc.get("created_by"),
            created_at=doc.get("created_at"),
            updated_by=doc.get("updated_by"),
            updated_at=doc.get("updated_at"),
        )

    def find_by_email(self, email: str) -> User | None:
        doc = self.collection.find_one({"email": email.lower(), **NOT_DELETED})
        if not doc:
            return None
        return self._doc_to_user(doc)

    def get_user_list(self, filters):
        limit = filters.get("limit", 100)
        offset = filters.get("offset", 0)
        cursor = self.collection.find(NOT_DELETED).skip(offset).limit(limit)
        return [
            {
                "id": str(doc["_id"]) if doc.get("_id") else None,
                "name": doc.get("name", ""),
                "email": doc.get("email", ""),
            }
            for doc in cursor
        ]

    def update(self, user: User):
        """Actualiza el documento buscando por email. No modifica name ni email."""
        self.collection.update_one(
            {"email": user.email.value},
            {
                "$set": {
                    "last_name": user.last_name,
                    "address": user.address,
                    "zip_code": user.zip_code,
                }
            },
        )
        return "User updated successfully"

    def soft_delete(self, email: str):
        """Borrado lógico: marca el documento con deleted_at (UTC)."""
        result = self.collection.update_one(
            {"email": email.lower(), **NOT_DELETED},
            {"$set": {"deleted_at": datetime.now(timezone.utc)}},
        )
        if result.matched_count == 0:
            return None
        return "User deleted successfully"