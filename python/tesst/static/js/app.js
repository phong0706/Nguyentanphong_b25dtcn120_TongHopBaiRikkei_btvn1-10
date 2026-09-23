// API base path mapping
const API_URL = "/api/v1";

// Global application state
let currentUser = null;
let token = localStorage.getItem("token") || null;
let currentCategoryFilter = "all";
let categories = [];
let posts = [];

// DOM Elements
const authPanel = document.getElementById("auth-panel");
const loginCard = document.getElementById("login-card");
const registerCard = document.getElementById("register-card");
const mainContent = document.getElementById("main-content");
const userProfileSection = document.getElementById("user-profile-section");
const btnLoginNav = document.getElementById("btn-login-nav");
const btnLogout = document.getElementById("btn-logout");
const userDisplayName = document.getElementById("user-display-name");
const userAvatar = document.getElementById("user-avatar");
const adminIndicator = document.getElementById("admin-indicator");
const adminCategoryPanel = document.getElementById("admin-category-panel");
const postCreatorPanel = document.getElementById("post-creator-panel");

const loginForm = document.getElementById("login-form");
const registerForm = document.getElementById("register-form");
const categoryForm = document.getElementById("category-form");
const postForm = document.getElementById("post-form");

const categorySelect = document.getElementById("post-category");
const categoryFilters = document.getElementById("category-filters");
const postsFeed = document.getElementById("posts-feed");
const postFileInput = document.getElementById("post-file");
const imagePreviewBox = document.getElementById("image-preview-box");

// Initial Setup
document.addEventListener("DOMContentLoaded", () => {
    initApp();
    setupEventListeners();
});

// App Initialization
async function initApp() {
    if (token) {
        const success = await fetchUserProfile();
        if (success) {
            showDashboard();
            loadCategories();
            loadPosts();
            return;
        }
    }
    showAuth();
    loadPosts(); // Guests can read posts
}

// Setup Event Listeners
function setupEventListeners() {
    // Auth Toggles
    document.getElementById("toggle-to-register").addEventListener("click", () => {
        loginCard.classList.add("hidden");
        registerCard.classList.remove("hidden");
    });
    
    document.getElementById("toggle-to-login").addEventListener("click", () => {
        registerCard.classList.add("hidden");
        loginCard.classList.remove("hidden");
    });

    btnLoginNav.addEventListener("click", () => {
        showAuth();
    });

    btnLogout.addEventListener("click", logout);

    // Form Submissions
    loginForm.addEventListener("submit", handleLogin);
    registerForm.addEventListener("submit", handleRegister);
    categoryForm.addEventListener("submit", handleCreateCategory);
    postForm.addEventListener("submit", handleCreatePost);

    // Image Input preview
    postFileInput.addEventListener("change", handleFilePreview);

    // Header Logo refresh
    document.getElementById("nav-logo").addEventListener("click", () => {
        currentCategoryFilter = "all";
        updateCategoryFiltersUI();
        loadPosts();
    });
}

// Toast Notifications System
function showToast(message, type = "info") {
    const container = document.getElementById("toast-container");
    const toast = document.createElement("div");
    toast.className = `toast ${type}`;
    toast.innerHTML = `
        <div class="toast-content">${message}</div>
    `;
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.style.opacity = "0";
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}

// Fetch user profile
async function fetchUserProfile() {
    try {
        const response = await fetch(`${API_URL}/auth/me`, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });
        const result = await response.json();
        if (result.success) {
            currentUser = result.data;
            return true;
        } else {
            // Token expired or invalid
            logoutSilent();
            return false;
        }
    } catch (err) {
        console.error("Profile error:", err);
        return false;
    }
}

// UI Panel Display Toggles
function showDashboard() {
    authPanel.classList.add("hidden");
    mainContent.classList.remove("hidden");
    btnLoginNav.classList.add("hidden");
    userProfileSection.classList.remove("hidden");
    
    // Fill Profile details
    userDisplayName.textContent = currentUser.full_name || currentUser.email;
    userAvatar.textContent = (currentUser.full_name || currentUser.email).charAt(0).toUpperCase();
    
    // Check role authorization details
    if (currentUser.role === "admin") {
        adminIndicator.classList.remove("hidden");
        adminCategoryPanel.classList.remove("hidden");
        mainContent.classList.add("split-layout");
    } else {
        adminIndicator.classList.add("hidden");
        adminCategoryPanel.classList.add("hidden");
        mainContent.classList.add("split-layout"); // Non-admins can publish too
    }
    postCreatorPanel.classList.remove("hidden");
}

