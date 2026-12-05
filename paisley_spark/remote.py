# SPDX-License-Identifier: GPL-3.0-only

"""Local Samsung TV communication."""

import ipaddress
import json
import os
import threading

from samsungtvws import SamsungTVWS

from pathlib import Path
from urllib.request import (
    build_opener,
    ProxyHandler,
    HTTPRedirectHandler,
)

CONFIG_DIR = Path(
    os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config"
) / "paisley-spark"

CONFIG_FILE = CONFIG_DIR / "config.json"

LOCAL_NETWORKS = tuple(
    ipaddress.ip_network(network)
    for network in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")
)

KEYS = {
    "KEY_VOLUP", "KEY_VOLDOWN", "KEY_MUTE",
    "KEY_UP", "KEY_DOWN", "KEY_LEFT", "KEY_RIGHT",
    "KEY_ENTER", "KEY_RETURN", "KEY_EXIT",
    "KEY_MENU", "KEY_SOURCE", "KEY_POWER",
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def validate_host(host):
    if not isinstance(host, str):
        raise ValueError("An IPv4 address is required.")

    address = ipaddress.IPv4Address(host.strip())

    if not any(address in network for network in LOCAL_NETWORKS):
        raise ValueError("A private IPv4 address is required.")

    return str(address)


def prepare_config():
    CONFIG_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
    CONFIG_DIR.chmod(0o700)


def load_host():
    try:
        data = json.loads(CONFIG_FILE.read_text())
        return validate_host(data["host"])
    except (OSError, ValueError, KeyError, TypeError):
        return ""


def save_host(host):
    host = validate_host(host)
    prepare_config()
    CONFIG_FILE.write_text(json.dumps({"host": host}, indent=2))
    CONFIG_FILE.chmod(0o600)


def device_info(host):
    host = validate_host(host)
    opener = build_opener(ProxyHandler({}), NoRedirect())

    with opener.open(
        f"http://{host}:8001/api/v2/", timeout=5
    ) as response:
        payload = response.read(65537)

    if len(payload) > 65536:
        raise ValueError("Unexpected response size.")

    data = json.loads(payload)

    if not isinstance(data, dict):
        raise ValueError("Invalid device response.")

    device = data.get("device")

    if not isinstance(device, dict):
        raise ValueError("Invalid device information.")

    for field in ("name", "modelName", "PowerState"):
        if field in device and not isinstance(device[field], str):
            raise ValueError("Invalid device field.")

    if device.get("OS") != "Tizen":
        raise ValueError("Unsupported device.")

    return {
        "name": device.get("name", "Samsung TV"),
        "model": device.get("modelName", "Unknown"),
        "power": device.get("PowerState", "Unknown"),
    }


_client = None
_lock = threading.RLock()


def disconnect():
    global _client

    with _lock:
        if _client is not None:
            try:
                _client.close()
            finally:
                _client = None


def connect(host):
    global _client

    host = validate_host(host)
    prepare_config()

    with _lock:
        if _client is not None:
            if _client.host == host and _client.is_alive():
                return _client

            disconnect()

        token = CONFIG_DIR / f"{host}.token"

        os.environ["NO_PROXY"] = host
        os.environ["no_proxy"] = host

        client = SamsungTVWS(
            host=host,
            port=8002,
            name="Paisley Spark",
            token_file=str(token),
            timeout=10,
            key_press_delay=0.1,
        )

        try:
            client.open()
        except Exception:
            client.close()
            raise
        finally:
            if token.is_file():
                token.chmod(0o600)

        _client = client
        return _client


def send_key(host, key):
    if key not in KEYS:
        raise ValueError("Unsupported remote key.")

    with _lock:
        try:
            client = connect(host)
            client.send_key(key)
        except Exception:
            disconnect()
            raise
