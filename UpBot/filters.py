from UpBot import STEP,OWNER
from pyrogram import filters
from pyrogram.types import Message
from pyrogram.enums import ChatMemberStatus



class ChannelMembershipFilter(filters.Filter):
    def __init__(self, channels: list):
        self.channels = channels  # لیست چنل‌های اجباری

    async def __call__(self, client, message: Message):
        user_id = message.from_user.id
        
        for chat_id in self.channels:
            try:
                member = await client.get_chat_member(chat_id, user_id)
                if member.status not in [ChatMemberStatus.MEMBER, ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.OWNER]:
                    await message.reply_text(f"❌ برای استفاده از ربات باید در کانال {chat_id} عضو شوید.")
                    return False  # اگر در یکی از چنل‌ها نبود، اجازه نمی‌ده
            except Exception as e:
                print(f"خطا در بررسی عضویت کاربر در {chat_id}: {e}")
                await message.reply_text("⚠️ مشکلی در بررسی عضویت شما پیش آمد، لطفاً دوباره تلاش کنید.")
                return False  # در صورت خطا هم دسترسی نمی‌دهد
        
        return True  # در صورت عضویت در همه کانال‌ها، اجازه عبور می‌دهد




class StepFilter(filters.Filter):
    def __init__(self, step: str):
        self.step = step

    async def __call__(self, client, message):
        from_user = message.from_user.id
        if from_user not in STEP:
            STEP[from_user] = "Home"
            return STEP[from_user] == self.step
        if type(STEP[from_user]) == tuple:
            return STEP[from_user][0] == self.step
        return STEP[from_user] == self.step 
    



class OwnerFilter(filters.Filter):
    async def __call__(self, client, message):
        from_user = str(message.from_user.id)
        return from_user in OWNER
    


