from __future__ import annotations

from typing import Any, Literal, NamedTuple, Protocol, TypedDict, runtime_checkable

import numpy as np
from shapely.geometry.base import BaseGeometry

from basic_helpers.config_pbf import FnamesValid
from basic_helpers.types_base import BBox, BBoxInt, FlexNumeric, OsmAreaId, OsmNodeId, OsmRelatId, OsmWayId, TagVal

# from .config_reg_code import BBoxInt, BBox
# from osmium import Node, Way, Relation, Area


type OsmNodesList = list[list[float | np.floating]]

type OsmHighway = Literal[
    "bridleway",
    "bus_stop",
    "construction",
    "corridor",
    "crossing",
    "cycleway",
    "elevator",
    "emergency_bay",
    "escape",
    "ferry",
    "footway",
    "ladder",
    "living_street",
    "motorway",
    "motorway_link",
    "path",
    "pedestrian",
    "platform",
    "primary",
    "primary_link",
    "proposed",
    "raceway",
    "razed",
    "residential",
    "rest_area",
    "road",
    "secondary",
    "secondary_link",
    "service",
    "services",
    "shuttle_bus",
    "shuttle_train",
    "steps",
    "tertiary",
    "tertiary_link",
    "track",
    "trail",
    "trunk",
    "trunk_link",
    "unclassified",
    "via_ferrata",
    "parking_aisle",
    "driveway",
]

type OsmAccess = Literal[
    "Yes",
    "bwd",
    "construction",
    "customers",
    "customers;private",
    "customer",
    "delivery",
    "designated",
    "destination",
    "discouraged",
    "emergency",
    "employees",
    "forestry",
    "fwd",
    "impassable",
    "limited",
    "military",
    "no",
    "official",
    "passable",
    "permissive",
    "private",
    "private;customers",
    "students",
    "use_sidepath",
    "yes",
    "allowed",
]

type OsmMtbScale = Literal[
    "0",
    "0+",
    "0-",
    "1",
    "1+",
    "1-",
    "2",
    "2+",
    "2-",
    "3",
    "3+",
    "3-",
    "4",
    "4+",
    "4-",
    "5",
    "5+",
    "5-",
    "6",
    "6+",
    "6-",
    0,
    1,
    2,
    3,
    4,
    5,
    6,
]
type OsmMtbScaleSVal = Literal["s0", "s1", "s2", "s3", "s4", "s5", "s6"]

type OsmLocalityTag = Literal[
    "allotment",
    "archipelago",
    "borough",
    "city",
    "city_block",
    "farm",
    "hamlet",
    "island",
    "islet",
    "isolated_dwelling",
    "locality",
    "municipality",
    "neighbourhood",
    "plot",
    "quarter",
    "square",
    "suburb",
    "town",
    "village",
]

type OsmSmoothness = Literal[
    "average",
    "bad",
    "bon",
    "catastrophic",
    "excelent",
    "excellent",
    "fair",
    "fine",
    "good",
    "grass",
    "high_clearance",
    "horrible",
    "impassable",
    "intermediate",
    "mediocre",
    "medium",
    "moderate",
    "moyen",
    "off_road_wheels",
    "ok",
    "p",
    "perfect",
    "poor",
    "reasonable",
    "robust_wheels",
    "rough",
    "smooth",
    "specialized_off_road_wheels",
    "terrible",
    "thin_rollers",
    "thin_wheels",
    "uneven",
    "unpaved",
    "very_bad",
    "very bad",
    "very_good",
    "very_horrible",
    "very horrible",
    "yes",
]

type OsmTrailVisibility = Literal[
    "bad",
    "check",
    "excellent",
    "excellent/good",
    "exellent",
    "fair",
    "good",
    "gut",
    "horrible",
    "intermediate",
    "intermittant",
    "intermittent",
    "medium",
    "moderate",
    "no",
    "none",
    "ok",
    "terrible",
    "very_bad",
    "very_good",
    "very_horrible",
    "y",
    "yes",
]


