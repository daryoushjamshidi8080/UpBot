from pyrogram import Client
from pyrogram.types import ChatMemberUpdated
from UpBot import app
from UpBot.sql_handler import ForcedJoinChannelHelper, ForcedJoinUsersHelper

forced_join_channels_helper = ForcedJoinChannelHelper()
forced_join_users_helper = ForcedJoinUsersHelper()

@app.on_chat_member_updated()
async def forced_join(client: Client, chat_member: ChatMemberUpdated):

    if not chat_member.old_chat_member:
        return

    forced_join_channels = forced_join_channels_helper.get_forced_join_channels()

    channels = [channel[0] for channel in forced_join_channels]

    if chat_member.chat.id not in channels:
        return
    
    user = chat_member.from_user.id
    forced_join_user = forced_join_users_helper.get_forced_join_user(user, chat_member.chat.id)

    if forced_join_user:
        forced_join_users_helper.delete_forced_join_user(user, chat_member.chat.id)
    return