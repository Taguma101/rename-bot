import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def rename_file(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if update.message.document:

        file_id = update.message.document.file_id
        old_name = update.message.document.file_name

        # CHANGE RENAME FORMAT HERE
        new_name = "Renamed_" + old_name

        await update.message.reply_document(
            document=file_id,
            filename=new_name
        )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.Document.ALL, rename_file))

app.run_polling()