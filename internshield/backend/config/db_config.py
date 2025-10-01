import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models.company import Base

# Database configuration
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///internshield.db')

# Create database engine
engine = create_engine(DATABASE_URL, echo=True)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Initialize database tables"""
    try:
        Base.metadata.create_all(bind=engine)
        print("Database tables created successfully")
    except Exception as e:
        print(f"Error creating database tables: {e}")

def get_db_session():
    """Get database session"""
    session = SessionLocal()
    try:
        return session
    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()

def close_db_connection():
    """Close database connection"""
    engine.dispose()

# Database connection settings for different environments
DATABASE_CONFIGS = {
    'development': {
        'url': 'sqlite:///internshield_dev.db',
        'echo': True
    },
    'testing': {
        'url': 'sqlite:///internshield_test.db',
        'echo': False
    },
    'production': {
        'url': os.getenv('DATABASE_URL', 'sqlite:///internshield_prod.db'),
        'echo': False
    }
}

def get_database_config(environment='development'):
    """Get database configuration for specific environment"""
    return DATABASE_CONFIGS.get(environment, DATABASE_CONFIGS['development'])