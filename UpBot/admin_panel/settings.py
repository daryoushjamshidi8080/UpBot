from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.filters import StepFilter, OwnerFilter
from UpBot.buttons import AdminBtnPanel
from pyrogram.types import ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
import random
import string
from UpBot.sql_handler import Setting

#db object
setting_db = Setting()


#button Object 
admin_panel_btn = AdminBtnPanel()



@app.on_message(filters.private & filters.regex('⚙️ تنظیمات') & StepFilter('AdminPanel') & OwnerFilter())
async def upload_videos(client, message):
    from_user = message.from_user.id
    text = message.text
    await message.reply_text('⚙️ تنظیمات ربات را انتخاب کنید:', reply_markup=admin_panel_btn.settings_buttons())


@app.on_callback_query(filters.regex(r"^set_welcome_message$") & StepFilter('AdminPanel') & OwnerFilter())
async def set_welcome_message(client, callback_query):
    from_user = callback_query.from_user.id
    text = callback_query.message.text

    await callback_query.message.delete()
    
    (
        "✉️ لطفاً پیام خوش‌آمدگویی جدید را ارسال کنید."
    )


@app.on_callback_query(filters.regex(r"^set_support_group$")  & StepFilter('AdminPanel') & OwnerFilter())
async def set_support_group(client, callback_query):
    from_user = callback_query.from_user.id
    text = callback_query.message.text
    bot_username = (await client.get_me()).username 


    chat_id_support_group = setting_db.get_support_group()


    await callback_query.message.delete()

    await callback_query.message.reply_text(
    "💬 لطفاً ربات را در گروه پشتیبانی عضو کنید و دسترسی ادمین کامل بدهید.\n\n"
    "⚡ سپس کامند زیر را در چت ارسال کنید:\n\n"
    f'گروه پشتیبانی: {chat_id_support_group if chat_id_support_group else "فعلا تنظیم نشده"}'
    '\n\n\n'
    "`/set_support_group`",
    reply_markup=InlineKeyboardMarkup([
        [InlineKeyboardButton("➕ افزودن ربات به گروه", url=f"https://t.me/{bot_username}?startgroup=true")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="back_to_settings")]
    ])
)


@app.on_callback_query(filters.regex("^back_to_settings$") & StepFilter('AdminPanel') & OwnerFilter())
async def back_to_settings(client: Client, callback_query):
    await callback_query.message.edit_text(
        "⚙️ تنظیمات ربات را انتخاب کنید:",
        reply_markup=admin_panel_btn.settings_buttons()  # این تابع باید دکمه‌های تنظیمات را برگرداند
    )


@app.on_callback_query(filters.regex(r"^set_support_account$")  & StepFilter('AdminPanel') & OwnerFilter())
async def set_support_account(client, callback_query):
    from_user = callback_query.from_user.id
    text = callback_query.message.text

    await callback_query.message.delete()
    
    
    (
        "👤 لطفاً یوزرنیم اکانت پشتیبانی را ارسال کنید."
    )


@app.on_callback_query(filters.regex(r"^set_caption_movie$")  & StepFilter('AdminPanel') & OwnerFilter())
async def set_caption_movie(client, callback_query):
    from_user = callback_query.from_user.id
    text = callback_query.message.text

    await callback_query.message.delete()
    
    
    (
        "🎬 لطفاً متن کپشن فیلم را ارسال کنید."
    )

