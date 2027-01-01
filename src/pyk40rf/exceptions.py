"""Error taxonomy for :mod:`pyk40rf`."""

from __future__ import annotations

__all__ = [
    "K40AuthError",
    "K40ConnectionError",
    "K40Error",
    "K40ForbiddenError",
    "K40InactiveError",
    "K40NotFoundError",
    "K40ProximityError",
    "K40ResponseError",
    "K40UnreadableError",
]


class K40Error(Exception):
    """Base class for every error raised by this library."""


class K40ConnectionError(K40Error):
    """The gateway could not be reached, or the transport failed."""


class K40AuthError(K40Error):
    """Credentials or bearer token were rejected (HTTP 401/403)."""


class K40ProximityError(K40AuthError):
    """Token request refused because physical proximity was not proven.

    The gateway answers HTTP 412 ``physical_proximity_unproven`` unless both
    conditions hold: the WLAN + radio buttons were pressed within the last few
    minutes, and the request originates from the gateway's own subnet.
    """


class K40ForbiddenError(K40Error):
    """The gateway refused this resource (HTTP 403).

    Deliberately *not* an :class:`K40AuthError`. The gateway answers 403 for
    paths it will not serve to anyone -- a resource outside the published
    specification, for instance -- while a token it no longer accepts gets a
    401. Treating the two alike lets one refused resource among hundreds look
    like a revoked token and take the whole connection down.
    """


class K40NotFoundError(K40Error):
    """The resource does not exist on this installation (HTTP 404).

    Expected during discovery: the API spec declares ids for every possible
    installation (``hs1``-``hs6``, ``hc1``-``hc4``, ...), and a given device
    only implements a subset.
    """


class K40ResponseError(K40Error):
    """The gateway answered with something this client cannot interpret."""


class K40InactiveError(K40ResponseError):
    """The resource exists, but not in the current configuration (HTTP 409).

    Seen on ``/system/variableTariff/*``: with the variable tariff switched
    off, or paused for hot water alone, the gateway answers 409 for the values
    that have no meaning in that state. Like a 404 it says something about one
    path only, so a batch read skips it.
    """


class K40UnreadableError(K40ResponseError):
    """The body itself is unparseable, whatever the client does with it.

    Kept apart from the rest of :class:`K40ResponseError` because it is a
    property of one resource and never of the conversation: an HTTP 500 may
    well mean the gateway is in trouble, but a field carrying raw bytes inside
    a JSON string will read that way on every poll, forever. A batch read skips
    such a path and keeps the others; see :meth:`K40Client.async_get_many`.
    """
