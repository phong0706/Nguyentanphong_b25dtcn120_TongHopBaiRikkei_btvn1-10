/* ===================================================
   PHONG & GROUP – script.js
   Full Interactive JavaScript
   =================================================== */

'use strict';

// ============================================================
// DATA: Products
// ============================================================
const PRODUCTS = [
  {
    id: 1, category: 'nam', badge: 'new',
    name: 'Blazer Đôi Hàng Navy Royal',
    price: 2850000, oldPrice: 3500000,
    desc: 'Blazer đôi hàng cao cấp với chất liệu len Wool nhập khẩu từ Ý. Đường may chuẩn xác, 8 khuy vàng nổi bật. Phù hợp cho các buổi họp quan trọng và sự kiện doanh nhân.',
    emoji: '🧥', bg: 'linear-gradient(135deg, #0a1628 0%, #1a3a6b 100%)',
    sizes: ['S','M','L','XL','XXL'], rating: 4.9, reviews: 127,
    img: 'product1.jpg'
  },
  {
    id: 2, category: 'nu', badge: 'hot',
    name: 'Đầm Dạ Hội Burgundy Luxe',
    price: 3200000, oldPrice: 4000000,
    desc: 'Đầm dạ hội phom đứng với chất liệu lụa tơ tằm cao cấp. Họa tiết thêu vàng tinh xảo ở cổ và tay áo. Thiết kế tôn dáng và sang trọng cho mọi sự kiện quan trọng.',
    emoji: '👗', bg: 'linear-gradient(135deg, #3d0020 0%, #8b1a4a 100%)',
    sizes: ['XS','S','M','L'], rating: 4.8, reviews: 89,
    img: null
  },
  {
    id: 3, category: 'nam', badge: 'sale',
    name: 'Vest Charcoal Pinstripe Elite',
    price: 4500000, oldPrice: 6000000,
    desc: 'Bộ vest 3 mảnh với chất liệu Wool-Cashmere blend cao cấp. Họa tiết sọc pin nhỏ tinh tế. Đi kèm cà vạt lụa và khăn bỏ túi. Lựa chọn hoàn hảo cho doanh nhân thành đạt.',
    emoji: '👔', bg: 'linear-gradient(135deg, #1a1a2e 0%, #3a3a5c 100%)',
    sizes: ['M','L','XL','XXL'], rating: 5.0, reviews: 56,
    img: null
  },
  {
    id: 4, category: 'unisex', badge: 'new',
    name: 'Áo Khoác Urban Luxe Trench',
    price: 2200000, oldPrice: null,
    desc: 'Áo khoác trench coat phong cách hiện đại với chất liệu chống thấm nước cao cấp. Thiết kế unisex linh hoạt, phù hợp với nhiều phong cách thời trang khác nhau.',
    emoji: '🧤', bg: 'linear-gradient(135deg, #1a1200 0%, #4a3800 100%)',
    sizes: ['S','M','L','XL'], rating: 4.7, reviews: 43,
    img: null
  },
  {
    id: 5, category: 'nu', badge: null,
    name: 'Áo Blazer Nữ Ivory Pearl',
    price: 1850000, oldPrice: 2200000,
    desc: 'Blazer nữ màu ngà trắng với chi tiết ngọc trai nhân tạo. Chất liệu vải Crepe mềm mại, thoải mái và sang trọng. Dễ dàng mix-match với nhiều trang phục khác nhau.',
    emoji: '👘', bg: 'linear-gradient(135deg, #2a2a1a 0%, #5a5a3a 100%)',
    sizes: ['XS','S','M','L','XL'], rating: 4.6, reviews: 71,
    img: null
  },
  {
    id: 6, category: 'nam', badge: 'hot',
    name: 'Sơ Mi Lụa Silk Premium',
    price: 1200000, oldPrice: 1500000,
    desc: 'Sơ mi lụa tơ tằm 100% với màu trắng tinh khôi. Cổ áo kiểu Ý classic, khuy xà cừ thật. Độ mượt và bóng tự nhiên của lụa tạo cảm giác cao cấp tuyệt đối.',
    emoji: '👕', bg: 'linear-gradient(135deg, #0d2040 0%, #1a4080 100%)',
    sizes: ['S','M','L','XL','XXL'], rating: 4.8, reviews: 156,
    img: null
  },
  {
    id: 7, category: 'unisex', badge: 'new',
    name: 'Quần Âu Cashmere Monaco',
    price: 1650000, oldPrice: 2000000,
    desc: 'Quần âu ống thẳng với chất liệu Cashmere blend. Đường may chuẩn Âu, cạp cao giúp tôn dáng. Màu xanh navy đậm sang trọng, phù hợp cả nam lẫn nữ.',
    emoji: '👖', bg: 'linear-gradient(135deg, #0a1a2e 0%, #0a2e4a 100%)',
    sizes: ['S','M','L','XL','XXL'], rating: 4.7, reviews: 92,
    img: null
  },
  {
    id: 8, category: 'nu', badge: 'sale',
    name: 'Váy Midi Floral Couture',
    price: 1450000, oldPrice: 2000000,
    desc: 'Váy midi chất liệu chiffon cao cấp với họa tiết hoa thêu tay tinh xảo. Thiết kế xếp tầng nhẹ nhàng tạo sự nữ tính và thanh thoát. Màu sắc rực rỡ nhưng không kém phần sang trọng.',
    emoji: '👒', bg: 'linear-gradient(135deg, #3d1a00 0%, #7a3a00 100%)',
    sizes: ['XS','S','M','L'], rating: 4.5, reviews: 64,
    img: null
  }
];

