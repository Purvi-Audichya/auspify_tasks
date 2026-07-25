from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Task 5 - Online Examination & Product System")

products_db = [
    {"id": 1, "title": "Python Core Certification Exam", "category": "Programming", "price": 49.99, "status": "Available"},
    {"id": 2, "title": "AWS Cloud Architect Assessment", "category": "Cloud", "price": 99.99, "status": "Available"},
    {"id": 3, "title": "FastAPI Web Backend Exam", "category": "Programming", "price": 29.99, "status": "Popular"},
]

@app.get("/api/products")
def get_products(category: str = None, search: str = None):
    """Display product information dynamically with search & filtering."""
    results = products_db
    if category:
        results = [p for p in results if p["category"].lower() == category.lower()]
    if search:
        results = [p for p in results if search.lower() in p["title"].lower()]
    return {"total": len(results), "products": results}

@app.get("/api/products/{product_id}")
def get_product_details(product_id: int):
    """Retrieve detailed product information."""
    for p in products_db:
        if p["id"] == product_id:
            return p
    return {"error": "Product not found"}

@app.get("/", response_class=HTMLResponse)
def render_dashboard():
    return """
    <!DOCTYPE html>
    <html class="dark">
    <head>
        <title>Task 5 - Online Examination System</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-slate-950 text-white p-8 font-sans">
        <div class="max-w-4xl mx-auto space-y-6">
            <h1 class="text-2xl font-bold text-purple-400">Task 5: Online Examination System</h1>
            <div id="productList" class="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">Loading...</div>
        </div>
        <script>
            async function load() {
                const res = await fetch('/api/products');
                const data = await res.json();
                document.getElementById('productList').innerHTML = data.products.map(p => `
                    <div class="p-4 bg-slate-900 border border-slate-800 rounded-xl space-y-2">
                        <p class="font-bold text-purple-300">${p.title}</p>
                        <p class="text-xs text-slate-400">Category: ${p.category} | Price: $${p.price}</p>
                        <span class="text-[10px] bg-purple-500/20 text-purple-300 px-2 py-0.5 rounded">${p.status}</span>
                    </div>
                `).join('');
            }
            window.onload = load;
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8002)