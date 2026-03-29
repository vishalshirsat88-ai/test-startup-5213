
from flask import Blueprint

testcase_api_bp = Blueprint('testcase_api', __name__)

@testcase_api_bp.route('/testcase_api')
def testcase_api_home():
    return "testcase_api route working"