// State
let cart = JSON.parse(localStorage.getItem('phong_cart')) || [];
let wishlist = JSON.parse(localStorage.getItem('phong_wishlist')) || [];
let currentFilter = 'all';
let showingCount = 8;
let testimonialIndex = 0;
let selectedSizes = {};

// ============================================================
// UTILS
// ============================================================
function formatPrice(n) {
  return n.toLocaleString('vi-VN') + ' ₫';
}
function showToast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 3000);
}
function saveCart() {
  localStorage.setItem('phong_cart', JSON.stringify(cart));
}
function saveWishlist() {
  localStorage.setItem('phong_wishlist', JSON.stringify(wishlist));
}

// ============================================================
// PRELOADER
// ============================================================
window.addEventListener('load', () => {
  setTimeout(() => {
    document.getElementById('preloader').classList.add('hide');
  }, 2800);
});

// ============================================================
// CUSTOM CURSOR
// ============================================================
const cursor = document.getElementById('cursor');
const follower = document.getElementById('cursor-follower');
let mouseX = 0, mouseY = 0, followerX = 0, followerY = 0;

document.addEventListener('mousemove', e => {
  mouseX = e.clientX; mouseY = e.clientY;
  cursor.style.left = mouseX + 'px';
  cursor.style.top = mouseY + 'px';
});

function animateFollower() {
  followerX += (mouseX - followerX) * 0.12;
  followerY += (mouseY - followerY) * 0.12;
  follower.style.left = followerX + 'px';
  follower.style.top = followerY + 'px';
  requestAnimationFrame(animateFollower);
}
animateFollower();

document.querySelectorAll('a, button, .product-card, .collection-card, .feature-card, .testimonial-card').forEach(el => {
  el.addEventListener('mouseenter', () => document.body.classList.add('cursor-hover'));
  el.addEventListener('mouseleave', () => document.body.classList.remove('cursor-hover'));
});

// ============================================================
// NAVBAR
// ============================================================
const navbar = document.getElementById('navbar');
const hamburger = document.getElementById('hamburger');
const navMenu = document.getElementById('nav-menu');

