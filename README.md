# 🌾 AgriMarket - Agricultural Marketplace Platform

<div align="center">

![AgriMarket Logo](https://img.shields.io/badge/AgriMarket-Agricultural_Marketplace-14532D?style=for-the-badge&logo=leaf&logoColor=white)

**A Production-Ready Full-Stack Agricultural E-Commerce Platform**

[![Live Demo](https://img.shields.io/badge/Live-Demo-10B981?style=flat-square)](https://agrimarket-frontend-ij94.onrender.com)
[![API Docs](https://img.shields.io/badge/API-Documentation-blue?style=flat-square)](https://agrimarket-backend-1wer.onrender.com/docs)
[![Tests](https://img.shields.io/badge/Tests-50%2F50_Passing-success?style=flat-square)](backend/tests)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

[Live Demo](https://agrimarket-frontend-ij94.onrender.com) • [API Documentation](https://agrimarket-backend-1wer.onrender.com/docs) • [Report Bug](https://github.com/aadarshdubey637/Marketplace_bharat_agronik/issues) • [Request Feature](https://github.com/aadarshdubey637/Marketplace_bharat_agronik/issues)

</div>

---

## 📸 Application Preview

### 🏠 Homepage
![AgriMarket Homepage](https://api.apiflash.com/v1/urltoimage?access_key=placeholder&url=https://agrimarket-frontend-ij94.onrender.com&width=1200&height=600&format=png&fresh=true)
*Modern hero section, featured products, and category navigation*

### 🛒 Marketplace - Product Listing
![Product Marketplace](https://api.apiflash.com/v1/urltoimage?access_key=placeholder&url=https://agrimarket-frontend-ij94.onrender.com/marketplace&width=1200&height=600&format=png&fresh=true)
*Browse 12 agricultural products with smart search and category filters*

### 📦 Shopping Cart & Order Summary
![Shopping Cart](https://api.apiflash.com/v1/urltoimage?access_key=placeholder&url=https://agrimarket-frontend-ij94.onrender.com/cart&width=1200&height=600&format=png&fresh=true)
*Review cart items with automatic GST calculation (18%) and seller grouping*

### 📋 Order History
![Order History](https://api.apiflash.com/v1/urltoimage?access_key=placeholder&url=https://agrimarket-frontend-ij94.onrender.com/orders&width=1200&height=600&format=png&fresh=true)
*Track all placed orders with complete details and timestamps*

<details>
<summary>🌐 More Features (Click to expand)</summary>

### 🧮 Farm Calculator
*Calculate seed requirements based on land area - opens as modal on seed products*

![Farm Calculator Demo](https://img.shields.io/badge/Feature-Farm_Calculator-10B981?style=for-the-badge)

### 🌐 Bilingual Support (Hindi/English)
*One-click language toggle in navbar - all UI elements translated*

![Language Toggle](https://img.shields.io/badge/Languages-Hindi_%7C_English-14532D?style=for-the-badge)

</details>

---

### ✨ Try It Live

<div align="center">

| 🎯 Feature | 🔗 Live URL | 📝 Description |
|------------|------------|----------------|
| **Homepage** | [Visit →](https://agrimarket-frontend-ij94.onrender.com) | Hero section with featured products |
| **Marketplace** | [Browse →](https://agrimarket-frontend-ij94.onrender.com/marketplace) | 12 products with real-time search |
| **Shopping Cart** | [View Cart →](https://agrimarket-frontend-ij94.onrender.com/cart) | GST calculation & order preview |
| **Order History** | [My Orders →](https://agrimarket-frontend-ij94.onrender.com/orders) | Track placed orders |
| **API Docs** | [Swagger UI →](https://agrimarket-backend-1wer.onrender.com/docs) | Interactive API documentation |

**💡 Quick Test Flow**: 
1. Browse Marketplace → 2. Add Products → 3. View Cart → 4. Place Order → 5. Check History

</div>

---

## 🎯 Overview

AgriMarket is a comprehensive agricultural marketplace platform connecting farmers with quality agricultural products. Built with modern technologies and production-ready practices, it features real-time inventory management, order processing, farm calculation tools, and bilingual support (Hindi/English).

### 🌟 Key Features

- **🛒 Product Marketplace**: Browse 12 agricultural products across 3 categories
- **🔍 Smart Search & Filters**: Real-time search and category-based filtering
- **📦 Order Management**: Complete order placement and history tracking
- **🧮 Farm Calculator**: Calculate seed requirements based on land area with GST
- **🌐 Bilingual Support**: Full Hindi/English language toggle
- **📊 Stock Management**: Real-time inventory with atomic database updates
- **💳 GST Integration**: Automatic 18% GST calculation on all orders
- **📱 Responsive Design**: Mobile-first approach with glassmorphism UI
- **🔒 Secure API**: RESTful API with proper validation and error handling

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                          │
│  ┌─────────────────────────────────────────────────────┐   │
│  │          React Frontend (Vite + Tailwind)           │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐ │   │
│  │  │  Pages   │  │Components│  │  Context/State   │ │   │
│  │  │          │  │          │  │                  │ │   │
│  │  │ • Home   │  │ • Navbar │  │ • CartContext    │ │   │
│  │  │ • Market │  │ • Product│  │ • LanguageContext│ │   │
│  │  │ • Cart   │  │ • Cart   │  │                  │ │   │
│  │  │ • Orders │  │ • Footer │  │                  │ │   │
│  │  └──────────┘  └──────────┘  └──────────────────┘ │   │
│  └─────────────────────────────────────────────────────┘   │
└──────────────────────┬──────────────────────────────────────┘
                       │ HTTPS/REST API
                       │ (Axios Service Layer)
┌──────────────────────▼──────────────────────────────────────┐
│                      API LAYER                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │         FastAPI Backend (Python 3.11)               │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐ │   │
│  │  │  Routes  │  │ Services │  │     Schemas      │ │   │
│  │  │          │  │          │  │                  │ │   │
│  │  │ • Products│ │• Order   │  │ • Pydantic       │ │   │
│  │  │ • Orders │  │  Service │  │   Validation     │ │   │
│  │  │ • Calc   │  │          │  │ • Request/       │ │   │
│  │  │          │  │          │  │   Response       │ │   │
│  │  └──────────┘  └──────────┘  └──────────────────┘ │   │
│  └─────────────────────────────────────────────────────┘   │
└──────────────────────┬──────────────────────────────────────┘
                       │ SQLAlchemy ORM
┌──────────────────────▼──────────────────────────────────────┐
│                   DATABASE LAYER                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │                  SQLite Database                     │   │
│  │  ┌──────────────────┐    ┌──────────────────┐     │   │
│  │  │  Products Table  │    │   Orders Table   │     │   │
│  │  │                  │    │                  │     │   │
│  │  │ • id (PK)        │    │ • id (PK)        │     │   │
│  │  │ • name           │    │ • items (JSON)   │     │   │
│  │  │ • category       │    │ • total_amount   │     │   │
│  │  │ • price          │    │ • gst_amount     │     │   │
│  │  │ • stock          │    │ • grand_total    │     │   │
│  │  │ • image_url      │    │ • created_at     │     │   │
│  │  │ • description    │    │                  │     │   │
│  │  │ • seed_rate      │    │                  │     │   │
│  │  │ • pack_size      │    │                  │     │   │
│  │  └──────────────────┘    └──────────────────┘     │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 Data Flow Diagram

```
┌──────────┐         ┌──────────┐         ┌──────────┐         ┌──────────┐
│          │         │          │         │          │         │          │
│  User    │────────▶│ React UI │────────▶│ FastAPI  │────────▶│ SQLite   │
│  Browser │         │ (Vite)   │         │ Backend  │         │ Database │
│          │◀────────│          │◀────────│          │◀────────│          │
└──────────┘         └──────────┘         └──────────┘         └──────────┘
     │                    │                     │                    │
     │                    │                     │                    │
     ▼                    ▼                     ▼                    ▼
 User Input         State Mgmt            Business              Data
 Language          Cart Context            Logic              Persistence
 Selection         API Calls            Validation           Transactions
 Cart Actions      Routing              GST Calc             Stock Updates
```

---

## 🛠️ Tech Stack

### **Frontend**
- **Framework**: React 19.3
- **Build Tool**: Vite 8.4
- **Styling**: Tailwind CSS 4.3
- **HTTP Client**: Axios 1.22
- **Routing**: React Router DOM 7.18
- **Animations**: Framer Motion 15.0
- **Icons**: Lucide React 1.94
- **Notifications**: Sonner 2.0

### **Backend**
- **Framework**: FastAPI 0.109.2
- **Server**: Uvicorn 0.27.1
- **ORM**: SQLAlchemy 2.0.25
- **Database**: SQLite
- **Validation**: Pydantic 2.6.1
- **Testing**: Pytest 8.0.0
- **HTTP Client**: HTTPX 0.26.0

### **Deployment**
- **Platform**: Render
- **CI/CD**: GitHub Integration
- **Backend**: Web Service (Python 3.11.6)
- **Frontend**: Static Site
- **Environment**: Production

---

## 📂 Project Structure

```
agrimarket/
├── backend/                      # FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # Application entry point
│   │   ├── config.py            # Configuration management
│   │   ├── database.py          # Database setup
│   │   ├── models.py            # SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── seed.py              # Database seeding
│   │   ├── routes/              # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── products.py      # Product endpoints
│   │   │   ├── categories.py   # Category endpoints
│   │   │   ├── orders.py        # Order endpoints
│   │   │   └── farm_calculator.py # Calculator endpoints
│   │   └── services/            # Business logic
│   │       ├── __init__.py
│   │       └── order_service.py # Order calculations
│   ├── tests/                   # Test suite (50 tests)
│   │   ├── conftest.py          # Test fixtures
│   │   ├── test_products.py     # Product tests
│   │   ├── test_orders.py       # Order tests
│   │   ├── test_place_order.py  # Order placement tests
│   │   └── test_farm_calculator.py # Calculator tests
│   ├── requirements.txt         # Python dependencies
│   ├── runtime.txt             # Python version
│   └── .env.example            # Environment template
│
├── frontend/                    # React Frontend
│   ├── src/
│   │   ├── components/         # Reusable components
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
│   │   ├── context/           # React Context
│   │   │   ├── CartContext.jsx
│   │   │   └── LanguageContext.jsx
│   │   ├── App.jsx            # App routing
│   │   ├── main.jsx           # React entry
│   │   └── index.css          # Global styles
│   ├── public/
│   │   ├── favicon.svg
│   │   └── icons.svg
│   ├── package.json
│   ├── vite.config.js
│   └── .env.example
│
├── render.yaml                 # Render deployment config
├── .gitignore
├── DEPLOYMENT.md              # Deployment guide
└── README.md                  # This file
```

---

## 🚀 Quick Start

### Prerequisites

- **Node.js** 18+ and npm
- **Python** 3.11+
- **Git**

### Local Development

**1. Clone the repository:**
```bash
git clone https://github.com/aadarshdubey637/Marketplace_bharat_agronik.git
cd Marketplace_bharat_agronik
```

**2. Backend Setup:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Backend will run at: `http://localhost:8000`

**3. Frontend Setup:**
```bash
cd frontend
npm install
npm run dev
```

Frontend will run at: `http://localhost:5173`

**4. Access the Application:**
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🧪 Testing

### Backend Tests

```bash
cd backend
python -m pytest tests/ -v
```

**Test Coverage:**
- ✅ **50 tests** (100% passing)
- Product API: 13 tests
- Order Calculation: 15 tests
- Order Placement: 11 tests
- Farm Calculator: 11 tests

---

## 🌐 API Documentation

### Base URLs
- **Local**: http://localhost:8000
- **Production**: https://agrimarket-backend-1wer.onrender.com

### Endpoints

#### Products
```
GET  /api/products              # Get all products
GET  /api/products?category={c} # Filter by category
GET  /api/products?search={q}   # Search products
GET  /api/products/{id}         # Get single product
GET  /api/categories            # Get all categories
```

#### Orders
```
POST /api/orders/calculate      # Calculate order total
POST /api/orders                # Place new order
GET  /api/orders                # Get order history
```

#### Farm Calculator
```
POST /api/farm-calculator/calculate  # Calculate seed requirements
```

### Example Request

```bash
curl -X POST "https://agrimarket-backend-1wer.onrender.com/api/orders/calculate" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {"product_id": 1, "quantity": 2},
      {"product_id": 2, "quantity": 1}
    ]
  }'
```

### Example Response

```json
{
  "subtotal": "1300.00",
  "gst_percentage": 18,
  "gst_amount": "234.00",
  "grand_total": "1534.00",
  "sellers": {
    "Seller A": {
      "products": [{"id": 1, "name": "Wheat Seeds", ...}],
      "subtotal": "1000.00"
    },
    "Seller B": {
      "products": [{"id": 2, "name": "Urea Fertilizer", ...}],
      "subtotal": "300.00"
    }
  }
}
```

**Interactive Documentation**: Visit `/docs` for Swagger UI

---

## 🔒 Environment Variables

### Backend (.env)

```env
# Application
APP_NAME=AgriMarket API
APP_VERSION=1.0.0

# Database
DATABASE_URL=sqlite:///./agrimarket.db

# CORS
FRONTEND_URL=https://agrimarket-frontend-ij94.onrender.com

# Business
GST_PERCENTAGE=18
```

### Frontend (.env)

```env
# Backend API
VITE_API_BASE_URL=https://agrimarket-backend-1wer.onrender.com
```

---

## 🚢 Deployment

### Deploy on Render

**1. Push to GitHub:**
```bash
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git push -u origin main
```

**2. Create Render Account:**
- Visit https://render.com
- Sign up with GitHub

**3. Deploy via Blueprint:**
- Click **"New +"** → **"Blueprint"**
- Select your repository
- Render detects `render.yaml` automatically
- Click **"Apply"**

**4. Configure Environment Variables:**

Backend:
```
FRONTEND_URL = https://your-frontend-url.onrender.com
```

Frontend:
```
VITE_API_BASE_URL = https://your-backend-url.onrender.com
```

**Deployment Time**: ~5-10 minutes

📖 **Full deployment guide**: See [DEPLOYMENT.md](DEPLOYMENT.md)

---

## 💡 Key Features Explained

### 1. Order Management System
- **Server-side validation** with Pydantic schemas
- **Atomic stock updates** using database transactions
- **Order history** with preserved product details
- **GST calculation** (18%) with breakdown
- **Seller grouping** in order summaries

### 2. Farm Calculator
- Calculate **seed requirements** per acre
- Automatic **pack quantity** calculation (ceiling)
- **Cost breakdown** with GST
- **Stock validation** before purchase
- Sample seed rates for 6 products (marked as SAMPLE)

### 3. Bilingual Support
- **Full translations** (Hindi/English)
- **Persistent preference** (localStorage)
- **Language context** using React Context API
- Covers all UI elements, messages, and labels

### 4. Stock Management
- **Real-time inventory tracking**
- **Cart validation** against available stock
- **Atomic updates** prevent race conditions
- **Out-of-stock indicators**
- **Stock deduction** on order placement

---

## 📊 Database Schema

### Products Table

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| name | VARCHAR | Product name |
| seller | VARCHAR | Seller name |
| category | VARCHAR | Product category (Seeds/Fertilizers/Pesticides) |
| price | DECIMAL | Unit price |
| stock | INTEGER | Available quantity |
| image | VARCHAR | Image URL (Unsplash CDN) |
| description | TEXT | Product description |
| seed_rate_per_acre | DECIMAL | Seed rate (nullable, for seeds) |
| pack_size_kg | DECIMAL | Pack size in kg (nullable) |

### Orders Table

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| items | JSON | Order items array |
| total_amount | DECIMAL | Subtotal before GST |
| gst_amount | DECIMAL | GST amount (18%) |
| grand_total | DECIMAL | Total after GST |
| created_at | DATETIME | Order timestamp |

---

## 🎨 Design System

### Color Palette
- **Primary**: `#14532D` (Dark Green)
- **Primary Light**: `#10B981` (Emerald)
- **Primary Pale**: `#DCFCE7` (Light Green)
- **Accent**: `#D9F99D` (Lime)
- **Background**: `#F8FAF5` (Off White)
- **Dark**: `#17231B`
- **Secondary**: `#647067` (Gray)
- **Border**: `#E5EAE3`

### Typography
- **Display Font**: Manrope (Headings)
- **Body Font**: Inter (Text)
- **System Fallbacks**: system-ui, sans-serif

### UI Style
- **Glassmorphism** effects with backdrop blur
- **Smooth animations** using Framer Motion
- **Rounded corners** (12px - 24px)
- **Shadow depths** for elevation
- **Responsive breakpoints**: sm, md, lg, xl

---

## 🔐 Security Features

- **CORS Configuration**: Environment-based origin control
- **Input Validation**: Pydantic schemas validate all requests
- **SQL Injection Prevention**: SQLAlchemy ORM protection
- **Environment Secrets**: `.env` files not committed
- **Stock Locking**: Database transactions prevent race conditions
- **Error Handling**: Graceful error messages (no stack traces)

---

## 📈 Performance

- **Backend Response Time**: <100ms average
- **Frontend Bundle Size**: 566KB minified (180KB gzipped)
- **Database**: SQLite suitable for small-medium scale
- **Build Time**: 1.77s (Vite production build)
- **Test Execution**: 1.02s (50 tests)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Development Guidelines
- Follow existing code style
- Write tests for new features
- Update documentation
- Run tests before committing

---

## 🐛 Bug Reports & Feature Requests

Found a bug or have a feature request?

- **Report Bug**: [Create an issue](https://github.com/aadarshdubey637/Marketplace_bharat_agronik/issues/new?template=bug_report.md)
- **Request Feature**: [Create an issue](https://github.com/aadarshdubey637/Marketplace_bharat_agronik/issues/new?template=feature_request.md)

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Aadarsh Dubey**

- GitHub: [@aadarshdubey637](https://github.com/aadarshdubey637)
- Repository: [Marketplace_bharat_agronik](https://github.com/aadarshdubey637/Marketplace_bharat_agronik)

---

## 🙏 Acknowledgments

- **FastAPI** for the excellent Python framework
- **React** team for the powerful UI library
- **Tailwind CSS** for utility-first styling
- **Unsplash** for product images
- **Render** for deployment platform
- **Bharat Agrolink** for the opportunity

---

## 📞 Support

Need help? Here's how to get support:

1. **Documentation**: Check [DEPLOYMENT.md](DEPLOYMENT.md) for deployment help
2. **API Docs**: Visit https://agrimarket-backend-1wer.onrender.com/docs
3. **Issues**: Open a [GitHub Issue](https://github.com/aadarshdubey637/Marketplace_bharat_agronik/issues)
4. **Email**: Contact through GitHub

---

## 🗺️ Roadmap

### Phase 1: Core Features ✅
- [x] Product marketplace
- [x] Shopping cart
- [x] Order management
- [x] Bilingual support
- [x] Farm calculator

### Phase 2: Enhancements 🚧
- [ ] User authentication
- [ ] Payment gateway integration
- [ ] Seller dashboard
- [ ] Product reviews
- [ ] Advanced filtering

### Phase 3: Scale 📈
- [ ] PostgreSQL migration
- [ ] Redis caching
- [ ] Elasticsearch for search
- [ ] Mobile app (React Native)
- [ ] Admin panel

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

Made with ❤️ for farmers and agricultural communities

[Live Demo](https://agrimarket-frontend-ij94.onrender.com) • [API Docs](https://agrimarket-backend-1wer.onrender.com/docs) • [GitHub](https://github.com/aadarshdubey637/Marketplace_bharat_agronik)

</div>
