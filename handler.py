from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup,ReplyKeyboardMarkup,KeyboardButton
from telegram.ext import ContextTypes
from states import FIO, REGION,GENDER,PHONE,MAIN

async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()

    await update.message.reply_text("Salom.Ismingiz,Familyangiz va otangizni ismini kiriting")
    return FIO

async def get_fio(update:Update,context:ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    parts = text.split()

    if len(parts) < 3:
        await update.message.reply_text("Iltimos,Familya,Ism va ota oangizni ismini to'liq kiriting")
        return FIO
    
    context.user_data["fio"] = text

    regions = [
        "Toshkent","Andijon","Buxoro","Farg'ona","Jizzax","Xorazim","Namangan","Navoiy","Qashqadaryo","Samarqand",
        "Sirdaryo","Surxandaryo"
    ]

    keyboard = [[r] for r in regions]
    await update.message.reply_text("Hududingizni tanlang",reply_markup=ReplyKeyboardMarkup(keyboard,resize_keyboard=True,one_time_keyboard=True))

    return REGION

async def restart(update:Update,context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Qayta boshlash uchun: /start\nni bosing")

async def get_region(update:Update,context:ContextTypes.DEFAULT_TYPE):
    context.user_data["region"] = update.message.text

    gen = [["Ayol","Erkak"]]

    await update.message.reply_text("Geningizni tanlang",reply_markup=ReplyKeyboardMarkup(gen,resize_keyboard=True))
    return GENDER

async def get_gender(update:Update,context:ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text not in ["Ayol","Erkak"]:
        await update.message.reply_text("Tugmalardan foydalaning!")
        return GENDER

    context.user_data["gender"] = text

    keyboard = [[
        KeyboardButton("Telefon raqam yuborish",request_contact=True)
    ]]

    await update.message.reply_text("Telefon raqamingizni yuboring", reply_markup=ReplyKeyboardMarkup(keyboard,resize_keyboard=True,one_time_keyboard=True))
    return PHONE

async def get_phone(update:Update,context:ContextTypes.DEFAULT_TYPE):
    contact = update.message.contact
    context.user_data["phone"] = contact.phone_number

    menu = [["Kitob hisoboti"],
            ["Admin bilan bog'lanish"]
    ]

    await update.message.reply_text("Siz Ro'yxatdan o'tdingiz",reply_markup=ReplyKeyboardMarkup(menu,resize_keyboard=True))
    return MAIN

async def menu(update:Update,context:ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "Kitob hisoboti":
        await update.message.reply_text("BU kitob hisoboti bo'limi")

    elif text == "Admin bilan bog'lanish":
        await update.message.reply_text("Admin siz bilan tez orada bog'lanadi")

    else:
        await update.message.reply_text("Iltimos tugmalardan foydalaning!")
    return MAIN
