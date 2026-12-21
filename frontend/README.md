# AgriMarket Frontend - Premium Agricultural Marketplace

## 🌾 Overview

A modern, production-quality React frontend for the AgriMarket agricultural marketplace platform. Built with premium UI/UX, smooth animations, glassmorphism effects, and complete backend integration.

**Tagline:** Everything Your Farm Needs, All in One Place

## ✨ Features

### Core Functionality
- ✅ **Product Discovery**: Browse all agricultural products
- ✅ **Smart Search**: Real-time product search with debouncing
- ✅ **Category Filtering**: Filter products by category (Seeds, Fertilizers, etc.)
- ✅ **Shopping Cart**: Add, update, remove products with stock validation
- ✅ **Order Calculation**: Complete order summary with GST and seller grouping
- ✅ **Stock Management**: Real-time stock validation and limits
- ✅ **LocalStorage Persistence**: Cart persists across sessions

### Design Features
- 🎨 **Modern Glassmorphism**: Subtle glass effects on key UI elements
- ✨ **Smooth Animations**: Framer Motion powered transitions
- 📱 **Fully Responsive**: Works perfectly on all devices
- 🌈 **Nature-Inspired Colors**: Green palette perfect for agriculture
- 🎭 **Micro-interactions**: Hover effects, button animations
- 🚀 **Premium UI**: Professional e-commerce design

## 🛠️ Technology Stack

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **Framer Motion** - Animation library
- **React Router DOM** - Client-side routing
- **Axios** - HTTP client
- **Lucide React** - Icon library
- **Sonner** - Toast notifications
- **Context API** - State management

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Navbar.jsx          # Floating navigation bar
│   │   ├── Footer.jsx          # Site footer
│   │   ├── CartDrawer.jsx      # Slide-in cart drawer
│   │   └── ProductCard.jsx     # Product display card
│   ├── pages/
│   │   ├── HomePage.jsx        # Landing page with hero
│   │   ├── MarketplacePage.jsx # Product listing page
│   │   └── CartPage.jsx        # Shopping cart & checkout
│   ├── services/
│   │   ├── api.js              # Axios configuration
│   │   ├── productService.js   # Product API calls
│   │   └── orderService.js     # Order API calls
│   ├── context/
│   │   └── CartContext.jsx     # Cart state management
│   ├── App.jsx                 # Main app component
│   ├── main.jsx                # App entry point
│   └── index.css               # Global styles
├── .env                        # Environment variables
├── tailwind.config.js          # Tailwind configuration
├── vite.config.js              # Vite configuration
└── package.json                # Dependencies
```

## 🚀 Installation & Setup

### Prerequisites
- Node.js 18+ installed
- Backend server running on http://localhost:8000

### Installation Steps

1. **Navigate to frontend directory**
```powershell
cd agrimarket/frontend
```

2. **Install dependencies**
```powershell
npm install
```

3. **Configure environment**
Create `.env` file (already exists):
```env
VITE_API_BASE_URL=http://localhost:8000
```

4. **Start development server**
```powershell
npm run dev
```

Frontend will run at: **http://localhost:5173**

## 📡 API Integration

### Endpoints Used

**Products:**
- `GET /api/products` - Get all products
- `GET /api/products?category={category}` - Filter by category
- `GET /api/products?search={query}` - Search products
- `GET /api/products/{id}` - Get single product

**Categories:**
- `GET /api/categories` - Get all categories

**Orders:**
- `POST /api/orders/calculate` - Calculate order with GST

### Example API Call
```javascript
import { productService } from './services/productService';

// Get all products
const products = await productService.getProducts();

// Search products
const searchResults = await productService.getProducts({ search: 'wheat' });

// Filter by category
const seeds = await productService.getProducts({ category: 'Seeds' });
```

## 🎨 Design System

### Colors
```javascript
Primary Green: #14532D
Emerald: #10B981
Light Green: #DCFCE7
Accent Lime: #D9F99D
Background: #F8FAF5
Dark Text: #17231B
Secondary Text: #647067
```

### Typography
- **Headings**: Manrope (Bold, 600-800)
- **Body**: Inter (Regular, 400-700)

### Key UI Patterns
- Glassmorphism cards with backdrop blur
- Rounded corners (8-16px)
- Soft shadows
- Smooth transitions (300ms)
- Hover scale effects
- Staggered animations

## 🛒 Cart Management

### Features
- Add products to cart
- Update quantities with stock validation
- Remove individual items
- Clear entire cart
- Persist cart in localStorage
- Real-time cart count in navbar
- Stock limit enforcement

### Usage
```javascript
import { useCart } from './context/CartContext';

