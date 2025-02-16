from pyrogram.types import ReplyKeyboardMarkup, ReplyKeyboardRemove, InlineKeyboardButton, InlineKeyboardMarkup




class AdminBtnPanel:
    def general(self):
        btn = ReplyKeyboardMarkup(
        [
            ['🎬 اضافه کردن فیلم', '👤 اضافه کردن ادمین'],
            ['📊 آمار ربات', '⚙️ تنظیمات'],
            ['👥 مدیریت کاربران']
        ],
        resize_keyboard=True
        )

        return btn
    def add_video(self):
        btn = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton(text='📌 انتخاب روش آپلود:', callback_data='noop')],
                [
                    InlineKeyboardButton(text='📤 تکی', callback_data='one_upload'), 
                    InlineKeyboardButton(text='📂 دسته جمعی', callback_data='collective_upload')
                ]
            ]
        )
        return btn
    def back_btn(self):
        btn = ReplyKeyboardMarkup(
            [
                ['بازگشت']
            ],resize_keyboard=True
        )
        return btn