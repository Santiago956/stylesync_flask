from flask import Blueprint, jsonify, request
from app.models.category import Category
from pydantic import ValidationError

category_bp = Blueprint('category_bp', __name__, url_prefix='/categories')

# RF: The system must allow a list of categories to be displayed.
@category_bp.route('/', methods=['GET'])
def get_categories():
    return jsonify({"message": "This is the categories page"})  

# RF: The system must allow the creation of new categories.
@category_bp.route('/', methods=['POST'])
def create_category():
    return jsonify({"message": "This is the category creation route"})  

# RF: The system must allow the visualization of the details of a category.
@category_bp.route('/<int:category_id>', methods=['GET'])
def get_category_by_id(category_id):
    return jsonify({"message": f"This is the category {category_id} page with details"})  

# RF: The system must allow the update of a single category.
@category_bp.route('/<int:category_id>', methods=['PUT'])
def update_category(category_id):
    return jsonify({"message": f"This is the category {category_id} page to update"})  

# RF: The system must allow the deletion of a single existant category.
@category_bp.route('/<int:category_id>', methods=['DELETE'])
def delete_category(category_id):
    return jsonify({"message": f"This is the category {category_id} page to delete"})  
