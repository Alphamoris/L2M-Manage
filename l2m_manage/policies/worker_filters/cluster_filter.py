import logging
from typing import List, Tuple
from l2m_manage.policies.base import WorkerFilter
from l2m_manage.schemas.models import Model
from l2m_manage.schemas.workers import Worker

logger = logging.getLogger(__name__)


class ClusterFilter(WorkerFilter):
    def __init__(self, model: Model):
        self._model = model

    async def filter(self, workers: List[Worker]) -> Tuple[List[Worker], List[str]]:
        """
        Filter the workers with the cluster selector.
        """
        if not hasattr(self._model, "cluster_id"):
            return workers, []
        candidates = []
        for worker in workers:
            if worker.cluster_id != self._model.cluster_id:
                continue

            candidates.append(worker)

        return candidates, [
            f"Matched {len(candidates)} {'worker' if len(candidates) == 1 else 'workers'} by cluster selector."
        ]

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
