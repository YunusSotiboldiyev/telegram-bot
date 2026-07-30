from aiogram import Router
from aiogram.types import ChatJoinRequest

router = Router()


@router.chat_join_request()
async def join_request_handler(event: ChatJoinRequest):
    user = event.from_user

    try:
        await event.bot.send_message(
            chat_id=user.id,
            text=(
                f"Assalomu alaykum, {user.first_name}!\n\n"
                "Siz kanalga qo'shilish uchun ariza yubordingiz.\n"
                "Tez orada admin arizangizni ko'rib chiqadi."
            )
        )
    except Exception as e:
        print(e)