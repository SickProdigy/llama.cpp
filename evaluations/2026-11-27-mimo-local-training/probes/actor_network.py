"""Operator-owned outbound bridge lifecycle for an isolated actor.

The caller attaches the actor to this bridge and its separate scoped MCP network.
This tracks ownership and cleanup; it does not implement an outbound host filter.
"""
import re


def create_outbound_network(episode, name):
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", name):
        raise ValueError("Invalid owned network name")
    if name in episode.networks:
        raise ValueError("Refusing to reuse an already registered network")
    episode.save("outbound-network-create-intent.json", {"name": name, "token": episode.token})
    try:
        created = episode.engine.request("POST", "/networks/create", {
            "Name": name, "Driver": "bridge", "Internal": False,
            "Labels": {"hermes.supervised.episode": episode.token},
        })
        ident = created["Id"]
        if not isinstance(ident, str) or not ident:
            raise ValueError("Docker returned no network identity")
    except BaseException:
        # An accepted creation may lose its reply. Register only our own label
        # for cleanup, and preserve the original failure instead of retrying.
        try:
            existing = episode.engine.request("GET", "/networks/" + name)
            if existing.get("Labels", {}).get("hermes.supervised.episode") == episode.token:
                episode.networks[name] = existing["Id"]
                episode.save("networks.json", episode.networks)
        except Exception:
            pass
        raise
    episode.networks[name] = ident
    episode.save("networks.json", episode.networks)
    return ident
