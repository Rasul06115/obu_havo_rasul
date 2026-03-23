# 🤖 Telegram Ob-havo Boti

Python va Aiogram yordamida yaratilgan oddiy ob-havo boti.

## 📋 Tavsif

Bu bot Telegram orqali istalgan shahar ob-havosi haqida ma'lumot beradi. OpenWeatherMap API dan foydalanadi.

## ✨ Funksiyalar

- ✅ Ob-havo ma'lumotini real vaqtda olish
- ✅ Har qanday shahar uchun ma'lumot
- ✅ O'zbek va ingliz tilida qo'llab-quvvatlash
- ✅ Chiroyli formatda javoblar
- ✅ Xato xabarlarini boshqarish

## 🚀 O'rnatish

### 1. Talablar

- Python 3.8 yoki undan yuqori
- pip (Python package manager)
- Internet aloqasi

### 2. Kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

yoki alohida:

```bash
pip install aiogram
pip install requests
pip install python-dotenv
```

### 3. Bot yaratish

1. Telegram'da `@BotFather` ni toping
2. `/newbot` buyrug'ini yuboring
3. Bot uchun nom va username kiriting
4. TOKEN ni saqlang

### 4. API Key olish

1. [OpenWeatherMap](https://openweathermap.org/) saytiga kiring
2. Ro'yxatdan o'ting (bepul)
3. API Keys bo'limiga o'ting
4. API key ni nusxalang

### 5. Sozlash

1. `.env.example` faylini `.env` ga o'zgartiring:
   ```bash
   cp .env.example .env
   ```

2. `.env` faylini tahrirlang va ma'lumotlarni kiriting:
   ```
   BOT_TOKEN=sizning_bot_tokeningiz
   WEATHER_API_KEY=sizning_api_keyingiz
   ```

## 🎯 Ishlatish

### Oddiy versiya (boshlang'ichlar uchun)

```bash
python oddiy_bot.py
```

### To'liq versiya (barcha funksiyalar bilan)

```bash
python weather_bot.py
```

## 📱 Telegram'da ishlatish

1. Botni ishga tushiring
2. Telegram'da botingizni toping
3. `/start` ni bosing
4. `/weather shahar_nomi` formatda yozing

**Misol:**
```
/weather Toshkent
/weather Samarqand
/weather Moscow
```

## 🎓 Buyruqlar

| Buyruq | Tavsif |
|--------|--------|
| `/start` | Botni ishga tushirish |
| `/help` | Yordam va ko'rsatmalar |
| `/weather shahar` | Shahar ob-havosi |

## 📚 Kod tuzilishi

```
telegram-weather-bot/
│
├── weather_bot.py          # To'liq kod versiyasi
├── oddiy_bot.py            # Soddalashtirilgan versiya
├── requirements.txt        # Kerakli kutubxonalar
├── .env.example           # Sozlamalar namunasi
├── .env                   # Maxfiy ma'lumotlar (git'ga qo'shilmaydi)
├── dars_rejasi.md        # Dars rejasi
└── README.md             # Ushbu fayl
```

## 🔧 Xatolarni bartaraf qilish

### Muammo: "Unauthorized"
**Yechim:** TOKEN to'g'riligini tekshiring

### Muammo: "City not found"
**Yechim:** Shahar nomini ingliz tilida va to'g'ri yozing

### Muammo: "Module not found"
**Yechim:** Kutubxonalarni qayta o'rnating
```bash
pip install -r requirements.txt
```

### Muammo: Bot javob bermayapti
**Yechim:**
1. Internet aloqasini tekshiring
2. TOKEN va API_KEY ni tekshiring
3. Botni qayta ishga tushiring

## 💡 Yaxshilash G'oyalari

- [ ] Inline klaviatura qo'shish
- [ ] Joylashuv orqali ob-havo
- [ ] Haftalik prognoz
- [ ] Ko'p tilni qo'llab-quvvatlash
- [ ] Ma'lumotlar bazasi (SQLite)
- [ ] Statistika (qaysi shaharlar ko'p so'raladi)

## 📖 O'rganish Manbalari

- [Aiogram dokumentatsiyasi](https://docs.aiogram.dev/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [OpenWeatherMap API](https://openweathermap.org/api)
- [Python asyncio](https://docs.python.org/3/library/asyncio.html)

## 🤝 Hissa qo'shish

Agar sizda takliflar yoki savol bo'lsa:
1. Issue oching
2. Pull request yuboring
3. Telegram guruhimizga qo'shiling

## 📝 Litsenziya

Bu loyiha o'quv maqsadlari uchun yaratilgan va bepul ishlatilishi mumkin.

## 👨‍💻 Muallif

**O'qituvchi va O'quvchilar**
- Telegram: @rasul_israilov
- Email: rasul.israilov0508@gmail.com

## ⭐ Minnatdorchilik

- Aiogram jamoasiga
- OpenWeatherMap'ga
- Barcha o'quvchilarga

---


