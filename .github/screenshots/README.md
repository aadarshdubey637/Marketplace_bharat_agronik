# Screenshots Guide

## How to Add Screenshots

1. **Take Screenshots** of the application:
   - Homepage: https://agrimarket-frontend-ij94.onrender.com
   - Marketplace: https://agrimarket-frontend-ij94.onrender.com/marketplace
   - Cart: https://agrimarket-frontend-ij94.onrender.com/cart
   - Orders: https://agrimarket-frontend-ij94.onrender.com/orders

2. **Save them** in this directory with these names:
   - `homepage.png` (1200x600 or higher)
   - `marketplace.png`
   - `cart.png`
   - `orders.png`
   - `calculator-modal.png`
   - `language-toggle.png`

3. **Update README.md** to use local images:
   ```markdown
   ![Homepage](.github/screenshots/homepage.png)
   ```

## Screenshot Tips

- Use **full-width browser** (1920x1080 or higher)
- **100% zoom** for clarity
- **Hide bookmarks bar** for clean look
- Use **incognito mode** to avoid extensions
- **Windows Snipping Tool** (Win + Shift + S)
- Or use **browser DevTools** (F12) → Device Toolbar → Screenshot

## Recommended Tools

- **Windows**: Snipping Tool, Snip & Sketch
- **Browser**: Firefox Screenshot, Chrome DevTools
- **Online**: screenshot.guru, browserframe.com

## Example Command

```bash
# After adding images, commit them:
git add .github/screenshots/*.png
git commit -m "docs: add application screenshots"
git push origin main
```
