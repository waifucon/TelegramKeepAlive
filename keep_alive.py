import os
import asyncio

from telethon import TelegramClient, functions
from telethon.sessions import StringSession


async def main():
    api_id = int(os.environ["TG_API_ID"])
    api_hash = os.environ["TG_API_HASH"]
    session = os.environ["TG_SESSION"]

    client = TelegramClient(
        StringSession(session),
        api_id,
        api_hash
    )

    await client.connect()

    try:
        if not await client.is_user_authorized():
            raise RuntimeError("Session unauthorized!")

        await client.get_me()

        await client(functions.account.UpdateStatusRequest(
            offline=False
        ))

        print("Online!")

        await asyncio.sleep(5)

        await client(functions.account.UpdateStatusRequest(
            offline=True
        ))

    finally:
        await client.disconnect()
        print("Disconnected.")


asyncio.run(main())
