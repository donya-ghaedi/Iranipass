from sqlalchemy import ForeignKey, Unicode
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base_model import BaseModel
from app.core.enums import OtpPurpose
from datetime import datetime
