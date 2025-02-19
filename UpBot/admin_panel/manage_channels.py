from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.filters import StepFilter, OwnerFilter
from UpBot.buttons import AdminBtnPanel
from pyrogram.types import ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
import random
import string
from UpBot.sql_handler import Setting, Channels

#db object
setting_db = Setting()
channels_db = Channels()

#button Object 
admin_panel_btn = AdminBtnPanel()





@app.on_callback_query(filters.regex(r"^set_support_account$") & StepFilter('AdminPanel') & OwnerFilter())
async def set_welcome_message(client, callback_query):
    from_user = callback_query.from_user.id
    text = callback_query.message.text


    all_channels = channels_db.get_all_channel()

    if all_channels:
        btn = [[InlineKeyboardButton('چنل های ربات', callback_data='none')]]
    
        for channel in all_channels:
            btn.append([InlineKeyboardButton(f'{channel[1]}', callback_data=f'show_name_channel'), InlineKeyboardButton('حذف', callback_data=f'delete_channels_{channel[1]}')])
        # Adding the "Add new channel" button outside the loop
        btn.append([InlineKeyboardButton('+ اضافه کردن کانال جدید', callback_data='add_new_channel')])

        btn = InlineKeyboardMarkup(btn)

        await callback_query.message.reply_text('چنل های ربات' ,reply_markup=btn)   

    else:
        await callback_query.message.reply_text('هنوز کانالی اضافه نشده است.', reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton('+ اضافه کردن کانال جدید', callback_data='add_new_channel')]]))

@app.on_callback_query(filters.regex(r"^delete_channels_") & StepFilter('AdminPanel') & OwnerFilter())
async def delete_channel_handler(client, callback_query):
    chat_id_channel = int(callback_query.data.split('_')[2])  # Extracte chat_id_channel

    #delete channel of db
    channels_db.delete_channel(chat_id_channel)

    await callback_query.message.edit_text(f"Channel {chat_id_channel} has been deleted successfully.")

    #send notification
    await callback_query.answer("حذف شد ")


@app.on_callback_query(filters.regex(r"^add_new_channel$") & StepFilter('AdminPanel') & OwnerFilter())
async def set_welcome_message(client, callback_query):
    from_user = callback_query.from_user.id
    text = callback_query.message.text

    back = ReplyKeyboardMarkup(
            [
                ['بازگشت']
            ], resize_keyboard=True
        )
    
    await callback_query.message.reply_text('لطفا�� یوزرنیم یک کانال را ارسال کنید.', reply_markup=back)

    STEP[from_user] = 'AddChannel'




@app.on_message(filters.private & StepFilter('AddChannel') & OwnerFilter())
async def set_welcome_message(client, message):
    from_user = message.from_user.id
    text = message.text


    if text == 'بازگشت':
        await message.reply_text('پنل ادمین', reply_markup=admin_panel_btn.general())
        STEP[from_user] = 'AdminPanel'
        return
    
    try:
        info_channel = await client.get_chat(text)
        channel_id = info_channel.id
        await client.get_chat(channel_id)
        channels_db.add_channel(channel_id)
        STEP[from_user] = 'AdminPanel'
        await message.reply_text(f'کانال {text} با موفقیت اضافه شد', reply_markup=admin_panel_btn.general())
    except:
        await message.reply_text(' کانال معتبر را ارسال کنید و ربات  در کانال ادمین کامل باشد ' )
        return
