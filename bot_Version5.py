import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from solana_utils import calculate_pnl
from config import TELEGRAM_BOT_TOKEN

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Solana PnL Tracker Bot!\n"
        "Use /status <wallet> to see your wallet PnL.\n"
        "Use /set_host <address> to copy trades (stub)."
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.args:
        wallet_address = context.args[0]
        pnl_data = calculate_pnl(wallet_address)
        await update.message.reply_text(f"PnL Data: {pnl_data}")
    else:
        await update.message.reply_text("Usage: /status <wallet_address>")

def main():
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status))
    app.run_polling()

if __name__ == '__main__':
    main()