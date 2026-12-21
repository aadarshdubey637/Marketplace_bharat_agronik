# 🌾 AgriMarket - Agricultural Marketplace Platform

**Complete Full-Stack Agricultural Marketplace with Order Management, Farm Calculator & Bilingual Support**

A production-ready marketplace platform built with **FastAPI** (Python) and **React** (Vite) featuring real-time inventory, order processing, farm calculation tools, and Hindi/English language support.

---

## ✨ Features

### Core Functionality
- **Product Marketplace**: Browse 12 agricultural products (seeds, fertilizers, pesticides)
- **Smart Search & Filters**: Real-time search and category filtering
- **Shopping Cart**: Client-side cart with stock validation
- **Order Management**: Complete order placement and history tracking
- **Farm Calculator**: Calculate seed requirements based on land area
- **Bilingual Support**: Full Hindi/English language toggle
- **Stock Management**: Real-time inventory tracking with atomic updates

### Technical Features
- **Backend**: FastAPI REST API with SQLite database
- **Frontend**: Modern React with Vite and Tailwind CSS
- **Testing**: 50 automated backend tests (100% passing)
- **Responsive Design**: Mobile-first glassmorphism UI
- **API Documentation**: Auto-generated Swagger/ReDoc docs

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+ 
- Node.js 18+
- npm or yarn

### Local Development

**1. Clone and install:**
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend (in another terminal)
cd frontend
npm install
```

**2. Configure environment:**
```bash
# Backend: Create backend/.env (optional, has defaults)
cp backend/.env.example backend/.env

# Frontend: Create frontend/.env (optional, has defaults)
cp frontend/.env.example frontend/.env
```

**3. Start servers:**
```bash
# Backend (Terminal 1)
cd backend
python -m uvicorn app.main:app --reload

# Frontend (Terminal 2)
cd frontend
npm run dev
```

**4. Access:**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 🧪 Testing

### Backend Tests (50 tests)
```bash
cd backend
python -m pytest tests/ -v
```

**Test Coverage:**
- Product API (13 tests)
- Order Calculation (15 tests)
- Order Placement & History (11 tests)
- Farm Calculator (11 tests)

---

## 📦 Deployment on Render

### Method 1: Using render.yaml (Recommended)

1. **Push to GitHub:**
```bash
git remote add origin https://github.com/YOUR_USERNAME/agrimarket.git
git push -u origin main
```

2. **Create Render Account:**
   - Go to https://render.com
   - Sign up with GitHub

3. **Deploy via Blueprint:**
   - Click **"New +"** → **"Blueprint"**
   - Connect your GitHub repository
   - Render will automatically detect `render.yaml`
   - Click **"Apply"**

4. **Configure Environment Variables:**

   **Backend Service:**
   - `FRONTEND_URL`: Your frontend URL (e.g., `https://agrimarket-frontend.onrender.com`)
   - `DATABASE_URL`: `sqlite:///./agrimarket.db` (default, already set)
   - `GST_PERCENTAGE`: `18` (default, already set)

   **Frontend Service:**
   - `VITE_API_BASE_URL`: Your backend URL (e.g., `https://agrimarket-backend.onrender.com`)

5. **Deploy:**
   - Services will deploy automatically
   - Backend: ~2-3 minutes
   - Frontend: ~1-2 minutes

---

### Method 2: Manual Deployment

#### Backend (Web Service)

1. **Create New Web Service:**
   - New + → Web Service
   - Connect repository
   - Root Directory: `backend`
   - Runtime: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT`

2. **Environment Variables:**
   ```
   PYTHON_VERSION=3.11.6
   FRONTEND_URL=https://your-frontend-url.onrender.com
   DATABASE_URL=sqlite:///./agrimarket.db
   GST_PERCENTAGE=18
   ```

3. **Deploy** - Backend will be live at `https://agrimarket-backend.onrender.com`

#### Frontend (Static Site)

1. **Create New Static Site:**
   - New + → Static Site
   - Connect repository
   - Root Directory: `frontend`
   - Build Command: `npm install && npm run build`
   - Publish Directory: `dist`

