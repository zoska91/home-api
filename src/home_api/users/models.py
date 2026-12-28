from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column

from home_api.db import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    is_admin: Mapped[bool] = mapped_column(default=False)
    is_ai: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    display_name: Mapped[str | None] = mapped_column()
    avatar: Mapped[str | None] = mapped_column()
    email: Mapped[str | None] = mapped_column(unique=True)
    google_id: Mapped[str | None] = mapped_column(unique=True)


class Permission(Base):
    __tablename__ = "permissions"

    code: Mapped[str] = mapped_column(unique=True, primary_key=True)
    description: Mapped[str] = mapped_column()
