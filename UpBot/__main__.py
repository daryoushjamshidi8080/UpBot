from  pyrogram import Client
from decouple import config
import traceback
from UpBot import logger, app 
from pathlib import Path
import glob
from UpBot.utils import load_plugins
from UpBot.scheduler import start_scheduler
import asyncio




API_ID = config('API_ID',default=None, cast=int)
API_HASH =config('API_HASH', default=None)
BOT_TOKEN = config('BOT_TOKEN', default=None)




paths = ['UpBot/0general_panel/*.py', 'UpBot/admin_panel/*.py']
files = []

for path in paths:
    files.extend(glob.glob(path))

for name in sorted(files):
    with open(name) as a :
        patt = Path(a.name)
        plugin_name = patt.stem
        load_plugins(plugin_name, a.name)

logger.info('Bot is Starting .. :)')

if __name__ == "__main__":

    loop = asyncio.get_event_loop()
    loop.create_task(start_scheduler())
    app.run()