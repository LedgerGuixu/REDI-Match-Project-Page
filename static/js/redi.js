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
  document.getElementById('controlled-demo').addEventListener('toggle', event => {
    if (event.target.open) {
      resumeRealWhenVisible = false;
      realVideo.pause();
    }
  });
}

const video = document.getElementById('rotation-video');
if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
  video.autoplay = false;
  video.pause();
}
// Pause the video while it is out of view; respect deliberate pauses.
let resumeWhenVisible = false;
const observer = new IntersectionObserver(entries => {
  for (const entry of entries) {
    if (!entry.isIntersecting && !video.paused) {
      resumeWhenVisible = true;
      video.pause();
    } else if (entry.isIntersecting && resumeWhenVisible) {
      resumeWhenVisible = false;
      video.play().catch(() => {});
    }
  }
}, {threshold: .15});
observer.observe(video);
const slider = document.getElementById('angle-slider');
const angleFrame = document.getElementById('angle-frame');
let metrics = [];
let frameRequest = 0;
let frameCache = new Map();
async function loadMetrics() {
  try {
    const response = await fetch(`${assetBase}media/rotation_metrics.json`);
    if (!response.ok) throw new Error('Metrics unavailable');
    metrics = await response.json();
    updateStats(Number(slider.value));
  } catch (_) {
    document.getElementById('frame-inliers').textContent = messages.seeFrame;
    document.getElementById('frame-samples').textContent = messages.seeFrame;
  }
}
function updateStats(angle) {
  const stat = metrics.find(row => row.angle === angle);
  if (!stat) return;
  document.getElementById('frame-inliers').textContent = stat.inliers.toLocaleString(locale);
  document.getElementById('frame-samples').textContent = stat.valid_samples.toLocaleString(locale);
}
function frameUrl(angle) { return `${assetBase}media/rotation_${String(angle).padStart(3, '0')}.webp`; }
function preloadAngle(angle) {
  if (angle < 0 || angle > 350 || frameCache.has(angle)) return frameCache.get(angle);
  const img = new Image();
  img.src = frameUrl(angle);
  frameCache.set(angle, img);
  return img;
}
async function showAngle() {
  const angle = Number(slider.value);
  const request = ++frameRequest;
  const img = preloadAngle(angle);
  try { await img.decode(); } catch (_) { return; }
  if (request !== frameRequest) return;
  angleFrame.src = img.src;
  angleFrame.alt = isChinese ? `圣心大教堂图像对在 ${angle} 度时的匹配结果` : `Sacré-Cœur matching at ${angle} degrees`;
  document.getElementById('angle-value').textContent = `${angle}°`;
  slider.setAttribute('aria-valuetext', isChinese ? `${angle} 度` : `${angle} degrees`);
  document.getElementById('download-frame').href = frameUrl(angle);
  updateStats(angle);
  preloadAngle(angle - 10);
  preloadAngle(angle + 10);
}
slider.addEventListener('input', () => {
  resumeWhenVisible = false;
  video.pause();
  showAngle();
});
document.getElementById('explorer').addEventListener('toggle', event => {
  if (event.target.open) {
    resumeWhenVisible = false;
    video.pause();
    loadMetrics();
    for (let angle = 0; angle <= 350; angle += 10) preloadAngle(angle);
  }
});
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
