"""
TELEGRAM OB-HAVO BOTI
Aiogram 3.x versiyasi uchun

Muallif: Rasul Israilov 
Maqsad: Telegram orqali ob-havo ma'lumotini olish
"""

import asyncio
import logging
import os                       
from dotenv import load_dotenv  
load_dotenv()                 
from aiogram import Bot, Dispatcher 
from aiogram.filters import Command
from aiogram.types import Message
import requests
from typing import Dict, Any

# Logging sozlash
logging.basicConfig(level=logging.INFO)

# ==============================================
# SOZLAMALAR
# ==============================================

# Bot tokeni - BotFather dan olingan
BOT_TOKEN = os.getenv("BOT_TOKEN")

# OpenWeatherMap API key
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

# API URL
WEATHER_API_URL = "http://api.openweathermap.org/data/2.5/weather"

# ==============================================
# BOT VA DISPATCHER YARATISH
# ==============================================

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==============================================
# YORDAMCHI FUNKSIYALAR
# ==============================================

async def get_weather_data(city: str) -> Dict[str, Any]:
    """
    Shahar nomi bo'yicha ob-havo ma'lumotini olish
    
    Args:
        city (str): Shahar nomi
    
    Returns:
        dict: Ob-havo ma'lumotlari
    """
    try:
        params = {
            'q': city,
            'appid': WEATHER_API_KEY,
            'units': 'metric',  # Celsius uchun
            'lang': 'uz'        # O'zbek tilida
        }
        
        response = requests.get(WEATHER_API_URL, params=params, timeout=5)
        response.raise_for_status()  # Xato bo'lsa exception beradi
        
        return response.json()
    
    except requests.exceptions.RequestException as e:
        logging.error(f"API xatosi: {e}")
        return None


def format_weather_message(data: Dict[str, Any], city: str) -> str:
    """
    Ob-havo ma'lumotini chiroyli formatda tayyorlash
    
    Args:
        data (dict): API dan kelgan ma'lumot
        city (str): Shahar nomi
    
    Returns:
        str: Formatlangan xabar
    """
    if not data:
        return "❌ Ob-havo ma'lumotini olishda xatolik yuz berdi."
    
    # Ma'lumotlarni olish
    temp = round(data['main']['temp'])
    feels_like = round(data['main']['feels_like'])
    description = data['weather'][0]['description'].capitalize()
    humidity = data['main']['humidity']
    wind_speed = round(data['wind']['speed'])
    
    # Emoji tanlash (haroratga qarab)
    if temp < 0:
        emoji = "❄️"
    elif temp < 10:
        emoji = "🌤"
    elif temp < 20:
        emoji = "⛅"
    elif temp < 30:
        emoji = "☀️"
    else:
        emoji = "🔥"
    
    # Xabarni yaratish
    message = f"""
{emoji} <b>{city.title()} shahri ob-havosi</b> {emoji}

🌡 <b>Harorat:</b> {temp}°C
🤔 <b>His qilinadi:</b> {feels_like}°C
☁️ <b>Holat:</b> {description}
💧 <b>Namlik:</b> {humidity}%
💨 <b>Shamol:</b> {wind_speed} m/s

━━━━━━━━━━━━━━━━━
🕐 <i>Yangilangan: hozir</i>
"""
    
    return message


# ==============================================
# BUYRUQLAR (COMMANDS)
# ==============================================

@dp.message(Command("start"))
async def cmd_start(message: Message):
    """
    /start buyrug'iga javob
    Foydalanuvchini kutib olish va yo'riqnoma berish
    """
    welcome_text = """
👋 <b>Assalomu alaykum!</b>

Men ob-havo ma'lumotini beradigan botman! 🌍

<b>📋 Buyruqlar:</b>

/weather <i>shahar_nomi</i> - Ob-havo ma'lumoti
/help - Yordam

<b>📝 Misol:</b>
<code>/weather Toshkent</code>
<code>/weather Samarqand</code>

Qaysi shahar ob-havosi kerak? 🏙
"""
    
    await message.answer(welcome_text, parse_mode="HTML")


