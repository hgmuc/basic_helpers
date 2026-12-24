from typing import Any

import numpy as np
import numpy.typing as npt

type OsmAdminId = int
type OsmAdminIdStr = str


type FlexNumeric = int | float | np.floating
type CoordVal = float | int | np.floating
type MVal = FlexNumeric
type Coordinate = tuple[CoordVal, CoordVal] | list[CoordVal]
type CoordinateInt = tuple[int, int] | list[int]
type CoordinateM = tuple[FlexNumeric, FlexNumeric] | list[FlexNumeric]
type BBox = tuple[CoordVal, CoordVal, CoordVal, CoordVal] | list[CoordVal]
type BBoxInt = tuple[int, int, int, int] | list[int]
type BBoxM = tuple[MVal, MVal, MVal, MVal] | list[MVal]
type ElevInt = int
type Elev = int | float | np.floating

type Url = str

type ElevArr = npt.NDArray[np.integer[Any] | np.floating[Any]]

type OsmNodeId = int
type OsmWayId = int
type OsmRelatId = int
type OsmAreaId = int

type TagVal = str | int | None
type TagsDict = dict[str, TagVal]
