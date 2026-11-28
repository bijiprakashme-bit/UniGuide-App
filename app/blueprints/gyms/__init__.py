from flask import Blueprint

gyms_bp = Blueprint('gyms', __name__, url_prefix='/gyms')
from . import routes  # noqa: F401, E402
