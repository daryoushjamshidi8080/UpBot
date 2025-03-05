from UpBot import app, STEP, OWNER, files_wait_for_delete
from pyrogram import Client, filters
from pyrogram.types import Message, CallbackQuery
from UpBot.sql_handler import VideoDB, Setting
from UpBot.filters import ChannelMembershipFilter
from UpBot.decorators import forced_join
from pyrogram.types import  ReplyKeyboardRemove
from UpBot.sql_handler import Channels
import asyncio
from pyrogram.types import Message
from pyrogram.enums import ChatMemberStatus
from pyrogram.types import Message, Document, Video
from datetime import datetime

#db Object
video_db = VideoDB()
setting_db = Setting()
channels_db = Channels()



class MessageHandler:
    def __init__(self):
        self.messages = []  # برای ذخیره پیام‌ها
        self.max_messages = 1000  # تعداد پیام‌هایی که باید ذخیره بشه

    # تابع برای ارسال پیام و ذخیره آن
    async def send_message(self, client: Client, chat_id: int, message: Message):
        if isinstance(message, Document):
            sent_message = await client.send_document(chat_id, message.document)
        elif isinstance(message, Video):
            sent_message = await client.send_video(chat_id, message.video)
        else:
            sent_message = await client.send_message(chat_id, message.text)
        
        self.messages.append(sent_message.message_id)

        # بررسی تعداد پیام‌ها و حذف پیام‌های قدیمی‌تر
        if len(self.messages) > self.max_messages:
            await self.delete_old_messages(client, chat_id)

    # تابع برای حذف پیام‌های قدیمی
    async def delete_old_messages(self, client: Client, chat_id: int):
        while len(self.messages) > self.max_messages:
            message_id = self.messages.pop(0)  # پیام‌های قدیمی‌تر را از لیست حذف کن
            await client.delete_messages(chat_id, message_id)

    # تابع برای حذف پیام‌ها بعد از 16 ثانیه
    async def delete_after_timeout(self, client: Client, chat_id: int, message_id: int, delay: int = 16):
        await asyncio.sleep(delay)  # انتظار برای مدت زمان مشخص
        await client.delete_messages(chat_id, message_id)

message_handler = MessageHandler()


@app.on_message(filters.private & filters.command('start'))
@forced_join
async def start_not_regestered(client : Client, message : Message):
    user_id = message.from_user.id
    chat_id = message.chat.id
    GROUP_ID = setting_db.get_support_group()
        
    
    if GROUP_ID:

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
                            sended_message =await app.send_video(chat_id=message.chat.id, video=msg.video.file_id, caption=msg.caption)
                        elif msg.document:
                            sended_message = await app.send_document(chat_id=message.chat.id, document=msg.document.file_id, caption=msg.caption)
                        else:
                            return
                        
                    await message.reply_text('تا ۱۶ ثانیه دیگر حذف خواهد شد لطفا فیلم ها را فرواید در سیو مسیج های خود', reply_markup=ReplyKeyboardRemove())
                    files_wait_for_delete.append((sended_message.chat.id, sended_message.id, datetime.now()))
                except :
                    import traceback
                    print(traceback.format_exc())
                    await message.reply_text(
            "⚠️ ویدئوی موردنظر از دیتابیس حذف شده است.\n"
            "در صورت نیاز، لطفاً با پشتیبانی تماس بگیرید. 📞"
    )
        except:
            await message.reply_text('برای استفاده از این ربات از لینک های چنل استفاده کنید', reply_markup=ReplyKeyboardRemove())
    else:
        await message.reply_text('فیلمی موجود نیست', reply_markup=ReplyKeyboardRemove())

    # message_id = 23  # شناسه پیام که در لینک https://t.me/c/2423629731/23 می‌توانید پیدا کنید
    # msg = await client.get_messages(GROUP_ID, message_ids=message_id)
    # print(msg)

@app.on_callback_query(filters.regex(r"^join_(.*)$"))
@forced_join
async def start_not_regestered(client : Client, callback_query : CallbackQuery):
    user_id = callback_query.from_user.id
    GROUP_ID = setting_db.get_support_group()

    await callback_query.message.delete()    
    
    if GROUP_ID:

        try:
            if callback_query.data.split('_')[1]:
                try:
                    videos_id = video_db.get_video_by_hash_id(callback_query.data.split('_')[1])
                    print(videos_id)
                    message_ids = [video[0] for video in videos_id]
                    msgs = await client.get_messages(GROUP_ID, message_ids=message_ids)
                    for msg in msgs:
                        print(msg)
                        if msg.video:
                            sended_message =await app.send_video(chat_id=callback_query.from_user.id, video=msg.video.file_id, caption=msg.caption)
                        elif msg.document:
                            sended_message = await app.send_document(chat_id=callback_query.from_user.id, document=msg.document.file_id, caption=msg.caption)
                        else:
                            return
                        
                    await callback_query.message.reply_text('تا ۱۶ ثانیه دیگر حذف خواهد شد لطفا فیلم ها را فرواید در سیو مسیج های خود', reply_markup=ReplyKeyboardRemove())
                    files_wait_for_delete.append((sended_message.chat.id, sended_message.id, datetime.now()))
                except :
                    import traceback
                    print(traceback.format_exc())
                    await callback_query.message.reply_text(
            "⚠️ ویدئوی موردنظر از دیتابیس حذف شده است.\n"
            "در صورت نیاز، لطفاً با پشتیبانی تماس بگیرید. 📞"
    )
        except:
            await callback_query.message.reply_text('برای استفاده از این ربات از لینک های چنل استفاده کنید', reply_markup=ReplyKeyboardRemove())
    else:
        await callback_query.message.reply_text('فیلمی موجود نیست', reply_markup=ReplyKeyboardRemove())

@app.on_callback_query(filters.regex(r"^join$"))
@forced_join
async def start_not_regestered(client : Client, callback_query : CallbackQuery):
    await callback_query.message.delete()
    await callback_query.message.reply_text('برای استفاده از این ربات از لینک های چنل استفاده کنید', reply_markup=ReplyKeyboardRemove())
    return