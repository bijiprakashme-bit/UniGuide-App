from flask import Blueprint

kits_bp = Blueprint('kits', __name__, url_prefix='/kits')
from . import routes  # noqa: F401, E402
