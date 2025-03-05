from UpBot import logger
import sqlite3
import traceback








class Connected:
    """
    This class serves as a base for managing SQLite database connections.
    It provides a reusable method to establish a connection to the specified database file.

    Attributes:
        db_path (str): The path to the SQLite database file. Defaults to 'database.db'.

    Methods:
        get_connection():
            Establishes and returns a connection to the database.
    """

    def __init__(self, db_path= 'database.db'):
        self.db_path = db_path

    def get_connection(self):
        return sqlite3.connect(self.db_path)






class Setting(Connected):
    def set_support_group(self, chat_id):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT COUNT(*) FROM settings WHERE id = 1')
                exists = cursor.fetchone()[0]

                if exists:  
                    cursor.execute('UPDATE settings SET support_group_id = ? WHERE id = 1', (str(chat_id),))
                else:  
                    cursor.execute('INSERT INTO settings (id, support_group_id) VALUES (1, ?)', (str(chat_id),))

                conn.commit()
            
            logger.info(f'✅ Successfully set support_group_id: {chat_id}')
            return True
        except Exception:
            traceback.print_exc()
            logger.exception(f'❌ Error setting support_group_id: {chat_id}')
            return False
    def get_support_group(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT support_group_id FROM settings WHERE id = 1')
                result = cursor.fetchone()
                
                chat_id = result[0] if result and result[0] else None
            
            logger.info(f'✅ Successfully fetched support_group_id: {chat_id}')
            return chat_id
        except Exception:
            traceback.print_exc()
            logger.exception('❌ Error fetching support_group_id')
            return None

    def get_support_channel(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT chat_id_channel FROM channels')
                result = cursor.fetchall()
                
                chat_id = result if result else None
            
            logger.info(f'✅ Successfully fetched support_group_id: {chat_id}')
            return chat_id
        except Exception:
            traceback.print_exc()
            logger.exception('❌ Error fetching support_group_id')
            return None



class VideoDB(Connected):
    def add_video(self, hash_id: str):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'INSERT INTO video (hash_id) VALUES (?)',
                    (hash_id,)
                )
                conn.commit()

            logger.info(f'✅ Video with Hash ID {hash_id} has been saved successfully.')
            return True
        except sqlite3.IntegrityError:
            logger.warning(f'⚠️ A video with this Hash ID is already saved.')
            return False
        except Exception:
            traceback.print_exc()
            logger.exception(f'❌ Error saving video with Hash ID {hash_id}')
            return False
    def save_video(self, info_video):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'INSERT INTO video (hash_id, message_id) VALUES (?, ?)',(info_video))
                conn.commit()
            logger.info(f'successfully save vidie hash_id {info_video[0]} message_id {info_video[1]}')
        except Exception:
            logger.exception(f'error saving vidie hash_id {info_video[0]} message')
            traceback.print_exc()
    
    def get_video_by_hash_id(self, hash_id: int):
        #get video by hash
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'SELECT message_id FROM video WHERE hash_id = ?',
                    (hash_id,)
                )
                result = cursor.fetchall()
            
            logger.info(f'�� Fetched Hash ID of video with message ID {hash_id}')
            return result
        except Exception:
            traceback.print_exc()
            logger.exception(f'�� Error fetching Hash ID of video with message ID {hash_id}')
            return None
        
    def get_video_by_id(self, message_id : int):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'SELECT message_id FROM video WHERE message_id = ?',
                    (message_id,)
                )
                result = cursor.fetchall()
            
            logger.info(f'�� Fetched Hash ID of video with message ID {message_id}')
            return result
        except Exception:
            traceback.print_exc()
            logger.exception(f'�� Error fetching Hash ID of video with message ID {message_id}')
            return None
            
        

class Channels(Connected):

    def get_all_channel(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'SELECT id, chat_id_channel FROM channels ')
                result = cursor.fetchall()
            logger.info('Successfully fetch all channels')
            return result
        except Exception:
            traceback.print_exc()
            logger.exception(f'Error fetching channels')
            return None
    def delete_channel(self, chat_id_channel: int):
        # Deleting a channel from the database
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'DELETE FROM channels WHERE chat_id_channel = ?',
                    (chat_id_channel,)
                )
                if cursor.rowcount > 0:
                    conn.commit()
                    logger.info(f'Channel with chat_id_channel {chat_id_channel} deleted successfully.')
                    return True
                else:
                    logger.warning(f'No channel found with chat_id_channel {chat_id_channel}.')
                    return False
        except Exception:
            traceback.print_exc()
            logger.exception(f'Error occurred while deleting channel with chat_id_channel {chat_id_channel}')
            return None

        
    def add_channel(self, chat_id_channel: int):
        # Adding a new channel to the database
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'INSERT INTO channels (chat_id_channel) VALUES (?)',
                    (chat_id_channel,)
                )
                conn.commit()
            
            logger.info(f'Channel with chat_id_channel {chat_id_channel} added successfully.')
        except sqlite3.IntegrityError:
            logger.warning(f'Channel with chat_id_channel {chat_id_channel} already exists in the database.')
        except Exception:
            traceback.print_exc()
            logger.exception(f'Error occurred while adding channel with chat_id_channel {chat_id_channel}')

class ForcedJoinChannelHelper(Connected):

    def get_forced_join_channels(self):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'SELECT chat_id_channel FROM channels')
                result = cursor.fetchall()
            logger.info('Successfully fetch all forced join channels')
            return result
        except Exception:
            traceback.print_exc()
            logger.exception(f'Error fetching forced join channels')
            return []
        

class ForcedJoinUsersHelper(Connected):

    def get_forced_join_user(self, user_id : int, channel_id : int):
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'SELECT user_id FROM forced_join_channels WHERE user_id = ? AND chat_id_channel = ?',
                    (user_id, channel_id)
                )
                result = cursor.fetchone()
            logger.info('Successfully fetch all forced join users')
            return result
        except Exception:
            traceback.print_exc()
            logger.exception(f'Error fetching forced join users')
            return None

    def delete_forced_join_user(self, user_id : int, channel_id : int):
        # Deleting a channel from the database
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'DELETE FROM forced_join_channels WHERE user_id = ? AND chat_id_channel = ?',
                    (user_id, channel_id)
                )
                if cursor.rowcount > 0:
                    conn.commit()
                    logger.info(f'Forced join user with user_id {user_id} and channel_id {channel_id} deleted successfully.')
                    return True
                else:
                    logger.warning(f'No forced join user found with user_id {user_id} and channel_id {channel_id}.')
                    return False
        except Exception:
            traceback.print_exc()
            logger.exception(f'Error occurred while deleting forced join user with user_id {user_id} and channel_id {channel_id}')
            return None
        
    def insert_forced_join_user(self, user_id : int, channel_id : int):
        # Adding a new channel to the database
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'INSERT INTO forced_join_channels (user_id, chat_id_channel) VALUES (?, ?)',
                    (user_id, channel_id)
                )
                conn.commit()
            
            logger.info(f'Forced join user with user_id {user_id} and channel_id {channel_id} added successfully.')
        except sqlite3.IntegrityError:
            logger.warning(f'Forced join user with user_id {user_id} and channel_id {channel_id} already exists in the database.')
        except Exception:
            traceback.print_exc()
            logger.exception(f'Error occurred while adding forced join user with user_id {user_id} and channel_id {channel_id}')
        
    