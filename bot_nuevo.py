import os
from telegram import (
    Update,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# ================= CONFIG =================
TOKEN = os.getenv("8536641039:AAHo2v0gKhMasGsBp6c60I8Mqnv9iM9Hchk")   # token desde Render
CHANNEL_ID = -1003540201441      # tu canal
# ==========================================


# ---------- /start ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Bot activo y funcionando")


# ---------- /refe y .refe ----------
async def refe(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    # debe ser respuesta
    if not msg.reply_to_message:
        await msg.reply_text("❌ Responde a una FOTO con /refe o .refe")
        return

    replied = msg.reply_to_message

    # debe ser foto
    if not replied.photo:
        await msg.reply_text("❌ Eso no es una foto")
        return

    user = update.effective_user
    username = f"@{user.username}" if user.username else user.full_name

    # texto original de la foto
    photo_text = replied.caption.strip() if replied.caption else "—"

    # plantilla EXACTA
    caption = (
        f"⎾  𝗨𝘀𝗲𝗿 ⌁  {username}\n"
        f"⎿  𝗧𝗲𝘅𝘁 ⌁  {photo_text}\n"
        f"ㅤ  ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙ ˙"
    )

    # botones
    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("EASY", url="https://t.me/+-2yEv5gnV7Q2YTkx"),
            InlineKeyboardButton("KURUMY", url="https://t.me/+p8849I9bfhQyNTJh"),
        ]
    ])

    photo_id = replied.photo[-1].file_id

    await context.bot.send_photo(
        chat_id=CHANNEL_ID,
        photo=photo_id,
        caption=caption,
        reply_markup=keyboard
    )

    await msg.reply_text("✅ Enviado al canal")


# ---------- MAIN ----------
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("refe", refe))
    app.add_handler(MessageHandler(filters.Regex(r"^\.refe"), refe))

    print("🤖 Bot ENCENDIDO")
    app.run_polling()


if __name__ == "__main__":
    main()
