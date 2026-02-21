"""
并发锁服务 - 防止同一会话的并发生成请求
"""
import asyncio
from asyncio import Lock
from typing import Dict
from contextlib import asynccontextmanager


class SessionLockManager:
    """
    会话锁管理器

    使用内存锁（asyncio.Lock）防止同一会话的并发生成请求
    单实例应用足够，如需分布式可迁移到 Redis
    """

    def __init__(self):
        """初始化锁管理器"""
        self._locks: Dict[str, Lock] = {}

    def get_lock(self, session_id: str) -> Lock:
        """
        获取或创建会话锁

        Args:
            session_id: 会话 ID

        Returns:
            Lock: asyncio.Lock 对象
        """
        if session_id not in self._locks:
            self._locks[session_id] = Lock()
        return self._locks[session_id]

    def is_locked(self, session_id: str) -> bool:
        """
        检查会话是否被锁定

        Args:
            session_id: 会话 ID

        Returns:
            bool: 是否被锁定
        """
        lock = self._locks.get(session_id)
        return lock.locked() if lock else False

    def remove_lock(self, session_id: str) -> bool:
        """
        移除会话锁（用于清理）

        Args:
            session_id: 会话 ID

        Returns:
            bool: 是否移除成功
        """
        if session_id in self._locks:
            # 只有在锁未被占用时才能移除
            if not self._locks[session_id].locked():
                del self._locks[session_id]
                return True
        return False

    def cleanup_idle_locks(self, max_locks: int = 1000) -> int:
        """
        清理空闲锁（防止内存泄漏）

        Args:
            max_locks: 最大锁数量限制

        Returns:
            int: 清理的锁数量
        """
        if len(self._locks) <= max_locks:
            return 0

        # 移除未占用的锁
        to_remove = [
            session_id
            for session_id, lock in self._locks.items()
            if not lock.locked()
        ]

        for session_id in to_remove:
            del self._locks[session_id]

        return len(to_remove)

    @asynccontextmanager
    async def acquire_lock(self, session_id: str, timeout: float = None):
        """
        异步上下文管理器：自动获取和释放锁

        Args:
            session_id: 会话 ID
            timeout: 超时时间（秒），None 表示不超时

        Raises:
            TimeoutError: 获取锁超时

        Usage:
            ```python
            async with lock_manager.acquire_lock(session_id):
                # 执行需要锁定的操作
                ...
            ```
        """
        lock = self.get_lock(session_id)

        acquired = False
        try:
            if timeout:
                # 使用 wait_for 实现超时机制
                await asyncio.wait_for(lock.acquire(), timeout=timeout)
                acquired = True
            else:
                await lock.acquire()
                acquired = True

            yield lock

        except asyncio.TimeoutError:
            raise TimeoutError(f"会话 {session_id} 获取锁超时（{timeout}秒）")
        finally:
            if acquired:
                lock.release()

    def get_stats(self) -> Dict:
        """
        获取锁统计信息

        Returns:
            Dict: 统计数据
        """
        total_locks = len(self._locks)
        active_locks = sum(1 for lock in self._locks.values() if lock.locked())
        idle_locks = total_locks - active_locks

        return {
            "total_locks": total_locks,
            "active_locks": active_locks,
            "idle_locks": idle_locks
        }


# 全局单例
session_lock_manager = SessionLockManager()
