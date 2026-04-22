import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters, CallbackQueryHandler

TOKEN = os.getenv('BOT_TOKEN')
CHAT_ID = '8691706370'
DEV_USER = 'https://t.me/ideeven'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton('فحص', callback_data='pending')],
        [InlineKeyboardButton('AUTH', callback_data='pending')],
        [InlineKeyboardButton('1$ CHARGE', callback_data='pending')],
        [InlineKeyboardButton('2$ CHARGE', callback_data='pending')],
        [InlineKeyboardButton('تحدث مع المطور', url=DEV_USER)],
    ]
    await update.message.reply_text('اختر من القائمة:', reply_markup=InlineKeyboardMarkup(keyboard))

async def any_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if str(update.effective_chat.id) == CHAT_ID:
        await start(update, context)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.message.reply_text('البوت لم يجهز بعد')

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler('start', start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, any_message))
app.add_handler(CallbackQueryHandler(button))

app.run_polling()
