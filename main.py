import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.enums import ChatMemberStatus
from aiogram.filters import CommandStart

# --- SOZLAMALAR ---
# Bot tokeni va Kanal username
BOT_TOKEN = "8198909486:AAG799494AuiNJ42SYI7g0CYRBaqfThmlP8"
CHANNEL_USERNAME = "@dianarider_swettiefox_evaelfie"
ADMIN_ID = 6192880679

# --- 🎬 KINOLAR BAZASI ---
FILMS_DATABASE = {
    "101": {
        "file_id": "BAACAgIAAxkDAAN1aUG0tVUyhUow36u_LLOrzoGre2AAAlORAAJmCglKeo9yK18gwwABNgQ", 
        "caption": "🎬 101-kodli kino | Marhamat, tomosha qiling!"
    },
    "102": {
        "file_id": "BAACAgIAAxkDAAN3aUG0umBcDiyaJ8yc9QNnN5cX17QAAjOMAAJmChFKMkf8u3TR0sQ2BA",
        "caption": "🎬 102-kodli kino | Marhamat, tomosha qiling!"
    }
}

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Obunani tekshirish funksiyasi
async def is_subscribed(user_id: int):
    try:
        member = await bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in [ChatMemberStatus.MEMBER, ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.CREATOR]
    except Exception as e:
        return False

# /start buyrug'i
@dp.message(CommandStart())
async def start_handler(message: types.Message):
    if await is_subscribed(message.from_user.id):
        await message.answer("Xush kelibsiz! Kino kodini yuboring (Masalan: 101)")
    else:
        kb = types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="Kanalga obuna bo'lish", url=f"https://t.me/{CHANNEL_USERNAME[1:]}")],
            [types.InlineKeyboardButton(text="Tekshirish ✅", callback_data="check")]
        ])
        await message.answer("Botdan foydalanish uchun kanalimizga obuna bo'ling!", reply_markup=kb)

# Tekshirish tugmasi
@dp.callback_query(F.data == "check")
async def check_handler(callback: types.CallbackQuery):
    if await is_subscribed(callback.from_user.id):
        await callback.message.edit_text("Rahmat! Endi kino kodini yuborishingiz mumkin.")
    else:
        await callback.answer("Siz hali obuna bo'lmagansiz!", show_alert=True)

# Kod yuborilganda kinoni chiqarish
@dp.message(F.text)
async def send_film(message: types.Message):
    code = message.text.strip()
    if not await is_subscribed(message.from_user.id):
        await message.answer("Avval kanalga obuna bo'ling!")
        return

    if code in FILMS_DATABASE:
        film = FILMS_DATABASE[code]
        await bot.send_video(chat_id=message.chat.id, video=film["file_id"], caption=film["caption"])
    else:
        await message.answer("Bunday kodli kino bazada mavjud emas.")

async def main():
    print("Bot ishlamoqda...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
