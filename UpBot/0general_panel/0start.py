from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.sql_handler import VideoDB, Setting
# from UpBot.filters import StepFilter, OwnerFilter, UserStatusFilter, AdminFilter
from pyrogram.types import  ReplyKeyboardRemove

#db Object
video_db = VideoDB()
setting_db = Setting()



GROUP_ID = -1002423629731


@app.on_message(filters.private & filters.command('start'))
async def start_not_regestered(client : Client, message : Message):
    user_id = message.from_user.id
    # await client.send_video(chat_id=user_id, video='BAACAgQAAyEGAASQdaejAAM9Z7O40VTd2XEEF7zAdW8nfJwd1LIAAvAGAAJFsf1TEMz_NPEGbuIeBA', caption="Here is your video!")

    try:
        if message.command[1]:
            try:
                videos_id = video_db.get_video_by_hash_id(message.command[1])
                print(videos_id)
                message_ids = [video[0] for video in videos_id]
                msgs = await client.get_messages(GROUP_ID, message_ids=message_ids)
                for msg in msgs:
                    print(msg)
                    if msg.video:
                        await app.send_video(chat_id=message.chat.id, video=msg.video.file_id, caption=msg.caption)
                    elif msg.document:
                        await app.send_document(chat_id=message.chat.id, document=msg.document.file_id, caption=msg.caption)
                await message.reply_text('تا ۱۶ ثانیه دیگر حذف خواهد شد لطفا فیلم ها را فرواید در سیو مسیج های خود', reply_markup=ReplyKeyboardRemove())
            except :
                await message.reply_text(
        "⚠️ ویدئوی موردنظر از دیتابیس حذف شده است.\n"
        "در صورت نیاز، لطفاً با پشتیبانی تماس بگیرید. 📞"
)
    except:
        await message.reply_text('برای استفاده از این ربات از لینک های چنل استفاده کنید', reply_markup=ReplyKeyboardRemove())
    

    # message_id = 23  # شناسه پیام که در لینک https://t.me/c/2423629731/23 می‌توانید پیدا کنید
    # msg = await client.get_messages(GROUP_ID, message_ids=message_id)
    # print(msg)
