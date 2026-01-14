from telegram.ext import MessageHandler,ConversationHandler,CommandHandler,Application,filters
from handler import start,get_fio,restart,get_region,get_gender,get_phone,menu
from states import FIO,REGION,GENDER,PHONE,MAIN
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("TOKEN")

def main():
    app = Application.builder().token(TOKEN).build()
    
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start",start)],
        states={
            FIO: [MessageHandler(filters.TEXT & ~filters.COMMAND,get_fio)],
            REGION:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_region)],
            GENDER:[MessageHandler(filters.TEXT & ~filters.COMMAND,get_gender)],
            PHONE:[MessageHandler(filters.CONTACT,get_phone)],
            MAIN:[MessageHandler(filters.TEXT & ~filters.COMMAND,menu)]
        },
        fallbacks=[CommandHandler("restart",restart)]
    )
    app.add_handler(conv_handler)

    print("Bot ishga tushdi")
    app.run_polling()

if __name__ == "__main__":
    main()