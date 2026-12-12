
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Welcome to MARIOUMAIR AI!\n\n"
        "Your Smart Trading Assistant.\n\n"
        "/signals - Trading signals status\n"
        "/analysis - Market analysis\n"
        "/pairs - Available pairs\n"
        "/timeframes - Available timeframes\n"
        "/risk - Risk management\n"
        "/demo - Demo information\n"
        "/help - Help"
    )

async def signals(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 Live market data is not connected yet. "
        "No unverified signals will be provided."
    )

async def analysis(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📈 Market analysis is being configured.")

async def pairs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Verified market pairs will be added soon.")

async def timeframes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("15 sec, 30 sec, 1m, 5m, 10m, 15m, 30m")

async def risk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚠️ Use demo first. Avoid Martingale and protect your capital."
    )

async def demo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Please practice on a demo account first.")

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is missing")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", start))
    app.add_handler(CommandHandler("signals", signals))
    app.add_handler(CommandHandler("analysis", analysis))
    app.add_handler(CommandHandler("pairs", pairs))
    app.add_handler(CommandHandler("timeframes", timeframes))
    app.add_handler(CommandHandler("risk", risk))
    app.add_handler(CommandHandler("demo", demo))

    app.run_polling()

if __name__ == "__main__":
    main()
