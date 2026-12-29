// Show a notebook map in the page when its button is pressed (see hooks.py).
// Without JavaScript the button is a link that opens the map in a new tab.
document.addEventListener('click', (event) => {
  const link = event.target.closest?.('a[data-map]');
  if (!link || event.metaKey || event.ctrlKey || event.shiftKey) return;
  event.preventDefault();
  const frame = document.createElement('iframe');
  frame.src = link.href;
  frame.title = 'Interactive map';
  frame.allowFullscreen = true;
  link.parentElement.replaceChildren(frame);
});
