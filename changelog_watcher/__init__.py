"""File change watcher that triggers documentation updates, notifications, and downstream builds when critical files are modified"""

from .core import ChangelogWatcher

__all__ = ["ChangelogWatcher"]
__version__ = "1.0.0"
