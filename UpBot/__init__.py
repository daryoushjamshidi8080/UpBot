from  pyrogram import Client
from decouple import config
import logging
import sqlite3
import sys
import traceback





#create logger
logger = logging.getLogger('UpBot')
logger.setLevel(logging.INFO)


# Console Handler: Logs INFO to console 
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)
console_formatter = logging.Formatter(f'[%(levelname)s - %(asctime)s] %(name)s: %(message)s')
console_handler.setFormatter(console_formatter)

# File Handler: Logs ERROR and CRITICAL to a file
file_handler = logging.FileHandler('error_logs.log', mode='a', encoding='utf-8')
file_handler.setLevel(logging.ERROR)
file_formatter = logging.Formatter("[%(levelname)s - %(asctime)s] %(name)s: %(message)s")
file_handler.setFormatter(file_formatter)





# Add handlers to the logger
logger.addHandler(console_handler)
logger.addHandler(file_handler)

logger.info('"Logger is configured successfully.')

# set api id and api hash and bot token     
API_ID = config('API_ID',default=None, cast=int)
API_HASH =config('API_HASH', default=None)
BOT_TOKEN = config('BOT_TOKEN', default=None)
OWNER = config('OWNER', default=None)
STEP = {}

conn = sqlite3.connect('database.db')
cursor = conn.cursor()


# Activate foreign key support
cursor.execute("PRAGMA foreign_keys = ON;")
# cursor.execute('DROP TABLE channels;')

#setting bot table 
cursor.execute('''CREATE TABLE IF NOT EXISTS  settings(
                id INTEGER PRIMARY KEY,
                welcome_message TEXT, 
                support_group_id TEXT,
                support_account_username TEXT,
                caption_movie TEXT
               )''')


cursor.execute(""" CREATE TABLE IF NOT EXISTS accounts(
               id INTEGER PRIMARY KEY,
               active INTEGER DEFAULT 1 CHECK(active IN (0, 1)) 
            )
""")
cursor.execute(""" CREATE TABLE IF NOT EXISTS video(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               hash_id TEXT,
               message_id INTEGER UNIQUE,
               count_donwload INTEGER DEFAULT 1
            )
""")

cursor.execute("""CREATE TABLE IF NOT EXISTS channels(
    id INTEGER PRIMARY KEY,
    chat_id_channel INTEGER UNIQUE
)""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS forced_join_channels (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chat_id_channel INTEGER,
        user_id INTEGER,
        FOREIGN KEY (chat_id_channel) REFERENCES channels(chat_id_channel) ON DELETE CASCADE
    )
""")


conn.commit()
cursor.close()
conn.close()



# start bot session
app = Client("UpBot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)




files_wait_for_delete = []