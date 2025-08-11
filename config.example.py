"""
Configuration template for Creative AI Analytics
Copy this file to config.py and update with your settings
"""

import os
from typing import Optional

class Config:
    """Application configuration class"""
    
    # OpenAI Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "your-api-key-here")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o")
    OPENAI_ORG_ID: Optional[str] = os.getenv("OPENAI_ORG_ID", None)
    
    # Application Settings
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    
    # File Upload Settings
    MAX_UPLOAD_SIZE_MB: int = int(os.getenv("MAX_UPLOAD_SIZE_MB", "10"))
    ALLOWED_FILE_TYPES: list = os.getenv("ALLOWED_FILE_TYPES", "csv,json,xlsx,xls").split(",")
    
    # API Settings
    OPENAI_TIMEOUT: int = int(os.getenv("OPENAI_TIMEOUT", "30"))
    MAX_REQUESTS_PER_MINUTE: int = int(os.getenv("MAX_REQUESTS_PER_MINUTE", "60"))
    
    # Streamlit Configuration
    STREAMLIT_SERVER_HEADLESS: bool = os.getenv("STREAMLIT_SERVER_HEADLESS", "true").lower() == "true"
    STREAMLIT_SERVER_PORT: int = int(os.getenv("STREAMLIT_SERVER_PORT", "5000"))
    STREAMLIT_SERVER_ADDRESS: str = os.getenv("STREAMLIT_SERVER_ADDRESS", "0.0.0.0")
    
    # Logging Configuration
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "app.log")
    
    @classmethod
    def validate_config(cls) -> bool:
        """Validate that required configuration is present"""
        if not cls.OPENAI_API_KEY or cls.OPENAI_API_KEY == "your-api-key-here":
            return False
        return True
    
    @classmethod
    def get_openai_config(cls) -> dict:
        """Get OpenAI client configuration"""
        config = {
            "api_key": cls.OPENAI_API_KEY,
            "timeout": cls.OPENAI_TIMEOUT
        }
        
        if cls.OPENAI_ORG_ID:
            config["organization"] = cls.OPENAI_ORG_ID
            
        return config

# Usage example:
# from config import Config
# 
# if not Config.validate_config():
#     raise ValueError("Missing required configuration. Check your .env file.")
#
# openai_client = OpenAI(**Config.get_openai_config())