type OsmBridgeLayers = Literal[1, 2, 3, 4, 5, "1", "2", "3", "4", "5", "+1", "+2", "+3", "+4", "+5"]

type BicycleRestrictions = Literal["dismount", "separate", "use_sidepath", "share_sidewalk"]
type ExtraAccess = Literal["agriforest"]
type ExtraHighways = Literal["ftwy", "crossing", "train", "bus"]
type LiftHighways = Literal["gondola", "funicular", "chair_lift", "zip_line", "mixed_lift", "cable_car"]

type HikeSurface = Literal[
    "asphalt",
    "forest_soil",
    "grass",
    "gravel/sand",
    "ground/dirt",
    "ground/dirt/grass",
    "ground/grass",
    "ground/gravel",
    "ground/rocks",
    "ground/roots",
    "metal",
    "paved/concrete",
    "plastic/rubber",
    "rocks",
    "rubble",
    "salt",
    "scrub",
    "snow/ice",
    "stone/cobblestone",
    "timber",
    "wood",
    "rock",
    "other/unknown",
]

type RoadSurface = Literal[
    "asphalt",
    "gravel/sand",
    "ground/dirt/grass",
    "metal",
    "paved/concrete",
    "plastic/rubber",
    "rocks",
    "rubble",
    "scrub",
    "stone/cobblestone",
    "timber",
    "wood",
    "rock",
    "other/unknown",
]

type Quality = Literal[
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    23,
    24,
    25,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
    42,
    44,
    45,
    46,
    49,
    50,
    51,
    52,
    55,
    56,
    59,
    60,
    66,
    69,
    70,
    80,
    90,
    91,
    92,
    95,
    96,
    97,
    100,
    101,
    102,
    103,
    104,
    105,
    106,
    107,
    108,
    109,
    110,
    112,
    115,
    118,
    120,
    121,
    122,
    123,
    124,
    125,
    126,
    127,
    128,
    129,
    130,
    131,
    132,
    135,
    136,
    140,
    141,
    142,
    143,
    150,
    155,
    156,
    157,
    158,
    159,
    190,
    197,
    198,
    199,
    999,
]

type ValidSmoothness = Literal[
    "bad", "excellent", "good", "horrible", "impassable", "intermediate", "very_bad", "very_good", "very_horrible"
]

type CellOsmWayId = str
type CellOsmAreaId = str
type CellOsmRelatId = str

type SubcellKey = Literal[
    "00",
    "01",
    "02",
    "03",
    "04",
    "05",
    "06",
    "07",
    "08",
    "09",
    "10",
    "11",
    "12",
    "13",
    "14",
    "15",
    "16",
    "17",
    "18",
    "19",
    "20",
    "21",
    "22",
    "23",
    "24",
    "25",
    "26",
    "27",
    "28",
    "29",
    "30",
    "31",
    "32",
    "33",
    "34",
    "35",
    "36",
    "37",
    "38",
    "39",
    "40",
    "41",
    "42",
    "43",
    "44",
    "45",
    "46",
    "47",
    "48",
    "49",
    "50",
    "51",
    "52",
    "53",
    "54",
    "55",
    "56",
    "57",
    "58",
    "59",
    "60",
    "61",
    "62",
    "63",
    "64",
    "65",
    "66",
    "67",
    "68",
    "69",
    "70",
    "71",
    "72",
    "73",
    "74",
    "75",
    "76",
    "77",
    "78",
    "79",
    "80",
    "81",
    "82",
    "83",
    "84",
    "85",
    "86",
    "87",
    "88",
    "89",
    "90",
    "91",
    "92",
    "93",
    "94",
    "95",
    "96",
    "97",
    "98",
    "99",
]

type SpecialKey = Literal["cells", "bbox", "ids", -1]
type CellKey = str

type SurfaceDictType = dict[str, RoadSurface | HikeSurface]

type tagset_id = int
type name = str | None
type name_de = str | None
type name_en = str | None
type code = str | None
type lat = int | float | np.floating
type lon = int | float | np.floating
type addr_city = str | None
type wikipedia = str | None
type website = str | None
type description = str | None
type heritage = str | None
type radius = float | None


