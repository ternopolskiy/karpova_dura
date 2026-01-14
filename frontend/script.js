const API_URL = 'http://localhost:8000';

const loadingEl = document.getElementById('loading');
const errorEl = document.getElementById('error');
const productsGrid = document.getElementById('products-grid');
const modal = document.getElementById('modal');
const modalBody = document.getElementById('modal-body');
const closeBtn = document.querySelector('.close');

async function fetchProducts() {
    try {
        loadingEl.style.display = 'block';
        errorEl.style.display = 'none';
        
        const response = await fetch(`${API_URL}/products/all`);
        if (!response.ok) throw new Error('Ошибка загрузки товаров');
        
        const data = await response.json();
        displayProducts(data.products);
        
        loadingEl.style.display = 'none';
    } catch (error) {
        loadingEl.style.display = 'none';
        errorEl.textContent = `Ошибка: ${error.message}. Убедитесь, что сервер запущен на ${API_URL}`;
        errorEl.style.display = 'block';
    }
}

function displayProducts(products) {
    productsGrid.innerHTML = '';
    
    if (products.length === 0) {
        productsGrid.innerHTML = '<p style="text-align: center; grid-column: 1/-1;">Товары не найдены</p>';
        return;
    }
    
    products.forEach(product => {
        const card = createProductCard(product);
        productsGrid.appendChild(card);
    });
}

function createProductCard(product) {
    const card = document.createElement('div');
    card.className = 'product-card';
    card.onclick = () => showProductDetails(product.id);
    
    card.innerHTML = `
        <img src="${product.image_url || 'https://via.placeholder.com/300x300/8B0000/FFFFFF?text=No+Image'}" 
             alt="${product.name}" 
             class="product-image">
        <div class="product-info">
            ${product.category ? `<span class="product-category">${product.category.name}</span>` : ''}
            <h2 class="product-name">${product.name}</h2>
            <p class="product-description">${product.description || 'Описание отсутствует'}</p>
            <div class="product-footer">
                <span class="product-price">${product.price.toFixed(2)} ₽</span>
                <span class="reviews-badge">📝 ${product.reviews_count} отзывов</span>
            </div>
        </div>
    `;
    
    return card;
}

async function showProductDetails(productId) {
    try {
        const response = await fetch(`${API_URL}/products/get/${productId}`);
        if (!response.ok) throw new Error('Ошибка загрузки деталей товара');
        
        const product = await response.json();
        displayProductModal(product);
    } catch (error) {
        alert(`Ошибка: ${error.message}`);
    }
}

function displayProductModal(product) {
    const reviewsHTML = product.reviews.length > 0 
        ? product.reviews.map(review => `
            <div class="review-item">
                <div class="review-header">
                    <span class="review-author">${review.author}</span>
                    <span class="review-rating">${'⭐'.repeat(review.rating)}</span>
                </div>
                <p>${review.comment}</p>
            </div>
        `).join('')
        : '<p>Отзывов пока нет</p>';
    
    modalBody.innerHTML = `
        <div class="modal-header">
            <h2>${product.name}</h2>
            ${product.category ? `<p>${product.category.name}</p>` : ''}
        </div>
        <div class="modal-body">
            <img src="${product.image_url || 'https://via.placeholder.com/800x400/8B0000/FFFFFF?text=No+Image'}" 
                 alt="${product.name}" 
                 class="modal-image">
            
            <div class="detail-section">
                <h3>Описание</h3>
                <p>${product.description || 'Описание отсутствует'}</p>
            </div>
            
            <div class="detail-section">
                <h3>Цена</h3>
                <p class="product-price">${product.price.toFixed(2)} ₽</p>
            </div>
            
            <div class="detail-section">
                <h3>Отзывы (${product.reviews.length})</h3>
                ${reviewsHTML}
            </div>
        </div>
    `;
    
    modal.style.display = 'block';
}

closeBtn.onclick = () => {
    modal.style.display = 'none';
};

window.onclick = (event) => {
    if (event.target === modal) {
        modal.style.display = 'none';
    }
};

document.addEventListener('DOMContentLoaded', fetchProducts);
