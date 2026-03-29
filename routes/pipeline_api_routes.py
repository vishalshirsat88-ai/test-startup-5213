
from flask import Blueprint

pipeline_api_bp = Blueprint('pipeline_api', __name__)

@pipeline_api_bp.route('/pipeline_api')
def pipeline_api_home():
    return "pipeline_api route working"
