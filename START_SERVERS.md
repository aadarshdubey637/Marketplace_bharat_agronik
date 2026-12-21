# 🚀 START AGRIMARKET APPLICATION

## Quick Start Guide

### Step 1: Start Backend (Terminal 1)
```powershell
cd agrimarket/backend
python -m uvicorn app.main:app --reload
```

✅ Backend will run at: **http://localhost:8000**
✅ API Docs available at: **http://localhost:8000/docs**

### Step 2: Start Frontend (Terminal 2)
```powershell
cd agrimarket/frontend
npm run dev
```

✅ Frontend will run at: **http://localhost:5173**

### Step 3: Access Application
Open your browser and navigate to: **http://localhost:5173**

---

## 🧪 Testing the Mandatory Case

1. Open **http://localhost:5173**
2. Click "Explore Marketplace"
3. Add to cart:
   - **Wheat Seeds** × 2
   - **Urea Fertilizer** × 1
4. Click cart icon in navbar
5. Click "View Cart & Checkout"
6. Click "Calculate Order"

### Expected Results:
- **Subtotal**: ₹1,300.00
- **GST (18%)**: ₹234.00
- **Grand Total**: ₹1,534.00

---

## 📸 Features to Demonstrate

### Homepage
- Beautiful hero section with glassmorphism
- Dynamic categories from backend
- Featured products
- Smooth animations

### Marketplace
- Product search (try "wheat")
- Category filtering (try "Seeds")
- Product cards with stock badges
- Add to cart functionality

### Cart
- Quantity controls
- Stock validation
- Order calculation
- Seller grouping
- GST breakdown

---

## 🛠️ Troubleshooting

### Backend not starting?
- Check Python 3.12+ is installed
- Verify you're in `agrimarket/backend` directory
- Run: `pip install -r requirements.txt`

### Frontend not starting?
- Check Node.js 18+ is installed
- Verify you're in `agrimarket/frontend` directory
- Run: `npm install`

### Can't connect?
- Ensure both servers are running
- Check `.env` file has `VITE_API_BASE_URL=http://localhost:8000`
- Clear browser cache

---

## 🎯 Application URLs

- **Frontend**: http://localhost:5173
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

**Ready for Assessment! 🎉**
