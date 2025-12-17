# config.py
import os
from typing import Optional

def get_api_key() -> Optional[str]:
    """
    Retrieves the API key from environment variables.
    
    Returns:
        The API key if found, None otherwise.
        
    Raises:
        ValueError: If API_KEY environment variable is not set.
    """
    api_key = os.getenv("API_KEY")
    if not api_key:
        raise ValueError(
            "API_KEY environment variable is not set. "
            "Please set it using: export API_KEY='your-api-key'"
        )
    return api_key

# Store API key in a variable for application use
API_KEY = get_api_key()

def connect():
    print("Connecting with API key")
