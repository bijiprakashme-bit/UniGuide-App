from flask import Blueprint

housing_bp = Blueprint('housing', __name__, url_prefix='/housing')
from . import routes  # noqa: F401, E402
