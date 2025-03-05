from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
from UpBot.sql_handler import VideoDB, Setting
from UpBot.filters import ChannelMembershipFilter
from pyrogram.types import  ReplyKeyboardRemove
from UpBot.sql_handler import Channels
import asyncio
from pyrogram.types import Message
from pyrogram.enums import ChatMemberStatus
from pyrogram.types import Message, Document, Video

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
async def start_not_regestered(client : Client, message : Message):
    user_id = message.from_user.id
    chat_id = message.chat.id
    # await client.send_video(chat_id=user_id, video='BAACAgQAAyEGAASQdaejAAM9Z7O40VTd2XEEF7zAdW8nfJwd1LIAAvAGAAJFsf1TEMz_NPEGbuIeBA', caption="Here is your video!")
    REQUIRED_CHANNELS = []
    GROUP_ID = setting_db.get_support_group()
    
    for channel in channels_db.get_all_channel():
        try:
            # دریافت اطلاعات کانال با استفاده از یوزرنیم کانال
            info_chanel = await app.get_chat(channel[1])
            REQUIRED_CHANNELS.append(info_chanel.username)
        except Exception as e:
            print(f"Error fetching channel {channel[1]}: {e}")
    
    for username_channel in REQUIRED_CHANNELS:
            try:
                member = await client.get_chat_member(f'@{username_channel}', user_id)
                if member.status not in [ChatMemberStatus.MEMBER, ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER]:
                    await message.reply_text(f"❌ برای استفاده از ربات باید در کانال {f'@{username_channel}'} عضو شوید.")
                    return   
            except Exception as e:
                await message.reply_text(f"❌ برای استفاده از ربات باید در کانال عضو شوید. \n {f'@{username_channel}'}")
                # await message.reply_text("⚠️ مشکلی در بررسی عضویت شما پیش آمد، لطفاً دوباره تلاش کنید.")
                return   # در صورت خطا هم دسترسی نمی‌دهد
        
    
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
                            await app.send_video(chat_id=message.chat.id, video=msg.video.file_id, caption=msg.caption)
                        elif msg.document:
                            await app.send_document(chat_id=message.chat.id, document=msg.document.file_id, caption=msg.caption)
                        await message_handler.send_message(client, chat_id, message)

                        print(message)
                    # await message_handler.delete_after_timeout(client, chat_id, message.message_id, 16)
                    await message.reply_text('تا ۱۶ ثانیه دیگر حذف خواهد شد لطفا فیلم ها را فرواید در سیو مسیج های خود', reply_markup=ReplyKeyboardRemove())
                except :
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
