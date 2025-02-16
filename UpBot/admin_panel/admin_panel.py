from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.filters import StepFilter, OwnerFilter
from UpBot.buttons import AdminBtnPanel



#button Object 
admin_panel_btn = AdminBtnPanel()




#admin panel 
@app.on_message(filters.private & filters.command('panel') & OwnerFilter())
async def start_not_regestered(client : Client, message : Message):
    from_user = message.from_user.id
    text = message.text

    STEP[from_user]= 'AdminPanel'
    await message.reply_text('به پنل ادمین وارد شدی', reply_markup=admin_panel_btn.general())



