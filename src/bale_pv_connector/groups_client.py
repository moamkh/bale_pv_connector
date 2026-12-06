"""Group and channel RPCs for :mod:`bale.groups.v1.Groups`."""

import logging
from typing import Any, Dict, List, Optional

from .dialog_parser import parse_group
from .messaging_messages import GroupOutPeer, LoadGroupsRequest
from .protobuf_wire import ProtobufMessage, ProtobufParser
from .service_client import BaleServiceClient

logger = logging.getLogger("bale_pv_connector.groups")


class GetFullGroupRequest:
    """Request containing a GroupOutPeer with its optional access hash."""

    def __init__(self, group_id: int, access_hash: int = 0):
        self.group_id = group_id
        self.access_hash = access_hash

    def serialize(self) -> bytes:
        msg = ProtobufMessage()
        msg.add_message(1, GroupOutPeer(self.group_id, self.access_hash))
        return msg.serialize()


class BaleGroupsClient(BaleServiceClient):
    """Async client for group/channel listing and details."""

    SERVICE = "bale.groups.v1.Groups"

    async def load_groups(
        self,
        group_peers: Optional[List[Dict[str, int]]] = None,
    ) -> List[Dict[str, Any]]:
        """Load details for the supplied group/channel peers."""
        req = LoadGroupsRequest(group_peers or [])
        raw = await self.call("LoadGroups", req.serialize())
        groups: List[Dict[str, Any]] = []
        try:
            fields = ProtobufParser(raw).parse()
            for raw_group in fields.get(1, []):
                parsed = parse_group(raw_group) if isinstance(raw_group, bytes) else None
                if parsed:
                    groups.append(parsed)
        except Exception as exc:
            logger.warning("load_groups parse failed: %s", exc)
        return groups

    async def get_full_group(self, group_id: int, access_hash: int = 0) -> bytes:
        """Fetch full group details, preserving the peer access hash."""
        req = GetFullGroupRequest(group_id, access_hash)
        return await self.call("GetFullGroup", req.serialize())