type Role = str | None

type railway_type = str
type waterway_type = str
type highway_type = str
type is_tunnel = bool
type is_bridge = bool
type is_intermittent = bool

type WaterwayRelatType = tuple[waterway_type, name, name_de, OsmRelatId] | tuple[waterway_type, name, name_de, OsmRelatId, Role]

type lanes = int | str | None
type maxspeed = int | str | None
type oneway = str | None
type scenic = str | None
type scenic_road_ids = list[int]

type landuse = str
type leisure = str
type swimming = str | None
type nat_reserve_type = str
type otype = str
type wetland_type = str
type water_type = str
type natural = str


type WghtFct = float | np.floating
# AreaTagsDict = Dict[str, Union[OsmAreaId | TagVal | BBox | int | tuple[int, int] | BaseGeometry | MultiPolygon]]

type PeakTS = tuple[Literal["peak"]] | tuple[Literal["peak"], str, str]
type LocPlaceTS = tuple[Literal["locality"], Literal["place"], str]
type VolcanoTS = tuple[Literal["volcano"], str | None, str | None]
type MtnPassTS = tuple[Literal["mountain_pass"], Literal["mountain_pass"], Literal["mountain_pass"]]
type BarrierTS = tuple[Literal["barrier_node"], Literal["barrier"], str | None, int, int]

# LocFerryTS = tuple[Literal['locality'], Literal['ferry'], str | None, str | None, str | None, str | None]
type LocFerryTS = tuple[Literal["locality"], Literal["ferry"], Literal["ferry_terminal"], TagVal, TagVal, TagVal]
# LocRailwayTS = tuple[Literal['locality'], Literal['railway'], str | None, str | None, str | None, str | None]
type LocRailwayTS = tuple[Literal["locality"], Literal["railway"], TagVal, Literal["yes", "no"], TagVal, TagVal]

type TourismTypeTS = tuple[Literal["tourism"], Literal["tourism_type"], str | None, str | None, str | None, str | None]
type TourismBuildingTS = tuple[Literal["tourism"], Literal["building_type"], str | None, str | None, str | None, str | None]
type TourismHistoricTS = tuple[Literal["tourism"], Literal["historic_type"], str | None, str | None, str | None, str | None]
type TourismAmenityTS = tuple[Literal["tourism"], Literal["amenity_type"], str | None, str | None, str | None, str | None, str | None]
type TourismParkingTS = tuple[Literal["tourism"], Literal["parking"], str | None, str | None, str | None, str | None, str | None]
type TourismBikeCharTS = tuple[Literal["tourism"], Literal["bicycle_charging"], str | None, str | None, str | None, str | None, str | None]
type TourismBikeRentTS = tuple[Literal["tourism"], Literal["bicycle_rental"], str | None, str | None, str | None, str | None, str | None]
type TourismSwimmingTS = tuple[
    Literal["tourism"], Literal["swimming"], str | None, str | None, str | None, str | None, str | None, str | None
]


type GuidepostTS = tuple[
    Literal["guidepost_node"], Literal["guidepost"], str | None, str | None, str | None, str | None, str | None, str | None
]

type TourismTagset = (
    TourismTypeTS
    | TourismBuildingTS
    | TourismAmenityTS
    | TourismHistoricTS
    | TourismParkingTS
    | TourismBikeCharTS
    | TourismBikeRentTS
    | TourismSwimmingTS
)
type NodesTagset = PeakTS | VolcanoTS | MtnPassTS | BarrierTS | LocPlaceTS | LocFerryTS | LocRailwayTS | GuidepostTS | TourismTagset
type NodesTagsetId = int
type WayTagset = tuple[
    Quality,
    OsmHighway,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    OsmAccess,
    TagVal,
    RoadSurface,
    TagVal,
    ValidSmoothness,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
]
type WayTagsetId = int
type CWTagset = tuple[
    TagVal,
    TagVal,
    TagVal,
    RoadSurface,
    ValidSmoothness,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    RoadSurface,
    ValidSmoothness,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    RoadSurface,
    ValidSmoothness,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
]
type CWTagsetId = int
type HikeTagset = tuple[
    Quality,
    Quality,
    TagVal,
    HikeSurface,
    ValidSmoothness,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
]
type HikeTagsetId = int

