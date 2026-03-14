# config/config.py

import os
from typing import Any, Dict, Optional

class Config:
    """Base configuration class."""
    DEBUG: bool
    TESTING: bool
    SECRET_KEY: str
    SQLALCHEMY_DATABASE_URI: str
    SQLALCHEMY_TRACK_MODIFICATIONS: bool
    JWT_SECRET_KEY: str
    MAIL_SERVER: str
    MAIL_PORT: int
    MAIL_USE_TLS: bool
    MAIL_USERNAME: str
    MAIL_PASSWORD: str

    def __init__(self):
        # Set default values
        self.DEBUG = False
        self.TESTING = False
        self.SECRET_KEY = 'your_secret_key'
        self.SQLALCHEMY_DATABASE_URI = 'sqlite:///your_database.db'
        self.SQLALCHEMY_TRACK_MODIFICATIONS = False
        self.JWT_SECRET_KEY = 'your_jwt_secret_key'
        self.MAIL_SERVER = 'smtp.example.com'
        self.MAIL_PORT = 587
        self.MAIL_USE_TLS = True
        self.MAIL_USERNAME = 'your_email@example.com'
        self.MAIL_PASSWORD = 'your_email_password'
    
    def from_object(self, obj: str):
        """Load configuration from an object."""
        for attr in dir(obj):
            if attr.isupper():
                setattr(self, attr, getattr(obj, attr))

class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True

class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///test_database.db'

class ProductionConfig(Config):
    """Production configuration."""
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///production_database.db')

def get_config(environment: str = 'development') -> Config:
    """Get configuration based on the environment."""
    config_dict = {
        'development': DevelopmentConfig,
        'testing': TestingConfig,
        'production': ProductionConfig
    }
    config_class = config_dict.get(environment, DevelopmentConfig)
    config = config_class()
    config.from_object(config_class)
    return config