window.addEventListener('scroll', () => {
  if (window.scrollY > 60) navbar.classList.add('scrolled');
  else navbar.classList.remove('scrolled');

  // back to top
  const btt = document.getElementById('back-to-top');
  if (window.scrollY > 500) btt.classList.add('show');
  else btt.classList.remove('show');

  // active nav link
  const sections = document.querySelectorAll('section[id]');
  sections.forEach(sec => {
    const top = sec.offsetTop - 120;
    const bottom = top + sec.offsetHeight;
    if (window.scrollY >= top && window.scrollY < bottom) {
      document.querySelectorAll('.nav-link').forEach(l => {
        l.classList.remove('active');
        if (l.getAttribute('href') === '#' + sec.id) l.classList.add('active');
      });
    }
  });
});

hamburger.addEventListener('click', () => {
  hamburger.classList.toggle('active');
  navMenu.classList.toggle('open');
});

navMenu.querySelectorAll('.nav-link').forEach(link => {
  link.addEventListener('click', () => {
    hamburger.classList.remove('active');
    navMenu.classList.remove('open');
  });
});

// ============================================================
// BACK TO TOP
// ============================================================
document.getElementById('back-to-top').addEventListener('click', () => {
  window.scrollTo({ top: 0, behavior: 'smooth' });
});

// ============================================================
// HERO PARTICLES
// ============================================================
function createParticles() {
  const container = document.getElementById('particles');
  if (!container) return;
  for (let i = 0; i < 30; i++) {
    const p = document.createElement('div');
    p.className = 'particle';
    p.style.left = Math.random() * 100 + '%';
    p.style.top = Math.random() * 100 + '%';
    const size = Math.random() * 3 + 1;
    p.style.width = size + 'px';
    p.style.height = size + 'px';
    p.style.animationDuration = (Math.random() * 15 + 10) + 's';
    p.style.animationDelay = (Math.random() * 10) + 's';
    container.appendChild(p);
  }
}
createParticles();

// ============================================================
// COUNTER ANIMATION
// ============================================================
function animateCounters() {
  document.querySelectorAll('.stat-num').forEach(el => {
    const target = parseInt(el.dataset.target);
    const duration = 2000;
    const step = target / (duration / 16);
    let current = 0;
    const timer = setInterval(() => {
      current += step;
      if (current >= target) { current = target; clearInterval(timer); }
      el.textContent = Math.floor(current).toLocaleString('vi-VN');
    }, 16);
  });
}

const heroObserver = new IntersectionObserver((entries) => {
  entries.forEach(e => { if (e.isIntersecting) { animateCounters(); heroObserver.disconnect(); } });
}, { threshold: 0.3 });
const heroSection = document.getElementById('home');
if (heroSection) heroObserver.observe(heroSection);

// ============================================================
// SCROLL REVEAL
// ============================================================
const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.style.opacity = '1';
      e.target.style.transform = 'translateY(0)';
    }
  });
}, { threshold: 0.15, rootMargin: '0px 0px -60px 0px' });

function setupReveal() {
  const elements = document.querySelectorAll(
    '.section-header, .collection-card, .feature-card, .about-content, .about-visual, .contact-item, .footer-col'
  );
  elements.forEach((el, i) => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(40px)';
    el.style.transition = `opacity 0.7s ease ${i * 0.08}s, transform 0.7s ease ${i * 0.08}s`;
    revealObserver.observe(el);
  });
}
setupReveal();

// ============================================================
// SEARCH
// ============================================================
const searchBtn = document.getElementById('search-btn');
const searchClose = document.getElementById('search-close');
const searchOverlay = document.getElementById('search-overlay');
const searchInput = document.getElementById('search-input');
const searchResults = document.getElementById('search-results');

searchBtn.addEventListener('click', () => {
  searchOverlay.classList.add('active');
  setTimeout(() => searchInput.focus(), 300);
});
searchClose.addEventListener('click', () => searchOverlay.classList.remove('active'));
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    searchOverlay.classList.remove('active');
    closeCart();
    closeModal();
  }
});

