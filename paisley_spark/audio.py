# SPDX-License-Identifier: GPL-3.0-only

"""Samsung TV audio control through UPnP RenderingControl."""

from urllib.request import (
    Request,
    build_opener,
    ProxyHandler,
    HTTPRedirectHandler,
)
from xml.etree import ElementTree

from .remote import validate_host

SERVICE = "urn:schemas-upnp-org:service:RenderingControl:1"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def request(host, action, arguments=""):
    host = validate_host(host)

    body = f"""
    <s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/">
      <s:Body>
        <u:{action} xmlns:u="{SERVICE}">
          <InstanceID>0</InstanceID>
          <Channel>Master</Channel>
          {arguments}
        </u:{action}>
      </s:Body>
    </s:Envelope>
    """

    req = Request(
        f"http://{host}:9197/upnp/control/RenderingControl1",
        data=body.encode("utf-8"),
        headers={
            "Content-Type": "text/xml; charset=utf-8",
            "SOAPAction": f'"{SERVICE}#{action}"',
        },
        method="POST",
    )

    opener = build_opener(ProxyHandler({}), NoRedirect())

    with opener.open(req, timeout=5) as response:
        payload = response.read(65537)

    if len(payload) > 65536:
        raise ValueError("Unexpected response size.")

    root = ElementTree.fromstring(payload)

    if not any(
        node.tag.split("}")[-1] == f"{action}Response"
        for node in root.iter()
    ):
        raise RuntimeError("Unexpected UPnP response.")

    return root


def extract(root, field):
    for node in root.iter():
        if node.tag.split("}")[-1] == field:
            return node.text

    raise ValueError(f"Missing response field: {field}")


def get_volume(host):
    value = int(extract(
        request(host, "GetVolume"),
        "CurrentVolume",
    ))

    if not 0 <= value <= 100:
        raise ValueError("Invalid volume.")

    return value


def set_volume(host, value):
    value = int(value)

    if not 0 <= value <= 100:
        raise ValueError("Volume must be between 0 and 100.")

    request(
        host,
        "SetVolume",
        f"<DesiredVolume>{value}</DesiredVolume>",
    )


def get_mute(host):
    value = extract(
        request(host, "GetMute"),
        "CurrentMute",
    )

    if value not in {"0", "1"}:
        raise ValueError("Invalid mute state.")

    return value == "1"


def set_mute(host, muted):
    request(
        host,
        "SetMute",
        f"<DesiredMute>{int(bool(muted))}</DesiredMute>",
    )


def get_state(host):
    return get_volume(host), get_mute(host)
