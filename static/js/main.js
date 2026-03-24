// ─── ADD TO CART ─────────────────────────────────────────────────────────────

function addToCart(itemId, btn) {
  const original = btn.textContent;
  btn.disabled = true;

  fetch('/add_to_cart', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ item_id: itemId })
  })
  .then(r => r.json())
  .then(data => {
    if (data.success) {
      btn.textContent = '✓ Added!';
      btn.classList.add('added');
      document.getElementById('cart-badge').textContent = data.cart_count;

      setTimeout(() => {
        btn.textContent = original;
        btn.classList.remove('added');
        btn.disabled = false;
      }, 1500);
    }
  })
  .catch(() => { btn.disabled = false; });
}

// ─── CHATBOT ──────────────────────────────────────────────────────────────────

function toggleChat() {
  const win = document.getElementById('chatWindow');
  win.classList.toggle('open');
  if (win.classList.contains('open')) {
    document.getElementById('chatInput').focus();
    scrollChat();
  }
}

function sendMessage() {
  const input = document.getElementById('chatInput');
  const msg = input.value.trim();
  if (!msg) return;

  appendMessage(msg, 'user');
  input.value = '';

  // Typing indicator
  const typingId = appendTyping();

  fetch('/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: msg })
  })
  .then(r => r.json())
  .then(data => {
    removeTyping(typingId);
    appendMessage(data.reply, 'bot');
  })
  .catch(() => {
    removeTyping(typingId);
    appendMessage("Sorry, something went wrong. Please try again.", 'bot');
  });
}

function appendMessage(text, sender) {
  const container = document.getElementById('chatMessages');
  const div = document.createElement('div');
  div.className = `chat-msg ${sender}`;

  // Render **bold** markdown
  const formatted = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>').replace(/\n/g, '<br>');

  div.innerHTML = `<span class="msg-bubble">${formatted}</span>`;
  container.appendChild(div);
  scrollChat();
}

function appendTyping() {
  const container = document.getElementById('chatMessages');
  const id = 'typing-' + Date.now();
  const div = document.createElement('div');
  div.className = 'chat-msg bot';
  div.id = id;
  div.innerHTML = `<span class="msg-bubble" style="opacity:0.5;font-style:italic">BrewBot is typing...</span>`;
  container.appendChild(div);
  scrollChat();
  return id;
}

function removeTyping(id) {
  const el = document.getElementById(id);
  if (el) el.remove();
}

function scrollChat() {
  const container = document.getElementById('chatMessages');
  container.scrollTop = container.scrollHeight;
}

// ─── AUTO DISMISS FLASH ───────────────────────────────────────────────────────

document.addEventListener('DOMContentLoaded', () => {
  const flashes = document.querySelectorAll('.flash');
  flashes.forEach(f => {
    setTimeout(() => {
      f.style.transition = 'opacity 0.5s ease';
      f.style.opacity = '0';
      setTimeout(() => f.remove(), 500);
    }, 3500);
  });
});
