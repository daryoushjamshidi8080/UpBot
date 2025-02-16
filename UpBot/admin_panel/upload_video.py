from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.filters import StepFilter, OwnerFilter
from UpBot.buttons import AdminBtnPanel
from pyrogram.types import ReplyKeyboardMarkup
import random
import string


#button Object 
admin_panel_btn = AdminBtnPanel()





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
    STEP[from_user]=('GetCaptionOneUploads', message)





@app.on_message(filters.private & StepFilter('GetCaptionOneUploads') )
async def one_upload_videos(client, message):
    from_user = message.from_user.id
    text = message.text
    STEP[from_user]=('SaveOneUploads', STEP[from_user][1], text)


@app.on_message(filters.private & StepFilter('SaveOneUploads') )
async def save_one_upload_videos(client, message):
    from_user = message.from_user.id
    text = message.text
    
    try:
        unique_id = ''.join(random.choices(string.ascii_letters + string.digits , k=18))
        if text == 'ندارد':
            pass
        else:
            print(STEP[from_user][1])
            print('\n')
            print(STEP[from_user][2])

        await message.reply_text('ذخیره شد')

    except :
        await message.reply_text('ذخیره نشد از اول تلاش کنید',reply_markup=admin_panel_btn.add_video())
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



