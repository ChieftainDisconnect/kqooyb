# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Unified Multi-Broker / Multi-Exchange Adapter Package."""

from trading.brokers.base import (
    BaseBrokerAdapter,
    BrokerAdapterError,
    BrokerBalance,
    BrokerHealth,
    BrokerPosition,
    OrderAck,
    OrderRequest,
)
from trading.brokers.registry import BROKER_CATALOG, create_broker_adapter

__all__ = [
    "BaseBrokerAdapter",
    "BrokerAdapterError",
    "BrokerBalance",
    "BrokerHealth",
    "BrokerPosition",
    "OrderAck",
    "OrderRequest",
    "BROKER_CATALOG",
    "create_broker_adapter",
]
