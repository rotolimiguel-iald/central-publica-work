const language = new URLSearchParams(location.search).get('lang') === 'en' ? 'en' : 'pt';
document.documentElement.lang = language === 'en' ? 'en' : 'pt-BR';
for (const section of document.querySelectorAll('[data-locale]')) {
  section.hidden = section.dataset.locale !== language;
  if (!section.hidden) document.title = section.querySelector('h1').textContent + ' · TGL';
}
for (const link of document.querySelectorAll('[hreflang]')) {
  if (link.hreflang === document.documentElement.lang) link.setAttribute('aria-current', 'page');
  else link.removeAttribute('aria-current');
}

const checksum = document.querySelector('meta[name="um-release-sha256"]').content;
const source = document.querySelector('meta[name="um-release-url"]').content;
let release;
try { release = new URL(source); } catch { /* The custody template starts without a release URL. */ }
const match = release && /^\/rotolimiguel-iald\/the_boundary\/releases\/download\/[^/]+\/([a-zA-Z0-9_.-]+\.exe)$/.exec(release.pathname);
if (release?.origin === 'https://github.com' && !release.username && !release.password &&
    !release.search && !release.hash && match && /^[a-f0-9]{64}$/i.test(checksum)) {
  for (const link of document.querySelectorAll('[data-release]')) {
    link.href = release.href;
    link.hidden = false;
  }
  for (const pin of document.querySelectorAll('[data-pin]')) {
    pin.querySelector('code').textContent = checksum.toLowerCase();
    pin.hidden = false;
  }
  for (const status of document.querySelectorAll('[data-pending]')) status.hidden = true;
  for (const command of document.querySelectorAll('[data-command]')) {
    command.textContent = 'Get-FileHash -Algorithm SHA256 -LiteralPath ".\\' + match[1] + '"';
  }
}
