"""
PEIS Storage Engine Port Layer.

Die Storage-Verträge befinden sich ausschließlich im peis_core.
Dieses Modul stellt lediglich einen stabilen Importpunkt bereit.
"""

from peis_core.interfaces.storage_provider import StorageProvider

__all__ = [
    "StorageProvider"
]
