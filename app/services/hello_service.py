import logging

logger = logging.getLogger(__name__)


class HelloService:
    """Business logic for greeting functionality"""

    @staticmethod
    def generate_greeting(name: str) -> dict:
        """Generate a personalized greeting message"""
        message = f"Hello, {name}!"
        logger.info(f"Generated greeting for: {name}")
        return {"message": message, "timestamp": None}
