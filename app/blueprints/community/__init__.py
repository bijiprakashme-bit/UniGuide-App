from flask import Blueprint

community_bp = Blueprint('community', __name__, url_prefix='/community')
from . import routes  # noqa: F401, E402
