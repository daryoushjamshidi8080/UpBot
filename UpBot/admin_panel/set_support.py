from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.filters import StepFilter, OwnerFilter
from UpBot.buttons import AdminBtnPanel
from UpBot.sql_handler import Setting



#button Object 
admin_panel_btn = AdminBtnPanel()
# تنظیمات دیتابیس
setting_db = Setting()






@app.on_message(filters.group & filters.command('set_support_group') & OwnerFilter())
async def start_not_regestered(client : Client, message : Message):
    chat_id = message.chat.id
    text = message.text

    # ذخیره در دیتابیس
    if setting_db.set_support_group(chat_id):
        await message.reply_text("✅ گروه پشتیبانی با موفقیت تنظیم شد!")
    else:
        await message.reply_text("❌ خطایی رخ داد. لطفاً دوباره تلاش کنید.")