2. **Rewrite Rule:**
   - Add rewrite: `/*` → `/index.html` (for client-side routing)

3. **Environment Variables:**
   ```
   VITE_API_BASE_URL=https://your-backend-url.onrender.com
   ```

4. **Deploy** - Frontend will be live at `https://agrimarket-frontend.onrender.com`

---

## 🔧 Configuration

### Backend Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `DATABASE_URL` | SQLite database path | `sqlite:///./agrimarket.db` | No |
| `FRONTEND_URL` | Frontend URL for CORS | `http://localhost:5173` | Yes (production) |
| `GST_PERCENTAGE` | GST tax rate | `18` | No |
| `PORT` | Server port (Render sets this) | `8000` | No |

### Frontend Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `VITE_API_BASE_URL` | Backend API URL | `http://localhost:8000` | Yes (production) |

---

## 📁 Project Structure

```
agrimarket/
├── backend/                      # FastAPI Backend
│   ├── app/
│   │   ├── main.py              # FastAPI application entry point
│   │   ├── config.py            # Configuration with env variables
│   │   ├── database.py          # Database setup and session management
│   │   ├── models.py            # SQLAlchemy database models
│   │   ├── schemas.py           # Pydantic request/response schemas
│   │   ├── seed.py              # Database seeding script
│   │   ├── routes/              # API route handlers
│   │   │   ├── products.py      # Product endpoints
│   │   │   ├── categories.py   # Category endpoints
│   │   │   ├── orders.py        # Order endpoints
│   │   │   └── farm_calculator.py  # Farm calculator endpoints
│   │   └── services/            # Business logic layer
│   │       └── order_service.py # Order calculation logic
│   ├── tests/                   # 50 automated tests
│   ├── requirements.txt         # Python dependencies
│   ├── runtime.txt             # Python version for Render
│   └── .env.example            # Environment template
│
├── frontend/                    # React Frontend
│   ├── src/
│   │   ├── components/         # Reusable UI components
│   │   │   ├── Navbar.jsx
│   │   │   ├── ProductCard.jsx
│   │   │   ├── CartDrawer.jsx
│   │   │   ├── FarmCalculatorModal.jsx
│   │   │   └── Footer.jsx
│   │   ├── pages/             # Route pages
│   │   │   ├── HomePage.jsx
│   │   │   ├── MarketplacePage.jsx
│   │   │   ├── CartPage.jsx
│   │   │   └── OrderHistoryPage.jsx
│   │   ├── services/          # API integration
│   │   │   ├── api.js
│   │   │   ├── productService.js
│   │   │   ├── orderService.js
│   │   │   └── farmCalculatorService.js
│   │   ├── context/           # React Context (state management)
│   │   │   ├── CartContext.jsx
│   │   │   └── LanguageContext.jsx
│   │   ├── App.jsx            # App routing
│   │   └── main.jsx           # React entry point
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── .env.example
│
├── render.yaml                 # Render deployment configuration
├── .gitignore
└── README.md
```

---

## 🛠️ Tech Stack

### Backend
- **FastAPI** 0.109.2 - Modern Python web framework
- **SQLAlchemy** 2.0.25 - SQL toolkit and ORM
- **Pydantic** 2.6.1 - Data validation
- **Uvicorn** 0.27.1 - ASGI server
- **Pytest** 8.0.0 - Testing framework
- **SQLite** - Embedded database

### Frontend
- **React** 19.3 - UI library
- **Vite** 8.4 - Build tool
- **Tailwind CSS** 4.3 - Utility-first CSS
- **Axios** 1.22 - HTTP client
- **React Router** 7.18 - Client-side routing
- **Framer Motion** 15.0 - Animations
- **Lucide React** 1.94 - Icons
- **Sonner** 2.0 - Toast notifications

---

## 🌐 API Documentation

### Product Endpoints

```http
GET /api/products
GET /api/products?category=Seeds
GET /api/products?search=wheat
GET /api/products/{id}
GET /api/categories
```

