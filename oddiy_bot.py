"""
ODDIY OB-HAVO BOTI
MUALLIF: RASUL ISRAILOV
API: OpenWeatherMap
"""

import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
import requests

# =====================================
# SOZLAMALAR - BU YERGA MA'LUMOTLARINGIZNI KIRITING
# =====================================

TOKEN = "8258023205:AAEsoaX9eDxfRu6pm6vuDP0uJfJ_9VrC-3E"  # BotFather dan
API_KEY = "2868d835fa1d9d1a4087e28738e4e608"  # OpenWeatherMap dan

# =====================================
# BOT VA DISPATCHER
# =====================================

bot = Bot(token=TOKEN)
dp = Dispatcher()


# =====================================
# BUYRUQLAR
# =====================================

@dp.message(Command("start"))
async def start(message):
    """Bot ishga tushganda"""
    await message.answer(
        "Assalomu alaykum! 👋\n"
        "Men ob-havo botiman.\n\n"
        "Buyruqlar:\n"
        "/weather shahar_nomi - Masalan: /weather Toshkent\n"
        "/weather Chinoz\n"
        "/help - Yordam"
    )


@dp.message(Command("weather"))
async def weather(message):
    """OpenWeatherMap orqali ob-havo ma'lumoti"""
    
    try:
        # Shahar nomini olish
        matn = message.text.split()
        if len(matn) < 2:
            await message.answer(
                "❌ Iltimos, shahar nomini kiriting!\n"
                "Misol: /weather Toshkent\n"
                "Misol: /weather Chinoz"
            )
            return
            
        shahar = " ".join(matn[1:])  # Ko'p so'zli shahar nomlari uchun
        
        # To'g'ri API URL (OpenWeatherMap)
        url = "http://api.openweathermap.org/data/2.5/weather"
        
        params = {
            'q': shahar,
            'appid': API_KEY,
            'units': 'metric',      # Selsiy bo'yicha
            'lang': 'uz'            # O'zbek tili
        }
        
        # So'rov yuborish
        javob = requests.get(url, params=params)
        
        # Xatolikni tekshirish
        if javob.status_code != 200:
            if javob.status_code == 404:
                await message.answer(f"❌ '{shahar}' nomli shahar topilmadi.\n"
                                   "Iltimos, shahar nomini to'g'ri yozganingizga ishonch hosil qiling.")
            else:
                await message.answer(f"❌ Xatolik yuz berdi. Kod: {javob.status_code}")
            return
        
        malumot = javob.json()
        
        # MA'LUMOTLARNI OLISH - OpenWeatherMap strukturasi bo'yicha
        harorat = malumot['main']['temp']
        his_etilayotgan = malumot['main']['feels_like']
        bosim = malumot['main']['pressure']
        namlik = malumot['main']['humidity']
        
        holat = malumot['weather'][0]['description']
        shamol = malumot['wind']['speed']
        bulut = malumot['clouds']['all']
        
        mamlakat = malumot['sys']['country']
        
        # Chiroyli javob yuborish
        await message.answer(
            f"🌍 <b>{shahar.capitalize()}, {mamlakat}</b>\n"
            f"━━━━━━━━━━━━━━━━━━━━━━\n"
            f"🌡 <b>Harorat:</b> {harorat:.1f}°C\n"
            f"🤔 <b>His etilayotgan:</b> {his_etilayotgan:.1f}°C\n"
            f"📊 <b>Bosim:</b> {bosim} hPa\n"
            f"💧 <b>Namlik:</b> {namlik}%\n"
            f"☁️ <b>Bulutlilik:</b> {bulut}%\n"
            f"🌬 <b>Shamol:</b> {shamol} m/s\n"
            f"📝 <b>Tavsif:</b> {holat.capitalize()}\n",
            parse_mode="HTML"
        )
        
    except Exception as e:
        await message.answer(f"❌ Xatolik: {str(e)}\n"
                           "Iltimos, qaytadan urinib ko'ring.")


@dp.message(Command("help"))
async def help_command(message):
    """Yordam buyrug'i"""
    await message.answer(
        "🔍 <b>Qanday ishlatish:</b>\n"
        "Shahar nomini kiriting va men sizga hozirgi ob-havo ma'lumotini yuboraman.\n\n"
        "📝 <b>Misol:</b> /weather Chinoz\n"
        "📝 <b>Misol:</b> /weather Toshkent\n"
        "📝 <b>Misol:</b> /weather Samarqand\n\n"
        "📊 <b>Ma'lumotlar:</b>\n"
        "• Harorat (°C)\n"
        "• His etilayotgan harorat\n"
        "• Atmosfera bosimi\n"
        "• Namlik\n"
        "• Shamol tezligi\n"
        "• Bulutlilik\n\n"
        "🌍 <b>Qo'llab-quvvatlanadigan shaharlar:</b>\n"
        "Dunyodagi istalgan shahar"
    )


@dp.message()
async def unknown(message):
    """Noma'lum xabarlarga javob"""
    await message.answer(
        "❓ Kechirasiz, men bu buyruqni tushunmadim.\n"
        "Iltimos, /weather buyrug'idan foydalaning.\n"
        "Misol: /weather Chinoz"
    )


# =====================================
# BOTNI ISHGA TUSHIRISH
# =====================================

async def main():
    print("🤖 Bot ishga tushdi...")
    print(f"📝 Bot token: {TOKEN[:10]}...")
    print("📝 Buyruqlar: /weather shahar_nomi")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())