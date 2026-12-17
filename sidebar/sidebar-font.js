// Loads the Nunito font for the Custom Sidebar (copy to /config/www/sidebar-font.js
// and add /local/sidebar-font.js to frontend: extra_module_url).
(() => {
  if (document.getElementById('sidebar-font-nunito')) return;
  const link = document.createElement('link');
  link.id = 'sidebar-font-nunito';
  link.rel = 'stylesheet';
  link.href = 'https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap';
  document.head.appendChild(link);
})();
