import os
from telethon import TelegramClient, events

# 1. إعدادات الحساب والـ API الخاصة بك
API_ID = 37915964
API_HASH = '02195ff567abe07639c28930838e3f50'

# 2. رابط قناتك الخاصة المحدثة
CHANNEL_LINK = 'https://t.me/+rqQRvdn1Cnw3ZjZk' 

# 3. الكلمات المفتاحية المجهزة بالكامل لك
KEYWORDS = ["يحل", "حل", "يساعدني", "مساعده", "يسوي", "خصوصي", "يشرح", "شرح"]

# دالة ذكية تلقائية لاستخراج آيدي القناة الخاصة من الرابط مباشرة
def get_target_chat(link):
    if 't.me/c/' in link:
        try:
            parts = link.split('t.me/c/')[1].split('/')
            return int(f"-100{parts[0]}")
        except:
            return link
    return link

TARGET_CHANNEL = get_target_chat(CHANNEL_LINK)
client = TelegramClient('my_userbot_session', API_ID, API_HASH)

@client.on(events.NewMessage)
async def my_event_handler(event):
    if event.is_group:
        chat_title = (await event.get_chat()).title
        raw_text = event.raw_text or ""
        
        if any(keyword in raw_text for keyword in KEYWORDS):
            sender = await event.get_sender()
            sender_name = f"{sender.first_name or ''} {sender.last_name or ''}".strip() or "غير معروف"
            
            try:
                group_username = (await event.get_chat()).username
                if group_username:
                    group_link = f"https://t.me/{group_username}/{event.id}"
                else:
                    group_link = "مجموعة خاصة"
            except:
                group_link = "مجموعة خاصة"

            formatted_text = (
                f"🏛️ **المصدر:** {chat_title}\n"
                f"👤 **بواسطة:** {sender_name}\n"
                f"🔗 **رابط الرسالة:** [اضغط هنا]({group_link})\n"
                f"━━━━━━━━━━━━━━━━━━━\n\n"
                f"{raw_text}"
            )
            try:
                await client.send_message(TARGET_CHANNEL, formatted_text, parse_mode='markdown')
            except Exception as e:
                print(f"خطأ في الإرسال: {e}")

print("⚡ الحساب المساعد شغال الآن ومستعد لفلترة وتحويل الرسائل...")
client.start()
client.run_until_disconnected()
