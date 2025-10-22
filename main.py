"""
Cerebrium deployment entry point for Instagram Password Reset Telegram Bot
"""
import os
import asyncio
import logging
from telegram_bot import main

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Cerebrium requires a function to be defined
# This will start the bot polling when the app initializes
def run():
    """
    Entry point for Cerebrium - starts the Telegram bot polling
    """
    logger.info("Starting Telegram bot from Cerebrium...")
    main()
    return {"status": "Bot started"}

# Auto-start the bot when module is loaded (for Cerebrium)
if __name__ != "__main__":
    logger.info("Cerebrium environment detected - starting bot automatically...")
    import threading
    bot_thread = threading.Thread(target=main, daemon=False)
    bot_thread.start()
    logger.info("Bot thread started successfully")

# Also support direct execution
if __name__ == "__main__":
    main()
