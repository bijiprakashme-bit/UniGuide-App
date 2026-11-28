from flask import Blueprint

travel_bp = Blueprint('travel', __name__, url_prefix='/travel')
from . import routes  # noqa: F401, E402
