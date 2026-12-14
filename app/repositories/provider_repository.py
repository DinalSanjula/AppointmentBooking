import asyncio
from abc import ABC, abstractmethod
from pathlib import Path

from app.models.provider import Provider


class ProviderRepository(ABC):

    @abstractmethod
    async def create(self, provider : Provider) -> Provider:
        pass

    @abstractmethod
    async def get_by_id(self, provider_id: str) -> Provider  | None:
        pass

    @abstractmethod
    async def get_all(self) -> list[Provider]:
        pass


class FileBasedProvideRepository(ProviderRepository):

    FILE_PATH = Path(__file__).resolve().parents[2]/"data"/"providers.txt"

    def __init__(self):
        self.lock = asyncio.Lock()

    async def get_by_id(self, provider_id: str) -> Provider | None:
        pass

    async def get_all(self) -> list[Provider]:
        pass

    async def create(self, provider: Provider) -> Provider:
        pass