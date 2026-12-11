# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from typing import Optional, Union
from typing_extensions import Annotated, Literal, TypeAlias

from .._utils import PropertyInfo
from .._models import BaseModel

from .planet import Planet

__all__ = ["CelestialBody", "Satellite", "SatelliteOrbit"]


class SatelliteOrbit(BaseModel):
    planet: Optional[Planet] = None
    """A planet in the Scalar Galaxy"""

    orbitalPeriod: Optional[float] = None
    """Orbital period in Earth days"""

    distance: Optional[float] = None
    """Average distance from the planet in kilometers"""


class Satellite(BaseModel):
    id: Optional[int] = None

    name: str

    description: Optional[str] = None

    diameter: Optional[float] = None
    """Diameter in kilometers"""

    type: Optional[Literal["moon", "asteroid", "comet"]] = None

    orbit: Optional[SatelliteOrbit] = None


CelestialBody: TypeAlias = Annotated[Union[Planet, Satellite], PropertyInfo(discriminator="type")]
