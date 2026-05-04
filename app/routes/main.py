from flask import Blueprint, jsonify, request
from app.models.user import LoginPayload
from pydantic import ValidationError
from app import db
from bson import ObjectId
from app.models.products import *

main_bp = Blueprint('main_bp', __name__)


# RF: The system must allow the user to authenticate to obtain a token.
@main_bp.route('/login', methods=['POST'])
def login():
    try:
        raw_data = request.get_json()
        login_payload = LoginPayload(**raw_data)
    except ValidationError as e:
        return jsonify({"error": e.errors()}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    if login_payload.username == 'admin' and login_payload.password == '123':
        return jsonify({"message": "Success"})
    else:
        return jsonify({"message": "Invalid credentials"})  

    return jsonify({"message": f"Login successful for user {login_payload.model_dump_json()}", "token": ""}), 200  

# RF: The system must allow a list of products to be displayed.
@main_bp.route('/products', methods=['GET'])
def get_products():
    products_cursor = db.products.find({})
    products_list = [ProductDBModel(**product).model_dump(by_alias=True, exclude_none=True) for product in products_cursor]
    return jsonify(products_list), 200

# RF: The system must allow the creation of new items.
@main_bp.route('/products', methods=['POST'])
def create_product():
    return jsonify({"message": "This is the product creation route"})

# RF: The system must allow the visualization of the details of an item.
@main_bp.route('/product/<product_id>', methods=['GET'])
def get_product_by_id(product_id):
    try:
        product = db.products.find_one({'_id': ObjectId(product_id)})
        if product:
            product_model = ProductDBModel(**product).model_dump(by_alias=True, exclude_none=True)
            return jsonify(product_model), 200
        else:
            return jsonify({"message": "Product not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# RF: The system must allow the update of a single product.
@main_bp.route('/product/<product_id>', methods=['PUT'])
def update_product(product_id):
    return jsonify({"message": f"This is the product {product_id} page to update"})

# RF: The system must allow the deletion of a single existant product.
@main_bp.route('/product/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    return jsonify({"message": f"This is the product {product_id} page to delete"})

# RF: The system must allow the import of sales data through a file.
@main_bp.route('/sales/upload', methods=['POST'])
def upload_sales():
    return jsonify({"message": "This is the sales upload page"})

# RF: The system must allow the export of sales data through a file.
@main_bp.route('/sales/download', methods=['GET'])
def export_sales():
    return jsonify({"message": "This is the sales export page"})    


@main_bp.route('/')
def index():
    return jsonify({"message": "Welcome to StyleSync API"})

