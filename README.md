# Home Assistant Blueprints

Shared blueprints used across my Home Assistant instances (JD, Tina, DEN).

## Daily Health Email

`blueprints/automation/jduncc/daily_health_email.yaml`

Sends a daily email (default 8:00 AM) when something needs attention:

- Batteries below a threshold (default 20%)
- Free disk space below a threshold (default 20%)
- Devices with no value for 1+ hour (all of the device's entities unavailable)
- Pending updates (Core, OS, add-ons, integrations, device firmware)
- Temperature sensors whose reading has not changed in 8+ hours (stuck or not reporting)
- Backups: CRITICAL when the last successful backup is older than 7 days; also flags
  a latest backup that is missing from one of its configured locations

The email is a modern HTML layout (summary tiles, color-coded sections, disk usage bar) and works with the Google Mail integration or the SMTP integration (HTML with a plain-text fallback).

It always sends on Sunday, even with nothing to report. Every email ends with a
system section: disk used/free and percentages, Core / Supervisor / OS versions,
and entity and automation counts.

It also sends an immediate email when disk usage rises above 90% and 95%; below that, disk space is covered by the regular email.

Subject lines start with the instance short name, e.g. `JD-HA:`, `Tina-HA:`, `DEN-HA:`.

### Install

1. Settings > Automations & Scenes > Blueprints > Import Blueprint, and paste:
   `https://github.com/jduncc/ha-blueprints/blob/main/blueprints/automation/jduncc/daily_health_email.yaml`
2. Enable the System Monitor sensors "Disk usage /", "Disk free /" and "Disk use /".
3. Create an automation from the blueprint and fill in the instance short name, the instance URL,
   the email notify entity (SMTP) or notify action (Google Mail), and the disk sensors.
4. To leave anything out, create a label named "Ignore Health" and add it to the
   device or entity.

### Backup list (optional companion)

To list the last 3 backups with date, size and location:

1. Copy `companion/health_backups.py` to `/config/scripts/health_backups.py`.
2. Copy `companion/health_package.yaml` to `/config/packages/health_email.yaml`
   (packages must be enabled in configuration.yaml).
3. Create a long-lived access token (Profile > Security) and add it to
   `/config/secrets.yaml` as `health_email_token: <token>`.
4. Restart, then pick `sensor.health_backups` as the blueprint's Backup Summary Sensor.

Note: "not changing" uses each sensor's last change time, which resets when Home
Assistant restarts, so that check needs 8 hours of uptime to catch anything.

### Update

Settings > Automations & Scenes > Blueprints > the blueprint's menu > Re-import Blueprint.
