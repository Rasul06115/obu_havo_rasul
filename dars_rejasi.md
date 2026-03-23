# DARS REJASI
## Telegram Bot Yaratish - Aiogram bilan Ob-havo Boti

---

### 📋 UMUMIY MA'LUMOT

**Mavzu:** Python dasturlash tilida Aiogram frameworki yordamida Telegram bot yaratish

**Dars davomiyligi:** 120 daqiqa (2 soat)

**Maqsadli auditoriya:** 6-7-8 sinf o'quvchilari

**Talablar:** Python dasturlash tilining asoslarini bilish

**Maqsad:** O'quvchilar Telegram bot yaratish, API bilan ishlash va amaliy loyiha yaratish ko'nikmalarini egallashadi.

---

### 🎯 DARSNING MAQSADLARI

**Bilimlar:**
- Telegram bot nima va qanday ishlashini tushunish
- Aiogram kutubxonasi bilan tanishish
- API (Application Programming Interface) tushunchasi
- Asinxron dasturlash asoslari

**Ko'nikmalar:**
- BotFather orqali bot yaratish
- Python kutubxonalarini o'rnatish va boshqarish
- API bilan so'rov yuborish va javoblarni qayta ishlash
- Oddiy Telegram bot yaratish va ishga tushirish

**Kompetensiyalar:**
- Muammolarni yechishda texnologiyalardan foydalanish
- Hujjatlar va resurslarga murojaat qilish
- Xatolarni tuzatish (debugging)

---

### 📚 DARSDA ISHLATILADIGAN TEXNOLOGIYALAR

1. **Python 3.8+** - Dasturlash tili
2. **Aiogram 3.x** - Telegram Bot framework
3. **Requests** - HTTP so'rovlar uchun
4. **OpenWeatherMap API** - Ob-havo ma'lumotlari uchun
5. **VS Code / PyCharm** - Kod yozish muhiti

---

### ⏰ DARS REJASI (120 daqiqa)

#### **1-QISM: Kirish va Nazariya (25 daqiqa)**

**0-10 daqiqa: Tanishuv va motivatsiya**
- Telegram botlar haqida qiziqarli faktlar
- Real hayotda qo'llaniladigan botlar (Uber bot, Notion bot, va h.k.)
- Darsning maqsadi va rejalari

**10-20 daqiqa: Telegram Bot tushunchasi**
- Bot nima?
- Botlar nimalar qiladi?
- Bot vs Oddiy dastur
- Telegram Bot API nima?

**20-25 daqiqa: Aiogram kutubxonasi**
- Aiogram nima va nima uchun ishlatamiz?
- Asinxron dasturlash (async/await) asoslari
- Aiogram ning afzalliklari

---

#### **2-QISM: Amaliy Tayyorgarlik (20 daqiqa)**

**25-35 daqiqa: BotFather bilan ishlash**
- BotFather ni topish (@BotFather)
- Yangi bot yaratish (/newbot)
- Bot nomi va username tanlash
- TOKEN ni olish va saqlash
- Token xavfsizligi

**35-45 daqiqa: Muhitni sozlash**
- Python va pip versiyasini tekshirish
- Kerakli kutubxonalarni o'rnatish:
  ```bash
  pip install aiogram
  pip install requests
  pip install python-dotenv
  ```
- .env fayli yaratish (tokenlar uchun)
- Loyiha papkasini tashkil qilish

---

#### **3-QISM: Birinchi Bot Yaratish (35 daqiqa)**

**45-60 daqiqa: Oddiy bot kod tuzilishi**
```python
# Asosiy import
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command

# Sozlamalar
TOKEN = "sizning_tokeningiz"
bot = Bot(token=TOKEN)
dp = Dispatcher()

# /start buyrug'i
@dp.message(Command("start"))
async def cmd_start(message):
    await message.answer("Salom! Men botman!")

# Ishga tushirish
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
```

**Tushuntirish:**
- Import qilish
- Bot va Dispatcher yaratish
- Dekorator (@dp.message) nima?
- Asinxron funksiya (async def)
- await kaliti so'zi
- Botni ishga tushirish

**60-70 daqiqa: Birinchi botni test qilish**
- Kodni ishga tushirish
- Telegram'da botni topish
- /start buyrug'ini sinash
- Xatolarni tuzatish (debugging)

**70-80 daqiqa: Qo'shimcha buyruqlar**
- /help buyrug'ini qo'shish
- Oddiy matn xabarlariga javob berish
- Emoji va formatlash

---

#### **4-QISM: Ob-havo Funksiyasini Qo'shish (30 daqiqa)**

**80-90 daqiqa: OpenWeatherMap API**
- API nima?
- OpenWeatherMap.org saytiga kirish
- Ro'yxatdan o'tish
- API key olish
- API dokumentatsiyasini ko'rish