type FeatTagset = tuple[TagVal, ...]
type FeatTagsetId = int

type TagsetId = WayTagsetId | CWTagsetId | HikeTagsetId | NodesTagsetId | FeatTagsetId | int
type TagsetKey = NodesTagset | WayTagset | CWTagset | HikeTagset | FeatTagset | Literal[-1]
# Generic code example with definition of TypeVars
type TagsetDict = dict[TagsetKey, TagsetId]

type RevTagsetDict = dict[TagsetId, TagsetKey]
type RevHikeTagsetVals = tuple[
    Quality,
    Quality,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    TagVal,
    HikeSurface,
    ValidSmoothness,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
]


type TagsetCombiId = int
type TagsetCombiDict = dict[tuple[WayTagsetId, CWTagsetId] | Literal[-1], TagsetCombiId]
type RevTagsetCombiVals = tuple[
    WayTagsetId,
    CWTagsetId,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    WghtFct,
    Quality,
    OsmHighway,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
    TagVal,
]
type RevTagsetCombiDict = dict[TagsetCombiId, RevTagsetCombiVals]

type EmptyCellStructDict = dict[SpecialKey, dict[CellKey, dict[SubcellKey, set[int]]]]


type WaysTuple = tuple[OsmNodeId, OsmNodeId, TagsetCombiId, HikeTagsetId, name, OsmNodesList]


class InnerData(TypedDict):
    """The innermost schema containing c, w, and n."""

    c: dict[FnamesValid, set[OsmWayId]]
    w: dict[OsmWayId, WaysTuple]
    n: dict[OsmNodeId, Any]  # Keep as Any or specific if n grows


# SubcellCDict = dict[Literal['c'], dict[FnamesValid, set[OsmWayId]]]
# SubcellWDict = dict[Literal['w'], dict[OsmWayId, WaysTuple]]
# SubcellNDict = dict[Literal['n'], dict]
# SubcellDataDict = dict[SubcellKey, dict[Literal['c', 'w', 'n'], dict[FnamesValid, set[OsmWayId]] | dict[OsmWayId, WaysTuple]]]
type SubcellDataDict = dict[SubcellKey, InnerData]
type CellDataDict = dict[CellKey, SubcellDataDict]

type LocalityNodesTuple = tuple[tagset_id, name, name_de, name_en, lat, lon, addr_city, wikipedia, website, description, heritage, radius]
type LocalityNodesDict = dict[SpecialKey | int, dict[CellKey, dict[SubcellKey, set[int]]] | LocalityNodesTuple]
type LocalityNodesObj = LocalityNodesDict | EmptyCellStructDict


type TourismNodesTuple = tuple[tagset_id, name, name_de, name_en, lat, lon, addr_city, wikipedia, website, description, heritage, radius]
type TourismNodesDict = dict[SpecialKey | int, dict[CellKey, dict[SubcellKey, set[int]]] | TourismNodesTuple]
type TourismNodesObj = TourismNodesDict | EmptyCellStructDict


# TourismNodesDataTuple: TypeAlias = tuple[
#   tagset_id, name, name_de, name_en, lat, lon, addr_city, wikipedia, website, description, heritage]
# TourismNodesDataDict: TypeAlias = Dict[SpecialKey | OsmNodeId, Dict[CellKey, Dict[SubcellKey, set[int]]] | TourismNodesDataTuple]

