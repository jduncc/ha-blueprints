# Home Assistant Blueprints

Shared blueprints used across my Home Assistant instances (JD, Tina, DEN).

## Daily Health Email

`blueprints/automation/jduncc/daily_health_email.yaml`

Sends a daily email (default 8:00 AM) when something needs attention:

- Batteries below a threshold (default 20%)
- Free disk space below a threshold (default 20%)
- Devices with no value for 1+ hour (all of the device's entities unavailable)
- Pending updates (Core, OS, add-ons, integrations, device firmware)

The email is a modern HTML layout (summary tiles, color-coded sections, disk usage bar) and works with the Google Mail integration or the SMTP integration (HTML with a plain-text fallback).

It always sends on Sunday, even with nothing to report. Every email ends with a
system section: disk used/free and percentages, Core / Supervisor / OS versions,
and entity and automation counts.

It also sends an immediate email when disk usage rises above 80%, 90% and 95%.

Subject lines start with the instance short name, e.g. `JD-HA:`, `Tina-HA:`, `DEN-HA:`.

### Install

1. Settings > Automations & Scenes > Blueprints > Import Blueprint, and paste:
   `https://github.com/jduncc/ha-blueprints/blob/main/blueprints/automation/jduncc/daily_health_email.yaml`
2. Enable the System Monitor sensors "Disk usage /", "Disk free /" and "Disk use /".
3. Create an automation from the blueprint and fill in the instance short name, the instance URL,
   the email notify entity (SMTP) or notify action (Google Mail), and the disk sensors.
4. To leave anything out, create a label named "Ignore Health" and add it to the
   device or entity.

### Update

Settings > Automations & Scenes > Blueprints > the blueprint's menu > Re-import Blueprint.
