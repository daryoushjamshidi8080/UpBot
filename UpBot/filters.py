from UpBot import STEP,OWNER
from pyrogram import filters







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
    