function performSearch(q) {
  const results = PRODUCTS.filter(p =>
    p.name.toLowerCase().includes(q.toLowerCase()) ||
    p.category.toLowerCase().includes(q.toLowerCase())
  );
  searchResults.innerHTML = '';
  if (!q) return;
  if (results.length === 0) {
    searchResults.innerHTML = '<p style="color:rgba(255,255,255,0.5);text-align:center;padding:20px">Không tìm thấy sản phẩm</p>';
    return;
  }
  results.forEach(p => {
    const div = document.createElement('div');
    div.className = 'search-result-item';
    div.innerHTML = `
      ${p.img ? `<img src="${p.img}" alt="${p.name}" class="result-img" />` : `<div class="result-img" style="background:${p.bg};font-size:1.8rem;display:flex;align-items:center;justify-content:center;border-radius:6px">${p.emoji}</div>`}
      <div class="result-info">
        <div class="result-name">${p.name}</div>
        <div class="result-price">${formatPrice(p.price)}</div>
      </div>
    `;
    div.addEventListener('click', () => {
      searchOverlay.classList.remove('active');
      openModal(p.id);
    });
    searchResults.appendChild(div);
  });
}

searchInput.addEventListener('input', e => performSearch(e.target.value));
document.getElementById('search-go').addEventListener('click', () => performSearch(searchInput.value));

// ============================================================
// CART
// ============================================================
function updateCartUI() {
  const count = cart.reduce((s, i) => s + i.qty, 0);
  const countEl = document.getElementById('cart-count');
  countEl.textContent = count;
  if (count > 0) countEl.classList.add('show');
  else countEl.classList.remove('show');

  const itemsEl = document.getElementById('cart-items');
  const footerEl = document.getElementById('cart-footer');

  if (cart.length === 0) {
    itemsEl.innerHTML = `<div class="cart-empty"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/></svg><p>Giỏ hàng trống</p></div>`;
    footerEl.style.display = 'none';
    return;
  }

  itemsEl.innerHTML = cart.map(item => {
    const p = PRODUCTS.find(x => x.id === item.id);
    return `<div class="cart-item" id="cart-item-${item.id}">
      ${p.img ? `<img src="${p.img}" alt="${p.name}" class="cart-item-img"/>` : `<div class="cart-item-img-placeholder" style="background:${p.bg}">${p.emoji}</div>`}
      <div class="cart-item-info">
        <div class="cart-item-name">${p.name}</div>
        <div class="cart-item-size">Size: ${item.size}</div>
        <div class="cart-item-price">${formatPrice(p.price)}</div>
        <div class="cart-item-controls">
          <button class="qty-btn" onclick="changeQty(${item.id},-1)">−</button>
          <span class="cart-item-qty">${item.qty}</span>
          <button class="qty-btn" onclick="changeQty(${item.id},1)">+</button>
          <button class="cart-item-remove" onclick="removeFromCart(${item.id})">✕ Xóa</button>
        </div>
      </div>
    </div>`;
  }).join('');

  const total = cart.reduce((s, i) => {
    const p = PRODUCTS.find(x => x.id === i.id);
    return s + p.price * i.qty;
  }, 0);
  document.getElementById('cart-total-price').textContent = formatPrice(total);
  footerEl.style.display = 'block';
}

function addToCart(productId, size) {
  const existing = cart.find(i => i.id === productId && i.size === size);
  if (existing) existing.qty++;
  else cart.push({ id: productId, size, qty: 1 });
  saveCart();
  updateCartUI();
  const p = PRODUCTS.find(x => x.id === productId);
  showToast(`✅ Đã thêm "${p.name}" vào giỏ hàng!`);
  openCart();
}

window.changeQty = function(id, delta) {
  const item = cart.find(i => i.id === id);
  if (!item) return;
  item.qty += delta;
  if (item.qty <= 0) cart = cart.filter(i => i.id !== id);
  saveCart();
  updateCartUI();
};

