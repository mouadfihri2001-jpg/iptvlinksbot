from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

URLS = [
    "http://bob33.xyz:80",
    "http://phi.nexon-cdn.vip:80",
    "http://Kappa.cloudf-nexon.xyz:80",
    "http://zeta.proxy-pass.xyz:80"
]

async def generate_links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if "/" in text:
        parts = text.split("/")
        user = parts[0].strip()
        passwd = parts[1].strip()
        msg = f"✅ Nom : Laplustv\n👤 Username: {user}\n🔑 Password: {passwd}\n\n"
        for i, url in enumerate(URLS, 1):
            msg += f"🔗 URL {i}: {url}\n"
        msg += "\n📺 M3U:\n"
        for i, url in enumerate(URLS, 1):
            msg += f"Lien {i}:\n{url}/get.php?username={user}&password={passwd}&type=m3u_plus&output=mpegts\n\n"
        await update.message.reply_text(msg)
    else:
        await update.message.reply_text("Format: username/password")

app = ApplicationBuilder().token("8422340474:AAGDgyJodTyKEi4AnV8_Q8_qli4ungsICuE").build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, generate_links))
app.run_polling()
