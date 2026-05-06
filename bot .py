from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = 8680295785:AAGXGqxVIpYz3nU1Sa87s3561sAzvHtNARs

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🔥 Welcome to 5% Brothers Ludo Group 🔥")

# New member welcome
async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.new_chat_members:
        for member in update.message.new_chat_members:
            await update.message.reply_text(
                f"Welcome {member.first_name} bhai 🎉\nGame ke liye ready ho jao 🔥"
            )

# Auto reply
async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if text in ["hi", "hello", "hii"]:
        await update.message.reply_text("Hello bhai 🙂 Welcome!")

    elif "pay" in text or "qr" in text:
        await update.message.reply_text(
            "💰 Payment QR:
      https://t.me/cwwsDUksqTAwOWQ1  )

    elif "join" in text:
        await update.message.reply_text("Group join ke liye admin se contact kare 👍")

# Rules command
async def rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📜 Rules:\n1. Respect sabka\n2. No spam\n3. Fair play only"
    )

# Spam filter (SAFE VERSION)
async def spam_filter(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if "http" in text or "https" in text:
        await update.message.delete()
        await update.message.reply_text("⚠️ Links allowed nahi hain!")

# MAIN APP
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("rules", rules))
app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))

# SAFE single handler for messages
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, spam_filter))

print("Bot is running...")
app.run_polling()