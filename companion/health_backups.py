#!/usr/bin/env python3
"""Backup summary for the Daily Health Email blueprint.

Asks this Home Assistant (WebSocket "backup/info", "backup/agents/info" and
"backup/config/info") for its backups and prints JSON for the command_line
sensor "Health Backups" (see health_package.yaml).

Needs a long-lived access token in /config/secrets.yaml:

    health_email_token: <token>

Output:
  state        number of backups found
  backups      newest first, up to 3: date, name, size_mb, locations,
               missing (newest only: configured locations that do not have it)
  last_success last successful automatic backup (ISO time) or null
  agent_errors locations Home Assistant could not read
"""
import asyncio
import json
import re

import aiohttp

SECRETS = "/config/secrets.yaml"
URL = "ws://127.0.0.1:8123/api/websocket"
KEEP = 3


def read_token():
    with open(SECRETS, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\s*health_email_token\s*:\s*(\S+)", line)
            if m:
                return m.group(1).strip("'\"")
    raise SystemExit("health_email_token missing from secrets.yaml")


async def query(token):
    async with aiohttp.ClientSession() as session:
        async with session.ws_connect(URL, timeout=15) as ws:
            await ws.receive_json()
            await ws.send_json({"type": "auth", "access_token": token})
            if (await ws.receive_json()).get("type") != "auth_ok":
                raise SystemExit("auth failed")
            out = {}
            for i, cmd in enumerate(("backup/info", "backup/agents/info", "backup/config/info"), 1):
                await ws.send_json({"id": i, "type": cmd})
                while True:
                    msg = await ws.receive_json()
                    if msg.get("id") == i:
                        out[cmd] = msg.get("result") if msg.get("success") else {}
                        break
            return out


def main():
    r = asyncio.run(query(read_token()))
    info = r.get("backup/info", {}) or {}
    agents = (r.get("backup/agents/info", {}) or {}).get("agents", [])
    names = {a.get("agent_id"): a.get("name") or a.get("agent_id") for a in agents}
    names.setdefault("hassio.local", "This server")
    if names.get("hassio.local") in (None, "local", "Local"):
        names["hassio.local"] = "This server"
    cfg = ((r.get("backup/config/info", {}) or {}).get("config", {}) or {})
    configured = (cfg.get("create_backup", {}) or {}).get("agent_ids", []) or []

    kinds = {"google_drive": "Google Drive", "cloud": "Home Assistant Cloud",
             "onedrive": "OneDrive", "backblaze_b2": "Backblaze B2", "aws_s3": "AWS S3",
             "synology_dsm": "Synology", "webdav": "WebDAV", "sftp_storage": "SFTP"}

    def label(agent_id):
        if agent_id == "hassio.local":
            return "This server"
        domain = agent_id.split(".", 1)[0]
        n = names.get(agent_id) or agent_id.split(".", 1)[-1]
        if domain in kinds:
            return kinds[domain]
        return n[:1].upper() + n[1:]

    backups = sorted(info.get("backups", []), key=lambda b: b.get("date", ""), reverse=True)
    out = []
    for i, b in enumerate(backups[:KEEP]):
        held = b.get("agents", {}) or {}
        sizes = [v.get("size") or 0 for v in held.values()]
        # Only the newest backup is checked: older copies are pruned per location
        # by each location's own retention, so gaps there are normal.
        missing = ([a for a in configured if a not in held]
                   if i == 0 and b.get("with_automatic_settings") else [])
        out.append({
            "date": b.get("date"),
            "name": b.get("name"),
            "size_mb": round(max(sizes) / 1048576, 1) if sizes else None,
            "locations": [label(a) for a in held],
            "missing": [label(a) for a in missing],
            "automatic": bool(b.get("with_automatic_settings")),
        })
    print(json.dumps({
        "count": len(backups),
        "backups": out,
        "last_success": info.get("last_completed_automatic_backup"),
        "agent_errors": [label(a) for a in (info.get("agent_errors") or {})],
    }))


if __name__ == "__main__":
    main()
