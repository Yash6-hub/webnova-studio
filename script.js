document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', () => {
    const menu = document.querySelector('.nav-links');
    if (menu) menu.classList.remove('open');
  });
});
document.querySelectorAll('.faq-list details').forEach(item => {
  item.addEventListener('toggle', () => {
    if (item.open) {
      document.querySelectorAll('.faq-list details').forEach(other => {
        if (other !== item) other.open = false;
      });
    }
  });
});