function showAuth() {
    mainContent.classList.add("hidden");
    authPanel.classList.remove("hidden");
    btnLoginNav.classList.remove("hidden");
    userProfileSection.classList.add("hidden");
    
    // Render side-by-side feed or similar details if guest reads posts
    mainContent.classList.remove("split-layout");
    mainContent.classList.remove("hidden");
    postCreatorPanel.classList.add("hidden");
    adminCategoryPanel.classList.add("hidden");
}

// Handle Login
async function handleLogin(e) {
    e.preventDefault();
    const email = document.getElementById("login-email").value.trim();
    const password = document.getElementById("login-password").value;
    
    const formData = new URLSearchParams();
    formData.append("username", email);
    formData.append("password", password);
    
    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: "POST",
            headers: {
                "Content-Type": "application/x-www-form-urlencoded"
            },
            body: formData
        });
        const result = await response.json();
        
        if (result.success) {
            token = result.data.access_token;
            localStorage.setItem("token", token);
            showToast("Login successful!", "success");
            
            await fetchUserProfile();
            showDashboard();
            loadCategories();
            loadPosts();
        } else {
            showToast(result.message || "Login failed", "error");
        }
    } catch (err) {
        showToast("Server connection error during login.", "error");
    }
}

// Handle Register
async function handleRegister(e) {
    e.preventDefault();
    const name = document.getElementById("register-name").value.trim();
    const email = document.getElementById("register-email").value.trim();
    const password = document.getElementById("register-password").value;
    
    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email,
                password: password,
                full_name: name
            })
        });
        const result = await response.json();
        
        if (result.success) {
            showToast("Account created! Please sign in.", "success");
            registerCard.classList.add("hidden");
            loginCard.classList.remove("hidden");
            // Fill login details
            document.getElementById("login-email").value = email;
        } else {
            showToast(result.message || "Registration failed", "error");
        }
    } catch (err) {
        showToast("Server connection error during registration.", "error");
    }
}

// Logout handling
function logout() {
    logoutSilent();
    showToast("Logged out successfully", "info");
    showAuth();
    loadPosts();
}

function logoutSilent() {
    token = null;
    currentUser = null;
    localStorage.removeItem("token");
}

// Load Categories
async function loadCategories() {
    try {
        const response = await fetch(`${API_URL}/categories`);
        const result = await response.json();
        
        if (result.success) {
            categories = result.data;
            renderCategoriesUI();
        }
    } catch (err) {
        console.error("Error loading categories:", err);
    }
}

// Render Categories in dropdowns & filters
function renderCategoriesUI() {
    // Populate select element in post form
    categorySelect.innerHTML = '<option value="" disabled selected>Select a Category</option>';
    categories.forEach(cat => {
        const option = document.createElement("option");
        option.value = cat.id;
        option.textContent = cat.name;
        categorySelect.appendChild(option);
    });

    // Populate filter pills
    const originalFilters = `
        <div class="category-pill ${currentCategoryFilter === 'all' ? 'active' : ''}" data-id="all">All Stories</div>
    `;
    categoryFilters.innerHTML = originalFilters;
    
    categories.forEach(cat => {
        const pill = document.createElement("div");
        pill.className = `category-pill ${currentCategoryFilter == cat.id ? 'active' : ''}`;
        pill.dataset.id = cat.id;
        pill.textContent = cat.name;
        
        pill.addEventListener("click", () => {
            currentCategoryFilter = cat.id;
            updateCategoryFiltersUI();
            renderPostsUI();
        });
        
        categoryFilters.appendChild(pill);
    });

    // Rebind the "All" pill
    categoryFilters.querySelector('[data-id="all"]').addEventListener("click", () => {
        currentCategoryFilter = "all";
        updateCategoryFiltersUI();
        renderPostsUI();
    });
}

function updateCategoryFiltersUI() {
    const pills = categoryFilters.querySelectorAll(".category-pill");
    pills.forEach(pill => {
        if (pill.dataset.id == currentCategoryFilter) {
            pill.classList.add("active");
        } else {
            pill.classList.remove("active");
        }
    });
}

// Handle Create Category (Admin only)
async function handleCreateCategory(e) {
    e.preventDefault();
    const name = document.getElementById("category-name").value.trim();
    const slug = document.getElementById("category-slug").value.trim();
    
    try {
        const response = await fetch(`${API_URL}/categories`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify({ name, slug })
        });
        const result = await response.json();
        
        if (result.success) {
            showToast("Category created successfully!", "success");
            categoryForm.reset();
            loadCategories();
        } else {
            showToast(result.message || "Failed to create category", "error");
        }
    } catch (err) {
        showToast("Error connecting to server.", "error");
    }
}

