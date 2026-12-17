# Custom Sidebar per instance

Uses [Custom Sidebar](https://github.com/elchininet/custom-sidebar) v18+ (install from Settings > Marketplace)
with the private sensor method, so the config is not downloadable from /local/.

Per instance:
1. Copy `custom-sidebar-config_<instance>.yaml` to `/config/custom-sidebar-config.yaml`.
2. Copy `custom_sidebar_package.yaml` to `/config/packages/custom_sidebar.yaml` (packages enabled).
3. Copy `sidebar-font.js` to `/config/www/sidebar-font.js` (loads the Nunito font).
4. In configuration.yaml:
   ```yaml
   frontend:
     extra_module_url:
       - /local/community/custom-sidebar/custom-sidebar-plugin-sensor.js
       - /local/sidebar-font.js
   ```
5. Restart Home Assistant. After editing the sidebar config later, update the
   "Custom Sidebar Configuration" sensor (or restart) and refresh the browser.

| Instance | Title | Color |
|---|---|---|
| JD | 🏠 JD-HA / Home | Blue #1E3A8A |
| Tina | 🌵 Tina-HA / Motorhome | Arizona: copper canyon gradient, turquoise accents |
| DEN | 🏡 DEN-HA / Den's House | Pink #9D174D |
