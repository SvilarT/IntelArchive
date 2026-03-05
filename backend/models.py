from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
from datetime import datetime, timezone
import uuid

class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    name: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    is_active: bool = True

class UserSubscription(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    subscription_type: str  # 'agency', 'topic', 'interest_level'
    value: str  # e.g., 'CIA', 'Cold War', '9.0+'
    notification_method: str = 'email'  # 'email', 'sms', 'both'
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    is_active: bool = True

class DocumentVersion(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    document_id: str
    version_number: int
    changes: List[str]
    changed_fields: List[str]
    previous_content: dict
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    change_type: str  # 'content_update', 'metadata_update', 'rating_change'