const { 
  cart, 
  addToCart, 
  removeFromCart, 
  increaseQuantity,
  decreaseQuantity,
  getTotalItems,
  getCartTotal 
} = useCart();
```

## 💰 Order Calculation

### Process
1. User adds products to cart
2. Navigate to cart page
3. Click "Calculate Order"
4. Backend calculates:
   - Seller-wise grouping
   - Subtotal
   - GST (18%)
   - Grand total
5. Display complete breakdown

### Example Response
```json
{
  "seller_groups": [
    {
      "seller": "Seller A",
      "items": [...],
      "seller_subtotal": "1000"
    }
  ],
  "subtotal": "1300",
  "gst_percentage": 18,
  "gst_amount": "234",
  "grand_total": "1534"
}
```

## 📱 Responsive Design

### Breakpoints
- **Mobile**: < 768px
- **Tablet**: 768px - 1024px
- **Desktop**: > 1024px

### Features
- Mobile-first approach
- Responsive navigation with hamburger menu
- Adaptive grid layouts
- Touch-friendly interactions
- Optimized images

## 🧪 Testing the Application

### Manual Testing Checklist

**Homepage:**
- [ ] Hero section loads with animation
- [ ] Categories display dynamically
- [ ] Featured products show correctly
- [ ] All navigation links work

**Marketplace:**
- [ ] Products load from backend
- [ ] Search functionality works
- [ ] Category filtering works
- [ ] Combined search + filter works
- [ ] Product cards display correctly
- [ ] Add to cart works
- [ ] Stock validation works

**Cart:**
- [ ] Cart drawer opens/closes
- [ ] Products display correctly
- [ ] Quantity increase/decrease works
- [ ] Remove product works
- [ ] Stock limits enforced
- [ ] Cart persists on reload
- [ ] Order calculation works
- [ ] Seller grouping displays
- [ ] GST calculation correct

### Mandatory Test Case
Add these products:
- Wheat Seeds × 2
- Urea Fertilizer × 1

Expected calculation:
- **Subtotal**: ₹1,300
- **GST (18%)**: ₹234
- **Grand Total**: ₹1,534

## ⚡ Performance

- Lazy loading images
- Debounced search input
- Optimized re-renders
- Code splitting with Vite
- Smooth 60fps animations
- Fast production builds

## 🎯 Key Features Implementation

### 1. Product Cards
- Image with hover zoom
- Stock status badges
- Category tags
- Price display
- Add to cart button
- Stock availability

### 2. Search & Filter
- Debounced search input
- Real-time filtering
- Category buttons
- Active filter display
- Clear filters option
- Empty state handling

### 3. Cart Drawer
- Slide-in animation
- Backdrop blur
- Product thumbnails
- Quantity controls
- Remove items
- Subtotal preview
- View cart button

### 4. Order Summary
- Cart items display
- Quantity controls
- Stock indicators
- Calculate button
- Loading state
- Seller grouping
- GST breakdown
- Grand total

## 🐛 Error Handling

- Backend connection errors
- Product not found
- Out of stock errors
- Invalid quantities
- Empty cart validation
- Network timeouts
- API error messages

## 📦 Build & Deployment

### Development Build
```powershell
npm run dev
```

### Production Build
```powershell
npm run build
```

### Preview Production Build
```powershell
npm run preview
```

## 🔗 Integration with Backend

The frontend is fully integrated with the FastAPI backend:

1. **Backend URL**: http://localhost:8000
2. **CORS**: Configured for http://localhost:5173
3. **API Contract**: Matches backend schemas exactly
4. **Error Handling**: Maps backend error responses
5. **Data Flow**: Frontend → Backend → Database

## 🎓 For Assessment

This frontend demonstrates:

✅ Modern React best practices
✅ Clean component architecture
✅ State management with Context API
✅ API integration with error handling
✅ Responsive design
✅ Premium UI/UX
✅ Smooth animations
✅ Proper form validation
✅ LocalStorage persistence
✅ Production-ready code quality

## 📸 Screenshots

The application features:
- Beautiful hero section with glassmorphism
- Product grid with hover effects
- Smooth cart drawer
- Professional order summary
- Mobile-responsive design

## 🚀 Future Enhancements

- User authentication
- Order history
- Product reviews
- Wishlist functionality
- Payment integration
- Admin dashboard
- Real-time stock updates

## 💻 Development

### Scripts
- `npm run dev` - Start dev server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

### Code Quality
- ESLint for code linting
- Prettier for formatting
- Component modularity
- Reusable utilities
- Clean code principles

## 📞 Support

For issues or questions:
1. Check console for errors
2. Verify backend is running
3. Check network requests
4. Verify API endpoints
5. Check browser console

---

**Built for Bharat Agrolink Technical Assessment**

Premium agricultural marketplace frontend with modern React, beautiful UI, and complete backend integration.
