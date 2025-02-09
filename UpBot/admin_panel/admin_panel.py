from UpBot import app, STEP, OWNER
from pyrogram import Client, filters
from pyrogram.types import Message
# from UpBot.filters import StepFilter, OwnerFilter, UserStatusFilter, AdminFilter






@app.on_message(filters.private & filters.command('panel'))
async def start_not_regestered(client : Client, message : Message):
    from_user = message.from_user.id

    
    print('adminpanel')


