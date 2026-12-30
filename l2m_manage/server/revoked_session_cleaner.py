import asyncio
import logging

from l2m_manage.server.services import RevokedSessionService

logger = logging.getLogger(__name__)


class RevokedSessionCleaner:
    """Periodically remove expired entries from ``revoked_sessions``."""

    def __init__(self, interval: int = 3600):
        """
        Args:
            interval: Cleanup interval in seconds.
        """
        self._interval = interval

    async def start(self):
        while True:
            await asyncio.sleep(self._interval)
            try:
                await self.cleanup_once()
            except Exception as e:
                logger.error(f"Failed to cleanup expired revoked sessions: {e}")

    async def cleanup_once(self) -> int:
        return await RevokedSessionService().cleanup_expired()

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
