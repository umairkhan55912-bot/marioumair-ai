from config import BOT_TOKEN as TOKEN, ADMIN_IDS, DB_PATH
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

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
    await update.message.reply_text(
        "📊 AVAILABLE CURRENCY PAIRS\n\n"
        "🌍 NORMAL PAIRS\n"
        "EUR/USD | GBP/USD\nUSD/JPY | USD/CHF\n"
        "AUD/USD | USD/CAD\nNZD/USD | EUR/GBP\n"
        "EUR/JPY | GBP/JPY\nEUR/AUD | GBP/AUD\n"
        "AUD/JPY | CAD/JPY\nCHF/JPY | NZD/JPY\n"
        "EUR/CHF | GBP/CHF\nAUD/CAD | NZD/CAD\n\n"
        "🌙 OTC PAIRS\nEUR/USD OTC\nGBP/USD OTC\n"
        "USD/JPY OTC\nAUD/USD OTC\n\n"
        "⚠️ Live OTC data is not connected yet."
    )

async def timeframes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("15 sec, 30 sec, 1m, 5m, 10m, 15m, 30m")

async def risk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚠️ Use demo first. Avoid Martingale and protect your capital."
    )

async def demo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Please practice on a demo account first.")

def main():
    base_url = os.getenv("WEBHOOK_URL", "").rstrip("/")
    path = os.getenv("WEBHOOK_PATH", "")
    secret = os.getenv("WEBHOOK_SECRET", "")
    port = int(os.getenv("PORT", "10000"))

    if not all([TOKEN, base_url, path, secret]):
        raise RuntimeError("Set BOT_TOKEN, WEBHOOK_URL, WEBHOOK_PATH and WEBHOOK_SECRET.")

    app = ApplicationBuilder().token(TOKEN).build()

    for command, handler in [
        ("start", start), ("help", start), ("signals", signals),
        ("analysis", analysis), ("pairs", pairs),
        ("timeframes", timeframes), ("risk", risk), ("demo", demo)
    ]:
        app.add_handler(CommandHandler(command, handler))

    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=path,
        webhook_url=f"{base_url}/{path}",
        secret_token=secret
    )

if __name__ == "__main__":
    main()
