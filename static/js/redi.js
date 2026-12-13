'use strict';
const isChinese = document.documentElement.lang.startsWith('zh');
const locale = isChinese ? 'zh-CN' : 'en-US';
const assetBase = document.body.dataset.assetBase;
const messages = isChinese ? {seeFrame:'见画面',copied:'BibTeX 已复制。',select:'请选中上方引用文本进行复制。'} : {seeFrame:'See frame',copied:'BibTeX copied to clipboard.',select:'Please select the citation text above to copy it.'};
const realVideo = document.getElementById('real-video');
let resumeRealWhenVisible = false;
if (realVideo) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    realVideo.autoplay = false;
    realVideo.pause();
  }
  new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting && !realVideo.paused) {
        resumeRealWhenVisible = true;
        realVideo.pause();
      } else if (entry.isIntersecting && resumeRealWhenVisible) {
        resumeRealWhenVisible = false;
        realVideo.play().catch(() => {});
      }
    }
  }, {threshold: .15}).observe(realVideo);
}

const tabs = [...document.querySelectorAll('[role="tab"]')];
function activateTab(target, focus = false) {
  for (const tab of tabs) {
    const active = tab === target;
    tab.setAttribute('aria-selected', String(active));
    tab.tabIndex = active ? 0 : -1;
    document.getElementById(tab.getAttribute('aria-controls')).hidden = !active;
  }
  if (focus) target.focus();
}
for (const tab of tabs) {
  tab.addEventListener('click', () => activateTab(tab));
  tab.addEventListener('keydown', event => {
    if (['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) {
      event.preventDefault();
      const index = event.key === 'Home' ? 0 : event.key === 'End' ? tabs.length - 1 : (tabs.indexOf(tab) + (event.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length;
      activateTab(tabs[index], true);
    }
  });
}
document.getElementById('copy-citation').addEventListener('click', async () => {
  const text = document.getElementById('bibtex').textContent;
  const status = document.getElementById('copy-status');
  try {
    if (!navigator.clipboard?.writeText) throw new Error('Clipboard API unavailable');
    await navigator.clipboard.writeText(text);
    status.textContent = messages.copied;
  } catch (_) {
    const area = document.createElement('textarea');
    area.value = text;
    area.style.position = 'fixed';
    area.style.opacity = '0';
    document.body.appendChild(area);
    area.select();
    const copied = document.execCommand('copy');
    area.remove();
    status.textContent = copied ? messages.copied : messages.select;
  }
});