window.removeFromCart = function(id) {
  cart = cart.filter(i => i.id !== id);
  saveCart();
  updateCartUI();
  showToast('🗑️ Đã xóa sản phẩm khỏi giỏ hàng');
};

function openCart() {
  document.getElementById('cart-sidebar').classList.add('open');
  document.getElementById('overlay-bg').classList.add('show');
}
function closeCart() {
  document.getElementById('cart-sidebar').classList.remove('open');
  document.getElementById('overlay-bg').classList.remove('show');
}

document.getElementById('cart-btn').addEventListener('click', openCart);
document.getElementById('cart-close').addEventListener('click', closeCart);
document.getElementById('overlay-bg').addEventListener('click', closeCart);
document.getElementById('btn-checkout').addEventListener('click', () => {
  showToast('🎉 Chức năng thanh toán đang được phát triển!');
});

// ============================================================
// WISHLIST
// ============================================================
function toggleWishlist(productId, btn) {
  const idx = wishlist.indexOf(productId);
  if (idx === -1) {
    wishlist.push(productId);
    btn.classList.add('active');
    const p = PRODUCTS.find(x => x.id === productId);
    showToast(`❤️ Đã thêm "${p.name}" vào yêu thích!`);
  } else {
    wishlist.splice(idx, 1);
    btn.classList.remove('active');
    showToast('💔 Đã xóa khỏi danh sách yêu thích');
  }
  saveWishlist();
}

document.getElementById('wishlist-btn').addEventListener('click', () => {
  showToast(`❤️ Bạn có ${wishlist.length} sản phẩm yêu thích`);
});

// ============================================================
// PRODUCTS RENDERING
// ============================================================
function renderProducts() {
  const grid = document.getElementById('products-grid');
  const filtered = currentFilter === 'all'
    ? PRODUCTS
    : PRODUCTS.filter(p => p.category === currentFilter);

  const visible = filtered.slice(0, showingCount);

  grid.innerHTML = visible.map((p, i) => `
    <div class="product-card" style="animation-delay:${i * 0.07}s" data-id="${p.id}">
      <div class="product-img-wrap">
        ${p.img
          ? `<img src="${p.img}" alt="${p.name}" loading="lazy" />`
          : `<div class="product-placeholder" style="background:${p.bg}">${p.emoji}</div>`
        }
        ${p.badge ? `<div class="product-badge badge-${p.badge}">${p.badge === 'new' ? 'Mới' : p.badge === 'sale' ? 'Giảm Giá' : 'Hot'}</div>` : ''}
        <button class="product-wishlist ${wishlist.includes(p.id) ? 'active' : ''}" onclick="handleWishlist(event,${p.id})">
          <svg viewBox="0 0 24 24" fill="${wishlist.includes(p.id) ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
        </button>
        <div class="product-overlay">
          <button class="overlay-btn" onclick="openModal(${p.id})" title="Xem chi tiết">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/></svg>
          </button>
          <button class="overlay-btn" onclick="quickAddToCart(${p.id})" title="Thêm vào giỏ">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>
          </button>
        </div>
      </div>
      <div class="product-info">
        <div class="product-category">${p.category === 'nam' ? 'Nam Giới' : p.category === 'nu' ? 'Nữ Giới' : 'Unisex'}</div>
        <div class="product-name">${p.name}</div>
        <div class="product-rating">
          <span class="stars">${'★'.repeat(Math.floor(p.rating))}${p.rating % 1 ? '½' : ''}</span>
          <span class="rating-count">(${p.reviews})</span>
        </div>
        <div class="product-price-row">
          <div>
            <div class="product-price">${formatPrice(p.price)}</div>
            ${p.oldPrice ? `<div class="product-price-old">${formatPrice(p.oldPrice)}</div>` : ''}
          </div>
          <button class="btn-add-cart" onclick="openModal(${p.id})">Chọn Size</button>
        </div>
      </div>
    </div>
  `).join('');

  // Load more button
  const loadMoreBtn = document.getElementById('btn-load-more');
  loadMoreBtn.style.display = (filtered.length > showingCount) ? 'inline-flex' : 'none';
}

