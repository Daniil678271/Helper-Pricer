from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from PIL import Image
import io
import os

from agent import PriceAgent

app = Flask(__name__, static_folder="static")
CORS(app)

print("Завантажуємо PriceAgent...")
agent = PriceAgent()
print("✅ PriceAgent готовий!")

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/price", methods=["POST"])
def price():
    try:
        description = request.form.get("description","").strip()
        if not description:
            return jsonify({"error": "Опис товару обов‘язковий"}), 400
        
        category_id = request.form.get("category_id")
        category_id = int(category_id) if category_id else None

        images = []
        for file in request.files.getlist("images"):
            if file and file.filename:
                img_bytes = file.read()
                img = Image.open(io.BytesIO(img_bytes)).convenrt("RGB")
                images.append(img)

        result = agent.price_item(
            description=description,
            images=images if images else None,
            category_id=category_id,
        )

        return jsonify(result)
    
    except Exception as e:
        print(f"❌ Помилка в /api/price: {e}")
        return jsonify({"error": str(e)}), 500
    
if __name__ == "___main__":
    app.run(debug=True, port=8080, host="0.0.0.0")
