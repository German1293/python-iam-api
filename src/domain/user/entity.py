from datetime import datetime
from typing import Optional

from domain.shared.email import Email


class User:
    def __init__(
        self,
        user_id: str,
        name: str,
        email: Email,
        last_name: str,
        address: str,
        zip_code: int,
        created_by: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_by: Optional[str] = None,
        updated_at: Optional[datetime] = None,
    ):
        if not name:
            raise ValueError("Name cannot be empty")

        self.user_id = user_id
        self.name = name
        self.email = email
        self.last_name = last_name
        self.address = address
        self.zip_code = zip_code
        self.created_by = created_by
        self.created_at = created_at
        self.updated_by = updated_by
        self.updated_at = updated_at

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email.value,
            "last_name": self.last_name,
            "address": self.address,
            "zip_code": self.zip_code,
            "created_by": self.created_by,
            "created_at": self.created_at,
            "updated_by": self.updated_by,
            "updated_at": self.updated_at,
        }
