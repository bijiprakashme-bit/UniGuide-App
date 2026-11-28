from flask import Blueprint

support_bp = Blueprint('support', __name__, url_prefix='/support')
from . import routes  # noqa: F401, E402
