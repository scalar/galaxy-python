# File generated from our OpenAPI spec by Scalar. See README.md for details.

from __future__ import annotations

from . import (
    celestial_body,
    planet,
    new_planet_webhook_event,
    planet_list_response,
)
from .. import _compat

from .user import User as User
from .celestial_body import CelestialBody as CelestialBody
from .planet import Planet as Planet
from .user_param import UserParam as UserParam
from .planet_param import PlanetParam as PlanetParam
from .new_planet_webhook_event import NewPlanetWebhookEvent as NewPlanetWebhookEvent
from .parsed_webhook_event import ParsedWebhookEvent as ParsedWebhookEvent
from .planet_list_response import PlanetListResponse as PlanetListResponse
from .planet_list_params import PlanetListParams as PlanetListParams
from .planet_create_params import PlanetCreateParams as PlanetCreateParams
from .planet_update_params import PlanetUpdateParams as PlanetUpdateParams
from .planet_upload_image_response import PlanetUploadImageResponse as PlanetUploadImageResponse
from .planet_upload_image_params import PlanetUploadImageParams as PlanetUploadImageParams
from .celestial_body_create_response import CelestialBodyCreateResponse as CelestialBodyCreateResponse
from .celestial_body_create_params import CelestialBodyCreateParams as CelestialBodyCreateParams
from .authentication_create_user_params import AuthenticationCreateUserParams as AuthenticationCreateUserParams
from .authentication_create_token_response import AuthenticationCreateTokenResponse as AuthenticationCreateTokenResponse
from .authentication_create_token_params import AuthenticationCreateTokenParams as AuthenticationCreateTokenParams

# Rebuild the models that carry forward references only after every module is imported, so the
# names their annotations mention are all bound by the time the model schema is built.
if _compat.PYDANTIC_V1:
    celestial_body.SatelliteOrbit.update_forward_refs()  # type: ignore
    celestial_body.Satellite.update_forward_refs()  # type: ignore
    planet.Planet.update_forward_refs()  # type: ignore
    new_planet_webhook_event.NewPlanetWebhookEvent.update_forward_refs()  # type: ignore
    planet_list_response.PlanetListResponse.update_forward_refs()  # type: ignore
else:
    celestial_body.SatelliteOrbit.model_rebuild(_parent_namespace_depth=0)
    celestial_body.Satellite.model_rebuild(_parent_namespace_depth=0)
    planet.Planet.model_rebuild(_parent_namespace_depth=0)
    new_planet_webhook_event.NewPlanetWebhookEvent.model_rebuild(_parent_namespace_depth=0)
    planet_list_response.PlanetListResponse.model_rebuild(_parent_namespace_depth=0)