#        tourism_area_dict[id] = (name, name_de, name_en, addr_city, wikipedia, website, heritage, *tagset, poly)
# T = TypeVar("T")  # This will represent your Tagset
type TourismAreasTupleLong[T] = tuple[name, name_de, name_en, addr_city, wikipedia, website, heritage, T, BaseGeometry]
type TourismAreasTupleShort[T] = tuple[name, name_de, name_en, addr_city, T, BaseGeometry]
type TourismAreasBBoxList = list[set[tuple[OsmAreaId | CellOsmAreaId, FlexNumeric, FlexNumeric, FlexNumeric, BBoxInt]]]
type TourismAreasDict = dict[SpecialKey | int | CellOsmAreaId, TourismAreasBBoxList | TourismAreasTupleLong[TourismTagset]]
type TourismMergedDict = dict[SpecialKey | int | CellOsmAreaId | OsmNodeId, TourismAreasBBoxList | TourismAreasTupleShort[TourismTagset]]
#         tourism_area_dict[-1].append((id, w, h, poly_area_m2, bbox))
type TourismAreasObj = TourismAreasDict | EmptyCellStructDict


# A generic "Template" for your OSM rows
# This says: "A tuple that starts with 7 strings, ends with Geometry,
# and has 'T' (the tagset) in the middle."
type TourismRowTemplate[T] = tuple[name, name_de, name_en, addr_city, wikipedia, website, heritage, T, BaseGeometry]

# Now the dictionary is much cleaner:
# Mypy will check that whatever you put in 'tagset' matches 'TourismTagset'
type TourismAreaDict = dict[OsmAreaId, TourismRowTemplate[TourismTagset]]

# Similarly for the general area:
type AreaRowTemplate[T] = tuple[name, name_de, name_en, addr_city, T, BaseGeometry]
type AreaDict = dict[OsmAreaId, AreaRowTemplate[TourismTagset]]

# class Tourism
# TourismAreasTuple: TypeAlias = tuple[name, name_de, name_en, addr_city, wikipedia, website, heritage, BaseGeometry]


type Lvl1AreaTypes = Literal[
    "forest", "meadows", "farmland", "residential", "plantation", "industrial", "water", "geology", "park", "nature_reserve", "wetland"
]


@runtime_checkable
class AreaPayload(Protocol):
    # Base structure for what all items in the queue must share
    key: FnamesValid
    id: OsmAreaId
    area_type: Lvl1AreaTypes
    w: int
    h: int
    area_m2: int
    bbox: BBox
    # The 'tail' can be anything


class LanduseRecord(NamedTuple):
    # Header (Common)
    key: FnamesValid
    id: OsmAreaId
    area_type: Lvl1AreaTypes
    w: int
    h: int
    area_m2: int
    bbox: BBox
    # Tail (Specific)
    name: str
    landuse: str
    geometry: BaseGeometry


class LeisureRecord(NamedTuple):
    # Header (Common)
    key: FnamesValid
    id: OsmAreaId
    area_type: Lvl1AreaTypes
    w: int
    h: int
    area_m2: int
    bbox: BBox
    # Tail (Specific)
    name: str
    name_de: str | None
    leisure: str
    swimming: str | None
    wikipedia: str | None
    geometry: BaseGeometry


class WetlandRecord(NamedTuple):
    # Header (Common)
    key: FnamesValid
    id: OsmAreaId
    area_type: Lvl1AreaTypes
    w: int
    h: int
    area_m2: int
    bbox: BBox
    # Tail (Specific)
    name: str
    name_de: str | None
    leisure: str
    otype: str
    wetland_type: str | None
    wikipedia: str | None
    geometry: BaseGeometry


class NatureReserveRecord(NamedTuple):
    # Header (Common)
    key: FnamesValid
    id: OsmAreaId
    area_type: Lvl1AreaTypes
    w: int
    h: int
    area_m2: int
    bbox: BBox
    # Tail (Specific)
    name: str
    name_de: str | None
    leisure: str
    nat_reserve_type: str
    wikipedia: str | None
    geometry: BaseGeometry


class WaterRecord(NamedTuple):
    # Header (Common)
    key: FnamesValid
    id: OsmAreaId
    area_type: Lvl1AreaTypes
    w: int
    h: int
    area_m2: int
    bbox: BBox
    # Tail (Specific)
    name: str
    name_de: str | None
    water_type: str
    wikipedia: str | None
    geometry: BaseGeometry