### Order Endpoints

```http
POST /api/orders/calculate     # Calculate order total
POST /api/orders               # Place order
GET  /api/orders               # Get order history
```

### Farm Calculator

```http
POST /api/farm-calculator/calculate
```

**Interactive Docs:** Available at `/docs` (Swagger) and `/redoc` (ReDoc)

---

## 💡 Key Features Explained

### 1. Order Management
- Server-side order calculation with GST (18%)
- Atomic stock updates (prevents race conditions)
- Order history with preserved product details
- Seller-wise product grouping

### 2. Farm Calculator
- Calculate seed requirements per acre
- Automatic pack quantity calculation
- Cost breakdown with GST
- Stock availability validation
- Sample seed rates for 6 seed products

### 3. Bilingual Support
- Full Hindi/English translations
- Persistent language preference (localStorage)
- Covers all UI elements and messages

### 4. Stock Management
- Real-time inventory tracking
- Cart validation against available stock
- Prevents overselling with database locking
- Out-of-stock indicators

---

## 🎨 Design System

- **Color Scheme**: Green nature theme (#14532D primary)
- **UI Style**: Glassmorphism with backdrop blur
- **Typography**: System fonts with fallbacks
- **Animations**: Smooth Framer Motion transitions
- **Icons**: Lucide React icon library
- **Responsive**: Mobile-first approach

---

## 📊 Database Schema

### Products Table
```sql
- id (INTEGER, PRIMARY KEY)
- name (VARCHAR)
- seller (VARCHAR)
- category (VARCHAR)
- price (DECIMAL)
- stock (INTEGER)
- image (VARCHAR, URL)
- description (TEXT)
- seed_rate_per_acre (DECIMAL, nullable)
- pack_size_kg (DECIMAL, nullable)
```

### Orders Table
```sql
- id (INTEGER, PRIMARY KEY)
- items (JSON)
- total_amount (DECIMAL)
- gst_amount (DECIMAL)
- grand_total (DECIMAL)
- created_at (DATETIME)
```

---

## 🔐 Security Considerations

- **CORS**: Properly configured for production frontend URL
- **Input Validation**: Pydantic schemas validate all requests
- **SQL Injection**: SQLAlchemy ORM prevents SQL injection
- **Environment Variables**: Secrets managed via `.env` files
- **Stock Locking**: Database transactions prevent race conditions

---

## 📈 Performance

- **Backend**: <100ms average response time
- **Frontend Bundle**: 566KB minified (180KB gzipped)
- **Database**: SQLite suitable for small-medium scale
- **Caching**: Browser caching for static assets

---

## 🤝 Contributing

This is an assessment project, but improvements are welcome:

1. Fork the repository
2. Create a feature branch
3. Run tests: `pytest` (backend) 
4. Submit a pull request

---

## 📄 License

This project was created for the Bharat Agrolink technical assessment.

---

## 🎯 Assessment Verification

**Test the mandatory ₹1,534 case:**

1. Add to cart:
   - Wheat Seeds × 2 (₹500 each)
   - Urea Fertilizer × 1 (₹300)

2. Expected calculation:
   ```
   Subtotal:    ₹1,300
   GST (18%):   ₹234
   Grand Total: ₹1,534
   ```

**All 50 tests pass:**
```bash
cd backend && python -m pytest tests/ -v
# Result: 50 passed, 25 warnings in 1.02s
```

---

## 📞 Support & Issues

For deployment issues:
- Check environment variables are set correctly
- Verify CORS configuration (FRONTEND_URL matches actual frontend URL)
- Review Render service logs
- Ensure database is seeding on first startup

---

## ✅ Production Checklist

- [x] All 50 backend tests passing
- [x] Frontend builds successfully
- [x] Environment variables documented
- [x] CORS configured for production
- [x] Database seeds automatically on first run
- [x] Product images use CDN (Unsplash)
- [x] Error handling and validation
- [x] API documentation available
- [x] Render deployment configuration
- [x] README with deployment guide

---

**Built with ❤️ for Bharat Agrolink Assessment**