window.handleWishlist = function(e, id) {
  e.stopPropagation();
  const btn = e.currentTarget;
  toggleWishlist(id, btn);
  // Update icon fill
  const svg = btn.querySelector('path');
  if (wishlist.includes(id)) { svg.setAttribute('fill', 'currentColor'); }
  else { svg.setAttribute('fill', 'none'); }
};

window.quickAddToCart = function(id) {
  const p = PRODUCTS.find(x => x.id === id);
  const size = p.sizes[1] || p.sizes[0]; // default middle size
  addToCart(id, size);
};

// Filter
document.querySelectorAll('.filter-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    currentFilter = btn.dataset.filter;
    showingCount = 8;
    renderProducts();
  });
});

// Load more
document.getElementById('btn-load-more').addEventListener('click', () => {
  showingCount += 4;
  renderProducts();
});

// ============================================================
// PRODUCT MODAL
// ============================================================
window.openModal = function(productId) {
  const p = PRODUCTS.find(x => x.id === productId);
  if (!p) return;

  const modal = document.getElementById('product-modal');
  const body = document.getElementById('modal-body');

  const defaultSize = p.sizes[1] || p.sizes[0];
  selectedSizes[productId] = defaultSize;

  body.innerHTML = `
    ${p.img
      ? `<img src="${p.img}" alt="${p.name}" class="modal-product-img" />`
      : `<div class="modal-product-img-placeholder" style="background:${p.bg}">${p.emoji}</div>`
    }
    <div class="modal-info">
      <div class="modal-category">${p.category === 'nam' ? 'Nam Giới' : p.category === 'nu' ? 'Nữ Giới' : 'Unisex'}</div>
      <h2 class="modal-name">${p.name}</h2>
      <div class="modal-rating">
        <span class="stars">${'★'.repeat(Math.floor(p.rating))}${p.rating % 1 ? '½' : ''}</span>
        <span style="color:rgba(255,255,255,0.5);font-size:0.82rem">(${p.reviews} đánh giá)</span>
      </div>
      <div class="modal-price">${formatPrice(p.price)}</div>
      ${p.oldPrice ? `<div class="modal-price-old">${formatPrice(p.oldPrice)}</div>` : ''}
      <p class="modal-desc">${p.desc}</p>
      <div class="modal-size-label">Chọn Size:</div>
      <div class="size-options" id="size-options-${productId}">
        ${p.sizes.map(s => `<button class="size-btn ${s === defaultSize ? 'active' : ''}" onclick="selectSize(${productId},'${s}',this)">${s}</button>`).join('')}
      </div>
      <div class="modal-actions">
        <button class="btn-primary" onclick="addToCart(${productId}, selectedSizes[${productId}])">🛍️ Thêm Vào Giỏ</button>
        <button class="modal-wishlist-btn" onclick="toggleWishlist(${productId}, this)" title="Yêu thích">
          <svg viewBox="0 0 24 24" fill="${wishlist.includes(productId) ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>
        </button>
      </div>
    </div>
  `;

  modal.classList.add('open');
  document.body.style.overflow = 'hidden';
};

