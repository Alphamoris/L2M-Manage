"""
Coordination module for L2M Manage.

This module provides coordination capabilities for server instances.
Ships with a local implementation for single-node deployments; plugins
can register alternative implementations (e.g. distributed coordinators
for multi-instance deployments).

Usage:
    from l2m_manage.server.coordinator import Coordinator, LocalCoordinator, Event

    # Single node mode (default)
    coordinator = LocalCoordinator(config)
    await coordinator.start()

    # Plugins may contribute distributed implementations via
    # the plugin system.
"""

from l2m_manage.server.coordinator.base import Coordinator, Event, EventType
from l2m_manage.server.coordinator.local import LocalCoordinator

__all__ = [
    'Coordinator',
    'Event',
    'EventType',
    'LocalCoordinator',
]

# Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md.
