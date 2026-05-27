"""Authentication service."""

from typing import Optional
from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.models.db import User
from app.models.schemas.user import UserRegister, UserLogin
from app.core.security import (
    verify_password,
    get_password_hash,
    create_access_token,
    create_refresh_token,
)


class AuthService:
    """Service for handling authentication operations."""

    @staticmethod
    def register_user(
        db: Session,
        user_data: UserRegister
    ) -> User:
        """Register a new user."""
        # Check if user exists
        if db.query(User).filter(User.email == user_data.email).first():
            raise ValueError("Email already registered")
        
        if db.query(User).filter(User.username == user_data.username).first():
            raise ValueError("Username already taken")

        # Create new user
        user = User(
            email=user_data.email,
            username=user_data.username,
            full_name=user_data.full_name,
            hashed_password=get_password_hash(user_data.password)
        )

        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def authenticate_user(
        db: Session,
        email: str,
        password: str
    ) -> Optional[User]:
        """Authenticate user with email and password."""
        user = db.query(User).filter(User.email == email).first()
        
        if not user or not verify_password(password, user.hashed_password):
            return None

        # Update last login
        user.last_login = datetime.utcnow()
        db.commit()
        
        return user

    @staticmethod
    def get_user_by_id(db: Session, user_id: str) -> Optional[User]:
        """Get user by ID."""
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        """Get user by email."""
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def get_user_by_username(db: Session, username: str) -> Optional[User]:
        """Get user by username."""
        return db.query(User).filter(User.username == username).first()

    @staticmethod
    def change_password(
        db: Session,
        user: User,
        old_password: str,
        new_password: str
    ) -> bool:
        """Change user password."""
        if not verify_password(old_password, user.hashed_password):
            raise ValueError("Incorrect password")

        user.hashed_password = get_password_hash(new_password)
        db.commit()
        return True

    @staticmethod
    def verify_google_id(db: Session, google_id: str) -> Optional[User]:
        """Get user by Google ID."""
        return db.query(User).filter(User.google_id == google_id).first()

    @staticmethod
    def create_or_update_google_user(
        db: Session,
        google_id: str,
        email: str,
        full_name: str,
        profile_picture_url: Optional[str] = None
    ) -> User:
        """Create or update user from Google OAuth."""
        user = db.query(User).filter(User.google_id == google_id).first()

        if user:
            # Update existing user
            user.last_login = datetime.utcnow()
        else:
            # Check if email exists
            existing_user = db.query(User).filter(User.email == email).first()
            if existing_user:
                existing_user.google_id = google_id
                existing_user.last_login = datetime.utcnow()
                db.commit()
                db.refresh(existing_user)
                return existing_user

            # Create new user
            user = User(
                email=email,
                username=email.split("@")[0],
                full_name=full_name,
                google_id=google_id,
                profile_picture_url=profile_picture_url,
                hashed_password=get_password_hash(""),  # No password for OAuth users
                is_verified=True
            )

        db.add(user)
        db.commit()
        db.refresh(user)
        return user
