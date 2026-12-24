import multiprocessing.queues as mpq
import queue
from typing import Any, Literal

from basic_helpers.config_pbf import FnamesValid
from basic_helpers.config_reg_code import RegCode
from basic_helpers.typed_dict_classes import Code2AdminIdsDict, UrbIdxAreaTracker
from basic_helpers.types_base import OsmAdminId
from basic_helpers.types_osm import CellDataDict, CellKey, Lvl1AreaTypes, OsmNodeId, OsmRelatId, OsmWayId, SpecialKey, WaysTuple

type MapDictType = dict[str, dict[str, str | int | None]]

type SuperRouteType = dict[OsmRelatId, dict[str, str | int | None]]
type SRDictType = dict[OsmRelatId, dict[str, str | None | dict[OsmRelatId, tuple[int, str | None]]]]
type RouteDictType = dict  # bleibt leer
type RouteNodesType = dict[OsmNodeId, list[dict[str, str | OsmRelatId | None]]]
type RouteWaysType = dict[FnamesValid, dict[OsmWayId, list[dict[str, str | int | OsmRelatId | None]]]]
type RDWaysSet = set[OsmWayId]
type RteWaysTuple = tuple[RouteWaysType, RDWaysSet, RouteWaysType | None, RouteWaysType | None, dict | None]

type RelatRelWaysType = dict[OsmRelatId | Literal[-1], Any] | None
type RegionDataType = dict[Literal["c", "names", "w"], dict[int | FnamesValid, Any]] | None
type CoastalWaterType = dict[Literal["c", "names", "w"], dict[int | FnamesValid, Any]] | None

type Lvl1RelatTypes = Literal[
    "waterway", "highway", "railway", "route", "superroute", "region", "hiking_route", "hiking_superroute", "mtb_route", "mtb_superroute"
]

type Lvl1WayTypes = Literal["railway", "road", "waterway", "cycling", "tourism", "treerow", "region", "coastline"]
type Lvl1NodeTypes = Literal["locality", "tourism"]

type AdminLvlKeys = Literal["adm4", "adm5", "adm6", "adm7", "adm8", "adm9", "adm10"]

type UrbanityIdxDict = dict[CellKey | RegCode, dict[Lvl1AreaTypes, UrbIdxAreaTracker]]

type DestsDict = dict[int, dict[str, tuple[int, str]]]


type Code2AdminRegCodeData = dict[AdminLvlKeys, list[OsmAdminId]]
type Code2AdminDict = dict[SpecialKey | RegCode, Code2AdminIdsDict | Code2AdminRegCodeData]

type QDictData = dict[OsmWayId, WaysTuple]
type QDictType = dict[FnamesValid, QDictData]
type WaysDataDictType = dict[FnamesValid, CellDataDict]

type LocalQueueDefDict = dict[Lvl1WayTypes | Lvl1NodeTypes, queue.Queue]
type SharedQueueDefDict = dict[str, mpq.Queue]