@dp.message(Command("help"))
async def cmd_help(message: Message):
    """
    /help buyrug'iga javob
    Yordam va ko'rsatmalar
    """
    help_text = """
🆘 <b>Yordam bo'limi</b>

<b>Qanday foydalanish kerak?</b>

1️⃣ /weather buyrug'ini yozing
2️⃣ Bo'sh joy qoldiring
3️⃣ Shahar nomini kiriting

<b>Misol:</b>
<code>/weather Toshkent</code>

<b>Qo'llab-quvvatlanadigan shaharlar:</b>
• O'zbekiston shaharlari
• Jahon shaharlari
• Ingliz tilida yozing (Tashkent, Moscow, London)

❓ <b>Muammo bormi?</b>
• Shahar nomini to'g'ri yozganingizni tekshiring
• Internet aloqangizni tekshiring
• Adminni xabardor qiling: @admin

💡 <b>Maslahat:</b>
Katta-kichik harflar muhim emas!
"""
    
    await message.answer(help_text, parse_mode="HTML")


@dp.message(Command("weather"))
async def cmd_weather(message: Message):
    """
    /weather buyrug'iga javob
    Shahar ob-havosini ko'rsatish
    """
    try:
        # Buyruqni parchalash
        command_parts = message.text.split(maxsplit=1)
        
        # Shahar nomi kiritilganligini tekshirish
        if len(command_parts) < 2:
            await message.answer(
                "❌ <b>Shahar nomini kiriting!</b>\n\n"
                "📝 <b>Misol:</b> <code>/weather Toshkent</code>",
                parse_mode="HTML"
            )
            return
        
        city = command_parts[1].strip()
        
        # Yuklanish xabari
        loading_msg = await message.answer(
            "⏳ Ma'lumot yuklanmoqda...",
            parse_mode="HTML"
        )
        
        # Ob-havo ma'lumotini olish
        weather_data = await get_weather_data(city)
        
        if weather_data and weather_data.get('cod') == 200:
            # Muvaffaqiyatli javob
            formatted_message = format_weather_message(weather_data, city)
            await loading_msg.edit_text(formatted_message, parse_mode="HTML")
        
        elif weather_data and weather_data.get('cod') == '404':
            # Shahar topilmadi
            await loading_msg.edit_text(
                f"❌ <b>{city}</b> shahri topilmadi!\n\n"
                "💡 <b>Maslahatlar:</b>\n"
                "• Shahar nomini ingliz tilida yozing\n"
                "• Imlo xatolarini tekshiring\n\n"
                "📝 <b>Misol:</b> <code>/weather Tashkent</code>",
                parse_mode="HTML"
            )
        
        else:
            # Boshqa xatoliklar
            await loading_msg.edit_text(
                "❌ <b>Xatolik yuz berdi!</b>\n\n"
                "Iltimos, qaytadan urinib ko'ring yoki "
                "adminni xabardor qiling.",
                parse_mode="HTML"
            )
    
    except Exception as e:
        logging.error(f"Weather command xatosi: {e}")
        await message.answer(
            "❌ <b>Kutilmagan xatolik!</b>\n"
            "Iltimos, keyinroq qaytadan urinib ko'ring.",
            parse_mode="HTML"
        )


@dp.message()
async def echo_message(message: Message):
    """
    Barcha boshqa xabarlarga javob
    Foydalanuvchini yo'naltirish
    """
    await message.answer(
        "🤔 <b>Men siz nimani nazarda tutganingizni tushunmadim.</b>\n\n"
        "Ob-havo ma'lumotini olish uchun:\n"
        "<code>/weather shahar_nomi</code>\n\n"
        "Yordam uchun: /help",
        parse_mode="HTML"
    )


# ==============================================
# ASOSIY FUNKSIYA
# ==============================================

async def main():
    """
    Botni ishga tushirish
    """
    # Eski xabarlarni o'chirish (ixtiyoriy)
    await bot.delete_webhook(drop_pending_updates=True)
    
    logging.info("Bot ishga tushmoqda...")
    
    # Botni ishga tushirish
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        # Asinxron funksiyani ishga tushirish
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Bot to'xtatildi.")
