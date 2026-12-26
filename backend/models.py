
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    DateTime,
    JSON,
    Text
)

from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from backend.database import Base


# ---------------- USER MODEL ----------------

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    password_hash = Column(String(255), nullable=False)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    screening_sessions = relationship(
        "ScreeningSession",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    activity_logs = relationship(
        "ActivityLog",
        back_populates="user",
        cascade="all, delete-orphan"
    )


# ---------------- SCREENING SESSION MODEL ----------------

class ScreeningSession(Base):

    __tablename__ = "screening_sessions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    job_title = Column(String(150), nullable=False)

    total_resumes = Column(Integer, nullable=False)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    user = relationship(
        "User",
        back_populates="screening_sessions"
    )

    candidate_results = relationship(
        "CandidateResult",
        back_populates="screening_session",
        cascade="all, delete-orphan"
    )


# ---------------- CANDIDATE RESULT MODEL ----------------

class CandidateResult(Base):

    __tablename__ = "candidate_results"

    id = Column(Integer, primary_key=True, index=True)

    session_id = Column(
        Integer,
        ForeignKey("screening_sessions.id"),
        nullable=False
    )

    candidate_name = Column(String(150), nullable=False)

    match_score = Column(Float, nullable=False)

    matched_skills = Column(JSON, nullable=True)

    missing_skills = Column(JSON, nullable=True)

    candidate_rank = Column(Integer, nullable=False)

    screening_session = relationship(
        "ScreeningSession",
        back_populates="candidate_results"
    )


# ---------------- ACTIVITY LOG MODEL ----------------

class ActivityLog(Base):

    __tablename__ = "activity_logs"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    activity = Column(String(100), nullable=False)

    description = Column(Text, nullable=True)

    timestamp = Column(
        DateTime,
        server_default=func.now()
    )

    user = relationship(
        "User",
        back_populates="activity_logs"
    )
