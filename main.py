import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import google.generativeai as genai

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_KEY = os.environ.get("GEMINI_KEY")

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ازيك يا اسطى! ابعتلي اي سؤال وانا احلهولك بالمصري.")

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        prompt = f"رد بالمصري العامي واشرح ببساطة. السؤال هو: {update.message.text}"
        response = model.generate_content(prompt)
        await update.message.reply_text(response.text[:4000])
    except:
        await update.message.reply_text("فيه مشكلة، جرب تاني بعد شوية.")

app = Application.builder().token(TELEGRAM_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
app.run_polling()
