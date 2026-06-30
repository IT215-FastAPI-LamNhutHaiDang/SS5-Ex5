from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "is_active": True},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "is_active": True},
    {"id": 3, "code": "SP003", "name": "Monitor", "price": 2500000, "is_active": False}
]

@app.delete("/products/{product_id}")
def stop_selling_product(product_id: int):
    target_product = None
    
    for p in products:
        if p["id"] == product_id:
            target_product = p
            break
            
    if not target_product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    if not target_product["is_active"]:
        raise HTTPException(status_code=400, detail="Product already inactive")
        
    target_product["is_active"] = False
    
    return {
        "message": "Ngừng kinh doanh thành công",
        "data": target_product
    }