from sqlalchemy import (
    Column,
    Integer,
    ForeignKey,
    DateTime,
    Text,
    String,
)

from sqlalchemy.sql import func

from app.database import Base

class AnalysisSession(Base):
    __tablename__ = "analysis_sessions"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True,
    )

    resume_json = Column(Text, nullable=True)

    jd_json = Column(Text, nullable=True)

    comparison_json = Column(Text, nullable=True)

    ats_before = Column(Integer, nullable=True)

    ats_after = Column(Integer, nullable=True)

    optimized_resume_json = Column(
        Text,
        nullable=True,
    )

    industry = Column(
        String,
        nullable=True,
    )

    sub_industry = Column(
        String,
        nullable=True,
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )