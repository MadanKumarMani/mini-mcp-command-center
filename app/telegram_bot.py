from app.command_parser import parse_command
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)


# Handles the /start command
async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "Welcome to Mini MCP Command Center!"
    )


# Handles normal text messages

async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    message = update.message.text

    print("Received message:", message)

    parsed_command = parse_command(message)

    print("Parsed command:", parsed_command)

    if parsed_command["intent"] == "unknown":

        response = "Sorry, I couldn't understand that command."

    else:

        response = (
            f"Intent identified: {parsed_command['intent']}"
        )

    await update.message.reply_text(response)



# Starts the Telegram bot
def run_bot(token):

    app = Application.builder().token(token).build()

    # Register command handler
    app.add_handler(
        CommandHandler("start", start)
    )

    # Register text message handler
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    print("Telegram bot is running...")

    app.run_polling()


if __name__ == "__main__":
    import os
    from dotenv import load_dotenv

    load_dotenv()

    token = os.getenv("TELEGRAM_BOT_TOKEN")

    if not token:
        raise ValueError("Telegram bot token not found in .env")

    run_bot(token)
