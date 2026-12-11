# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Iterable, Optional, Union
from datetime import datetime
from typing_extensions import Annotated, Literal, Required, TypedDict
from .._types import SequenceNotStr

from .._utils import PropertyInfo

from .user_param import UserParam

__all__ = [
    "PlanetCreateParams",
    "PhysicalProperties",
    "PhysicalPropertiesTemperature",
    "Atmosphere",
    "Satellite",
    "SatelliteOrbit",
]


class PlanetCreateParams(TypedDict, total=False):
    name: Required[str]

    description: Optional[str]

    type: Literal["terrestrial", "gas_giant", "ice_giant", "dwarf", "super_earth"]

    habitability_index: Annotated[float, PropertyInfo(alias="habitabilityIndex")]
    """A score from 0 to 1 indicating potential habitability"""

    physical_properties: Annotated[PhysicalProperties, PropertyInfo(alias="physicalProperties")]

    atmosphere: Iterable[Atmosphere]
    """Atmospheric composition"""

    discovered_at: Annotated[Union[str, datetime], PropertyInfo(alias="discoveredAt", format="iso8601")]

    image: Optional[str]

    satellites: Iterable[Satellite]

    creator: UserParam
    """A user"""

    tags: SequenceNotStr[str]

    success_callback_url: Annotated[str, PropertyInfo(alias="successCallbackUrl")]
    """URL which gets invoked upon a successful operation"""

    failure_callback_url: Annotated[str, PropertyInfo(alias="failureCallbackUrl")]
    """URL which gets invoked upon a failed operation"""


class SatelliteOrbit(TypedDict, total=False):
    planet: "PlanetParam"
    """A planet in the Scalar Galaxy"""

    orbital_period: Annotated[float, PropertyInfo(alias="orbitalPeriod")]
    """Orbital period in Earth days"""

    distance: float
    """Average distance from the planet in kilometers"""


class Satellite(TypedDict, total=False):
    """Every satellite in the Scalar Galaxy"""

    name: Required[str]

    description: Optional[str]

    diameter: float
    """Diameter in kilometers"""

    type: Literal["moon", "asteroid", "comet"]

    orbit: SatelliteOrbit


class Atmosphere(TypedDict, total=False):
    compound: str

    percentage: float


class PhysicalPropertiesTemperature(TypedDict, total=False):
    min: float
    """Minimum temperature in Kelvin"""

    max: float
    """Maximum temperature in Kelvin"""

    average: float
    """Average temperature in Kelvin"""


class PhysicalProperties(TypedDict, total=False):
    mass: float
    """Mass in Earth masses (must be greater than 0)"""

    radius: float
    """Radius in Earth radii (must be greater than 0)"""

    gravity: float
    """Surface gravity in Earth g"""

    temperature: PhysicalPropertiesTemperature


from .planet_param import PlanetParam
