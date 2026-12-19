import inspect
from typing import Any

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message as TelegramMessage

from qynier.core.dataclasses import ChatID, CommandType, IncomingCommand, Message
from qynier.core.pipeline import Pipeline
from qynier.core.platform import Platform
from qynier.core.repository import DataRepo

from .telegram_adapter import TelegramAdapter


class TelegramPlatform(Platform):
    def __init__(self, token: str, pipeline: Pipeline, database: DataRepo) -> None:
        self.bot = Bot(token=token)
        self.dispatcher = Dispatcher()
        self.pipeline = pipeline
        self.database = database
        self.register_commands()

    def register_commands(self) -> None:
        self.dispatcher.message.register(self._ask, Command(CommandType.ASK.value))
        self.dispatcher.message.register(
            self._summarize, Command(CommandType.SUMMARIZE.value)
        )
        self.dispatcher.message.register(self._store_message, F.text | F.caption)

    def get_history(self, chat_id: ChatID) -> Any:
        return self.database.get_chat_history(chat_id)

    async def start(self) -> None:
        await self.dispatcher.start_polling(self.bot)

    async def stop(self) -> None:
        await self.dispatcher.stop_polling()
        await self.bot.session.close()

    async def _ask(self, message: TelegramMessage) -> None:
        command = self._to_command(message)
        response = await self._call_pipeline(self.pipeline.ask, command)
        await self._send_response(message, response)

    async def _summarize(self, message: TelegramMessage) -> None:
        command = self._to_command(message)
        response = await self._call_pipeline(self.pipeline.summarize, command)
        await self._send_response(message, response)

    async def _store_message(self, message: TelegramMessage) -> None:
        income = TelegramAdapter(message).to_income()
        if isinstance(income, Message):
            await self._call_pipeline(self.pipeline.push_history, income)

    @staticmethod
    def _to_command(message: TelegramMessage) -> IncomingCommand:
        income = TelegramAdapter(message).to_income()
        if not isinstance(income, IncomingCommand):
            raise ValueError("Expected a Telegram command")
        return income

    @staticmethod
    async def _call_pipeline(handler: Any, income: Any) -> Any:
        result = handler(income)
        if inspect.isawaitable(result):
            return await result
        return result

    async def _send_response(self, message: TelegramMessage, response: Any) -> None:
        if response is None:
            return
        outcome = TelegramAdapter(message).to_outcome(str(response))
        await self.bot.send_message(**outcome)
