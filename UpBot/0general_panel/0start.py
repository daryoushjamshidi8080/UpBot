from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
# from UpBot.filters import StepFilter, OwnerFilter, UserStatusFilter, AdminFilter




GROUP_ID = -1002423629731


@app.on_message(filters.private & filters.command('start'))
async def start_not_regestered(client : Client, message : Message):
    user_id = message.from_user.id


    # msg = await client.get_messages(GROUP_ID, message_id=23)
    # print(msg)

    message_id = 23  # شناسه پیام که در لینک https://t.me/c/2423629731/23 می‌توانید پیدا کنید
    msg = await client.get_messages(GROUP_ID, message_ids=message_id)
    print(msg)
    