**90-105 daqiqa: Ob-havo funksiyasini yozish**
```python
import requests

async def get_weather(city):
    api_key = "sizning_api_key"
    url = "http://api.openweathermap.org/data/2.5/weather"
    
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric',
        'lang': 'uz'
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    temp = data['main']['temp']
    description = data['weather'][0]['description']
    
    return f"🌡 Harorat: {temp}°C\n☁️ Holat: {description}"
```

**105-110 daqiqa: /weather buyrug'ini yaratish**
```python
@dp.message(Command("weather"))
async def cmd_weather(message):
    city = message.text.split()[1]  # Shahar nomini olish
    weather_info = await get_weather(city)
    await message.answer(weather_info)
```

---

#### **5-QISM: Test va Takomillashtirish (20 daqiqa)**

**110-120 daqiqa: Turli shaharlarni sinash**
- Toshkent, Samarqand, Buxoro
- Xalqaro shaharlar (Moscow, London)
- Xatolarni bartaraf qilish

**120-125 daqiqa: Kodni yaxshilash**
- Xato xabarlari qo'shish
- Formatlashni yaxshilash
- Emoji qo'shish

---

#### **6-QISM: Xulosa va Vazifalar (15 daqiqa)**

**125-135 daqiqa: Qo'shimcha g'oyalar**
- Inline klaviatura (shaharlar ro'yxati)
- Joylashuv orqali ob-havo
- Ko'p kunlik prognoz
- Boshqa API'lar (valyuta kursi, yangiliklar)

**135-140 daqiqa: Uy vazifasi**
1. Botga /help buyrug'ini qo'shing
2. O'zbekiston shaharlarini inline tugmalar qiling
3. Xato bo'lganda to'g'ri xabar bering
4. Javobni emoji bilan bezating

**140 daqiqa: Savol-javob va yakunlash**

---

### 📝 AMALIY MASHQLAR

#### **Mashq 1: Oddiy echo bot (Boshlang'ich)**
```python
@dp.message()
async def echo(message):
    await message.answer(f"Siz yozdingiz: {message.text}")
```

#### **Mashq 2: Kalkulyator bot (O'rta)**
```python
@dp.message(Command("calc"))
async def calculator(message):
    # /calc 5 + 3 formatida
    expression = message.text.replace("/calc ", "")
    result = eval(expression)
    await message.answer(f"Javob: {result}")
```

#### **Mashq 3: Inline klaviatura (Murakkab)**
```python
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

@dp.message(Command("cities"))
async def show_cities(message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Toshkent", callback_data="weather_tashkent")],
        [InlineKeyboardButton(text="Samarqand", callback_data="weather_samarqand")],
    ])
    await message.answer("Shaharni tanlang:", reply_markup=keyboard)
```

---

### 🎓 BAHOLASH MEZONLARI

**A'lo (5):**
- Bot to'liq ishlaydi
- Barcha buyruqlar qo'shilgan
- Xatolar boshqariladi
- Kod toza va izohli

**Yaxshi (4):**
- Bot asosiy funksiyalari ishlaydi
- Bir-ikki xato mavjud
- Kod tushunarli

**Qoniqarli (3):**
- Bot minimal ishlaydi
- Ko'p xatolar bor
- Yordam kerak

---

### 📚 QOSHIMCHA MANBALAR

**Hujjatlar:**
- Aiogram: https://docs.aiogram.dev
- Telegram Bot API: https://core.telegram.org/bots
- OpenWeatherMap API: https://openweathermap.org/api

**Video darslar:**
- YouTube: "Python Telegram bot"
- YouTube: "Aiogram tutorial"

**Jamoalar:**
- Telegram: @aiogram_uz
- GitHub: github.com/aiogram

---

### 🔧 TEXNIK TALABLAR

**Minimal:**
- Python 3.8+
- 100 MB bo'sh joy
- Internet aloqasi

**Tavsiya etiladi:**
- Python 3.10+
- VS Code yoki PyCharm
- Tezkor internet

---

### ⚠️ MUHIM ESLATMALAR

1. **Token xavfsizligi:** Hech qachon tokenni oshkor qilmang!
2. **API limitlar:** OpenWeatherMap bepul rejada 60 so'rov/daqiqa
3. **Xatolarni boshqarish:** Har doim try-except ishlatish
4. **Kod formati:** PEP 8 standartiga amal qiling

---

### 🎯 KUTILAYOTGAN NATIJALAR

Dars oxirida o'quvchilar:
✅ O'z botlarini yaratishi
✅ API bilan ishlashi
✅ Ob-havo ma'lumotini ko'rsatishi
✅ Qo'shimcha funksiyalar qo'shishi
✅ Botni test qilishi va deploy qilishi

---

### 📞 YORDAM VA QO'LLAB-QUVVATLASH

**Muammo yuzaga kelsa:**
1. Xato xabarini diqqat bilan o'qing
2. Dokumentatsiyaga murojaat qiling
3. Google'da qidiring
4. O'qituvchidan so'rang
5. Jamoa guruhida savol bering

---

**Darsni tayyorlovchi:** Python Instruktor
**Sana:** 2024-yil
**Versiya:** 1.0
