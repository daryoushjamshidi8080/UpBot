from UpBot import app, files_wait_for_delete
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime, timedelta

async def check_files():
    
    for file in files_wait_for_delete:
        chat_id = file[0]
        message_id = file[1]
        time = file[2]

        if datetime.now() - time > timedelta(seconds=16):
            await app.delete_messages(chat_id, message_id)






async def start_scheduler():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(check_files, "interval", seconds=3)
    scheduler.start()
    return scheduler