from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./agentrail.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


class Run(Base):
    __tablename__ = "runs"

    id = Column(Integer, primary_key=True, index=True)
    prompt = Column(Text, nullable=False)
    tool = Column(String, nullable=False)
    model = Column(String, nullable=False)
    actor = Column(String, nullable=False)
    status = Column(String, nullable=False)
    reason = Column(String, nullable=False)
    output = Column(Text, nullable=False)


def init_db():
    Base.metadata.create_all(bind=engine)


def create_run(prompt: str, tool: str, model: str, actor: str, status: str, reason: str, output: str):
    db = SessionLocal()
    try:
        run = Run(
            prompt=prompt,
            tool=tool,
            model=model,
            actor=actor,
            status=status,
            reason=reason,
            output=output,
        )
        db.add(run)
        db.commit()
        db.refresh(run)
        return run
    finally:
        db.close()


def list_runs():
    db = SessionLocal()
    try:
        return db.query(Run).order_by(Run.id.desc()).all()
    finally:
        db.close()


def get_run(run_id: int):
    db = SessionLocal()
    try:
        return db.query(Run).filter(Run.id == run_id).first()
    finally:
        db.close()


def delete_all_runs():
    db = SessionLocal()
    try:
        db.query(Run).delete()
        db.commit()
    finally:
        db.close()























