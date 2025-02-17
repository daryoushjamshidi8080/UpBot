from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.filters import StepFilter, OwnerFilter
from UpBot.buttons import AdminBtnPanel
from pyrogram.types import ReplyKeyboardMarkup
from UpBot.sql_handler import VideoDB
import random
import string
from UpBot.sql_handler import Setting



#button Object 
admin_panel_btn = AdminBtnPanel()

#db Object
video_db = VideoDB()
setting_db = Setting()



@app.on_message(filters.private & filters.regex('🎬 اضافه کردن فیلم') & StepFilter('AdminPanel') )
async def upload_videos(client, message):
    from_user = message.from_user.id
    text = message.text
    await message.reply_text('یک نوع از اپلود فیلم را انتخاب کنید ', reply_markup=admin_panel_btn.add_video())


#upload one video
@app.on_callback_query(filters.regex(r'^one_upload$') & StepFilter('AdminPanel'))
async def one_uploads_video(client: Client, callback_query):
    from_user = callback_query.from_user.id
    text = callback_query.message.text

    STEP[from_user]='OneUploads'
    await callback_query.message.delete()

    await callback_query.message.reply_text(
        "لطفا ویدو مورد نظر خود را بفرستید",
        reply_markup=admin_panel_btn.back_btn())
    return



@app.on_message(filters.private & StepFilter('OneUploads') )
async def one_upload_videos(client, message):
    from_user = message.from_user.id
    text = message.text

    await message.reply_text('کپشن مورد نظر خود را وارد کنید', reply_markup=ReplyKeyboardMarkup([['ندارد']],resize_keyboard=True))
    STEP[from_user]=('SaveOneUploads', message)




@app.on_message(filters.private & StepFilter('SaveOneUploads') )
async def save_one_upload_videos(client, message):
    from_user = message.from_user.id
    text = message.text
    GROUP_ID =  setting_db.get_support_group()
    username_bot = await client.get_me().username


    if GROUP_ID == None:
        await message.reply_text('لطف گروه پشتیبانی را از تنظظیمات اضافه کنید', reply_markup=admin_panel_btn.general())
        STEP[from_user]= 'AdminPanel'
        return

    try:
        unique_id = ''.join(random.choices(string.ascii_letters + string.digits , k=18))
        file_id = STEP[from_user][1].video.file_id if STEP[from_user][1].video else STEP[from_user][1].document.file_id
        if text == 'ندارد':
            caption_text = ' '
        else:
            caption_text = f"📌 {text.strip()}\n\n━━━━━━━━━━━━"
 

        if STEP[from_user][1].video:
            sent_message = await client.send_video(chat_id=int(GROUP_ID), video=file_id, caption=caption_text)
            video_db.save_video((unique_id, sent_message.id))
            await message.reply_text(
    f"✅ ویدیو با موفقیت ذخیره شد!\n\n"
    f"🔗 [مشاهده در تلگرام](https://t.me/{username_bot}?start={sent_message.id})",
    reply_markup=admin_panel_btn.general()
)
            
        elif STEP[from_user][1].document:
            sent_message = await client.send_document(chat_id=int(GROUP_ID), document=file_id, caption=caption_text)
            video_db.save_video((unique_id, sent_message.id))
            await message.reply_text(
    f"✅ ویدیو با موفقیت ذخیره شد!\n\n"
    f"🔗 [مشاهده در تلگرام](https://t.me/{username_bot}?start={sent_message.id})",
    reply_markup=admin_panel_btn.general()
)
        else:
            await message.reply_text('  ذخیزه نشد فورمت ارسالی تعریف نشده ));', reply_markup=admin_panel_btn.general())

    except :
        await message.reply_text('ذخیره نشد از اول تلاش کنید',reply_markup=admin_panel_btn.general())
    finally:
        STEP[from_user] = 'AdminPanel'


#collective one video
@app.on_callback_query(filters.regex(r'^collective_upload$') & StepFilter('AdminPanel'))
async def collective_uploads_video(client: Client, callback_query):

    from_user = callback_query.from_user.id
    text = callback_query.message.text

    STEP[from_user]='CollectiveUploads'

    await callback_query.message.delete()

    await callback_query.message.reply_text(
        "لطفا ویدو مورد نظر خود را بفرستید",
        reply_markup=admin_panel_btn())

    return



