from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.filters import StepFilter, OwnerFilter
from UpBot.buttons import AdminBtnPanel



#button Object 
admin_panel_btn = AdminBtnPanel()





@app.on_message(filters.private & filters.regex('🎬 اضافه کردن فیلم') & StepFilter('AdminPanel') )
async def upload_videos(client, message):
    from_user = message.from_user.id
    text = message.text
    await message.reply_text('یک نوع از اپلود فیلم را انتخاب کنید ', reply_markup=admin_panel_btn.add_video())

@app.on_callback_query(filters.regex(r'^one_upload$') & StepFilter('AdminPanel'))
async def one_uploads_video(client: Client, callback_query):
    from_user = callback_query.from_user.id
    text = callback_query.message.text

    STEP[from_user]='OneUploads'


@app.on_callback_query(filters.regex(r'^collective_upload$') & StepFilter('AdminPanel'))
async def collective_uploads_video(client: Client, callback_query):

    from_user = callback_query.from_user.id
    text = callback_query.message.text

    STEP[from_user]='CollectiveUploads'


