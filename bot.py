from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔹 Bot Token
TOKEN = "7726419842:AAFC5_a7U5JB3hTjN3YDQkKgFXsmYAaxRT0"

# 🔹 Admin ID
ADMIN_ID = 5427492854

# --- /start command ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hello!\n\nYou can contact us using this bot.\n\nThis bot was made using @LivegramBot"
    )

# --- जब user message भेजे ---
async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id == ADMIN_ID:
        return  # admin के msg forward न हों

    user = update.message.from_user
    msg = f"📩 Message from {user.first_name} ({user.id}):\n{update.message.text}"

    # admin को भेजना
    await context.bot.send_message(chat_id=ADMIN_ID, text=msg)

# --- जब admin reply करे ---
async def admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id != ADMIN_ID:
        return

    if update.message.reply_to_message:
        try:
            text = update.message.reply_to_message.text
            user_id = int(text.split("(")[1].split(")")[0])
            await context.bot.send_message(chat_id=user_id, text=update.message.text)
        except Exception as e:
            await context.bot.send_message(chat_id=ADMIN_ID, text=f"❌ Error: {e}")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND & ~filters.Chat(ADMIN_ID), forward_to_admin))
    app.add_handler(MessageHandler(filters.TEXT & filters.Chat(ADMIN_ID), admin_reply))

    print("🤖 Livegram style bot चल रहा है...")
    app.run_polling()  # <-- सही तरीका

if __name__ == "__main__":
    main()