class NaturalRecord(NamedTuple):
    # Header (Common)
    key: FnamesValid
    id: OsmAreaId
    area_type: Lvl1AreaTypes
    w: int
    h: int
    area_m2: int
    bbox: BBox
    # Tail (Specific)
    name: str
    name_de: str | None
    natural: str
    wikipedia: str | None
    geometry: BaseGeometry


type LanduseType = tuple[name, landuse, BaseGeometry]
type LeisureType = tuple[name, name_de, leisure, swimming, wikipedia, BaseGeometry]
type NatureReserveType = tuple[name, name_de, leisure, nat_reserve_type, wikipedia, BaseGeometry]
type WetlandType = tuple[name, name_de, leisure, otype, wetland_type, wikipedia, BaseGeometry]
type WaterType = tuple[name, name_de, water_type, wikipedia, BaseGeometry]
type NaturalType = tuple[name, name_de, natural, wikipedia, BaseGeometry]
type ResidentialLocType = tuple[name, otype, OsmLocalityTag | None | Literal["residential"], int, int, int, BaseGeometry]

type WaterDict = dict[SpecialKey | int, dict[CellKey, dict[SubcellKey, set[int]]] | WaterType]


type LanduseDataTuple = LanduseType | NaturalType | WaterType | LeisureType | NatureReserveType | WetlandType | ResidentialLocType
type LanduseBboxTuple = tuple[OsmAreaId, int, int, int, BBox]
type LanduseAreaDict = dict[SpecialKey | OsmAreaId | CellOsmAreaId, list[LanduseBboxTuple] | LanduseDataTuple]
type LanduseDataDict = dict[Lvl1AreaTypes, LanduseAreaDict]

type LanduseMeta = tuple[name, landuse]
type LeisureMeta = tuple[name, name_de, leisure, swimming, wikipedia]
type NatureReserveMeta = tuple[name, name_de, leisure, nat_reserve_type, wikipedia]
type WetlandMeta = tuple[name, name_de, leisure, otype, wetland_type, wikipedia]
type WaterMeta = tuple[name, name_de, water_type, wikipedia]
type NaturalMeta = tuple[name, name_de, natural, wikipedia]

type LanduseMetaTuple = LanduseMeta | NaturalMeta | WaterMeta | LeisureMeta | NatureReserveMeta | WetlandMeta


type HighwaysTuple = tuple[highway_type, name, lanes, maxspeed, oneway, is_tunnel, scenic, scenic_road_ids, OsmNodesList]
type HighwaysDict = dict[SpecialKey | int, dict[CellKey, dict[SubcellKey, set[int]]] | HighwaysTuple]
type HighwaysObj = HighwaysDict | EmptyCellStructDict

type RailwaysTuple = tuple[railway_type, name, is_tunnel, is_bridge, OsmNodesList]
type RailwaysDict = dict[SpecialKey | int, dict[CellKey, dict[SubcellKey, set[int]]] | RailwaysTuple]
type RailwaysObj = RailwaysDict | EmptyCellStructDict

type WaterwaysTuple = tuple[waterway_type, name, name_de, is_tunnel, is_intermittent, OsmNodesList]
type WaterwaysDict = dict[SpecialKey | int, dict[CellKey, dict[SubcellKey, set[int]]] | WaterwaysTuple]
type WaterwaysObj = WaterwaysDict | EmptyCellStructDict

type WaysDataDict = WaterwaysDict | RailwaysDict | HighwaysDict

type WaterwaysMeta = tuple[waterway_type, name, name_de, is_tunnel, is_intermittent, OsmNodesList]
type HighwaysMeta = tuple[highway_type, name, lanes, maxspeed, oneway, is_tunnel, scenic, scenic_road_ids, OsmNodesList]
type RailwaysMeta = tuple[railway_type, name, is_tunnel, is_bridge, OsmNodesList]

type WaysMetaTuple = WaterwaysMeta | HighwaysMeta | RailwaysMeta


type CoastlineTuple = tuple[name, OsmNodesList]