// Image preview handler
function handleFilePreview() {
    const file = postFileInput.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreviewBox.innerHTML = `<img src="${e.target.result}" alt="Preview">`;
        };
        reader.readAsDataURL(file);
    } else {
        imagePreviewBox.textContent = "No file selected";
    }
}

// Handle Create Post (Multipart Form Data)
async function handleCreatePost(e) {
    e.preventDefault();
    const title = document.getElementById("post-title").value.trim();
    const categoryId = categorySelect.value;
    const content = document.getElementById("post-content").value.trim();
    const file = postFileInput.files[0];
    
    if (!categoryId) {
        showToast("Please choose a category", "error");
        return;
    }
    
    const formData = new FormData();
    formData.append("title", title);
    formData.append("content", content);
    formData.append("category_id", categoryId);
    if (file) {
        formData.append("file", file);
    }
    
    try {
        const response = await fetch(`${API_URL}/posts`, {
            method: "POST",
            headers: {
                "Authorization": `Bearer ${token}`
            },
            body: formData
        });
        const result = await response.json();
        
        if (result.success) {
            showToast("Post published successfully!", "success");
            postForm.reset();
            imagePreviewBox.textContent = "No file selected";
            loadPosts();
        } else {
            showToast(result.message || "Failed to publish post", "error");
        }
    } catch (err) {
        showToast("Error uploading post content.", "error");
    }
}

// Load Posts
async function loadPosts() {
    try {
        const response = await fetch(`${API_URL}/posts`);
        const result = await response.json();
        
        if (result.success) {
            posts = result.data;
            renderPostsUI();
        }
    } catch (err) {
        console.error("Error loading posts:", err);
    }
}

// Render posts in feed section
function renderPostsUI() {
    postsFeed.innerHTML = "";
    
    // Filter posts
    const filteredPosts = currentCategoryFilter === "all"
        ? posts
        : posts.filter(p => p.category_id == currentCategoryFilter);
        
    if (filteredPosts.length === 0) {
        postsFeed.innerHTML = `
            <div class="card" style="grid-column: 1/-1; text-align: center; color: var(--text-secondary); padding: 3rem;">
                No stories published under this category yet.
            </div>
        `;
        return;
    }
    
    filteredPosts.forEach(post => {
        const postCard = document.createElement("article");
        postCard.className = "post-card";
        
        const coverImage = post.cover_image 
            ? post.cover_image 
            : "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?q=80&w=600&auto=format&fit=crop";
            
        // Render category name
        const categoryName = post.category ? post.category.name : "Uncategorized";
        const authorName = post.author ? (post.author.full_name || post.author.email) : "Unknown Author";
        const authorRole = post.author ? post.author.role : "user";
        
        // Show delete button only if current user is author OR admin
        let deleteBtnHtml = "";
        if (currentUser && (currentUser.id === post.user_id || currentUser.role === "admin")) {
            deleteBtnHtml = `
                <button class="btn btn-danger btn-sm btn-delete-post" data-id="${post.id}" style="padding: 0.25rem 0.5rem; font-size: 0.75rem;">
                    Delete
                </button>
            `;
        }
        
        postCard.innerHTML = `
            <div class="post-image">
                <img src="${coverImage}" alt="Cover image">
                <span class="post-category">${categoryName}</span>
            </div>
            <div class="post-body">
                <div>
                    <h3 class="post-title">${post.title}</h3>
                    <p class="post-content">${post.content}</p>
                </div>
                <div class="post-meta">
                    <div class="post-author">
                        <div class="avatar" style="width: 20px; height: 20px; font-size: 0.6rem;">${authorName.charAt(0).toUpperCase()}</div>
                        <span>${authorName}</span>
                        <span class="badge-role ${authorRole}">${authorRole.toUpperCase()}</span>
                    </div>
                    <div class="post-actions">
                        ${deleteBtnHtml}
                    </div>
                </div>
            </div>
        `;
        
        // Bind delete action
        const btnDelete = postCard.querySelector(".btn-delete-post");
        if (btnDelete) {
            btnDelete.addEventListener("click", () => handleDeletePost(post.id));
        }
        
        postsFeed.appendChild(postCard);
    });
}

// Handle Delete Post
async function handleDeletePost(postId) {
    if (!confirm("Are you sure you want to delete this story?")) return;
    
    try {
        const response = await fetch(`${API_URL}/posts/${postId}`, {
            method: "DELETE",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });
        const result = await response.json();
        
        if (result.success) {
            showToast("Story deleted successfully", "success");
            loadPosts();
        } else {
            showToast(result.message || "Failed to delete story", "error");
        }
    } catch (err) {
        showToast("Error connecting to server.", "error");
    }
}
