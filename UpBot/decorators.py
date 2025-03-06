from functools import wraps
from UpBot.sql_handler import ForcedJoinUsersHelper, ForcedJoinChannelHelper
from UpBot import logger
from pyrogram import Client
from pyrogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Chat
from pyrogram.errors import UserNotParticipant

forced_join_users_helper = ForcedJoinUsersHelper()
forced_join_channels_helper = ForcedJoinChannelHelper()

def forced_join(func):
    @wraps(func)
    async def wrapper(app : Client, message: Message | CallbackQuery):
        print("forced_join")
        user_id = message.from_user.id
        forced_join_channels = forced_join_channels_helper.get_forced_join_channels()
        print(forced_join_channels)
        markup = []
        if not forced_join_channels:
            await func(app, message)
            return
        print("forced_join_channelss")
        print("forced_join_channels")
        for channel in forced_join_channels:
            forced_users = forced_join_users_helper.get_forced_join_user(user_id, channel[0])
            if forced_users:
                continue
            try:
                member = await app.get_chat_member(channel[0], user_id)
                forced_join_users_helper.insert_forced_join_user(user_id, channel[0])
            except UserNotParticipant:
                info_chanel : Chat = await app.get_chat(channel[0])
                markup.append(
                    [
                        InlineKeyboardButton(
                            text = f"کانال",
                            url = f"{info_chanel.invite_link}"
                        )
                    ]
                )
            except Exception as e:
                logger.error(e)
                

        if markup:
            if isinstance(message, CallbackQuery):
                await message.answer("📣 لطفا ابتدا در کانال ها عضو شوید:", show_alert=True)
            else:
                markup.append([InlineKeyboardButton("عضو شدم", callback_data=f"join_{message.command[1]}" if len(message.text.split()) > 1 else "join")])
                await app.send_message(message.chat.id, "📣 لطفا ابتدا در کانال ها عضو شوید:", reply_markup=InlineKeyboardMarkup(markup))
        else:
            await func(app, message)       
        return
    return wrapper