window.selectSize = function(productId, size, btn) {
  selectedSizes[productId] = size;
  const container = document.getElementById('size-options-' + productId);
  if (container) {
    container.querySelectorAll('.size-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
  }
};

function closeModal() {
  document.getElementById('product-modal').classList.remove('open');
  document.body.style.overflow = '';
}

document.getElementById('modal-close').addEventListener('click', closeModal);
document.getElementById('modal-backdrop').addEventListener('click', closeModal);

// ============================================================
// TESTIMONIALS SLIDER
// ============================================================
function setupTestimonials() {
  const track = document.getElementById('testimonials-track');
  const cards = track.querySelectorAll('.testimonial-card');
  const total = cards.length;
  let perView = window.innerWidth > 900 ? 3 : window.innerWidth > 600 ? 2 : 1;
  const maxIndex = total - perView;

  // Create dots
  const dotsContainer = document.getElementById('testimonials-dots');
  dotsContainer.innerHTML = '';
  for (let i = 0; i <= maxIndex; i++) {
    const dot = document.createElement('div');
    dot.className = 'testimonials-dot' + (i === 0 ? ' active' : '');
    dot.addEventListener('click', () => goToTestimonial(i));
    dotsContainer.appendChild(dot);
  }

  function goToTestimonial(idx) {
    idx = Math.max(0, Math.min(idx, maxIndex));
    testimonialIndex = idx;
    const cardWidth = cards[0].offsetWidth + 24; // gap
    track.style.transform = `translateX(-${cardWidth * idx}px)`;
    document.querySelectorAll('.testimonials-dot').forEach((d, i) => {
      d.classList.toggle('active', i === idx);
    });
  }

  document.getElementById('prev-testimonial').addEventListener('click', () => goToTestimonial(testimonialIndex - 1));
  document.getElementById('next-testimonial').addEventListener('click', () => goToTestimonial(testimonialIndex + 1));

  // Auto play
  setInterval(() => {
    testimonialIndex = testimonialIndex >= maxIndex ? 0 : testimonialIndex + 1;
    goToTestimonial(testimonialIndex);
  }, 5000);

  window.addEventListener('resize', () => {
    perView = window.innerWidth > 900 ? 3 : window.innerWidth > 600 ? 2 : 1;
    testimonialIndex = 0;
    goToTestimonial(0);
  });
}

// ============================================================
// NEWSLETTER
// ============================================================
document.getElementById('newsletter-form').addEventListener('submit', e => {
  e.preventDefault();
  const email = document.getElementById('newsletter-email').value;
  showToast(`🎁 Cảm ơn! Voucher 15% đã được gửi đến ${email}`);
  document.getElementById('newsletter-email').value = '';
});

// ============================================================
// CONTACT FORM
// ============================================================
document.getElementById('contact-form').addEventListener('submit', e => {
  e.preventDefault();
  const name = document.getElementById('contact-name').value;
  showToast(`✅ Cảm ơn ${name}! Chúng tôi sẽ liên hệ bạn sớm nhất.`);
  e.target.reset();
});

// ============================================================
// 3D TILT EFFECT (Collection Cards)
// ============================================================
document.querySelectorAll('[data-tilt]').forEach(card => {
  card.addEventListener('mousemove', e => {
    const rect = card.getBoundingClientRect();
    const x = ((e.clientX - rect.left) / rect.width - 0.5) * 20;
    const y = ((e.clientY - rect.top) / rect.height - 0.5) * -20;
    card.style.transform = `translateY(-8px) rotateX(${y}deg) rotateY(${x}deg) scale(1.01)`;
    card.style.transition = 'transform 0.1s ease';
  });
  card.addEventListener('mouseleave', () => {
    card.style.transform = '';
    card.style.transition = 'transform 0.5s ease';
  });
});

// ============================================================
// FLOATING HEADER ON HERO
// ============================================================
(function() {
  const hero = document.getElementById('home');
  if (!hero) return;
  const observer = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) navbar.style.background = 'rgba(10,22,40,0.95)';
    });
  }, { threshold: 0 });
  observer.observe(hero);
})();

// ============================================================
// SMOOTH SCROLL (polyfill for hash links)
// ============================================================
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    const target = document.querySelector(a.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// ============================================================
// INIT
// ============================================================
document.addEventListener('DOMContentLoaded', () => {
  renderProducts();
  updateCartUI();
  setupTestimonials();

  // Mark wishlist buttons in header
  document.getElementById('wishlist-btn').addEventListener('mouseenter', () => {
    document.getElementById('wishlist-btn').title = `${wishlist.length} sản phẩm yêu thích`;
  });
});
