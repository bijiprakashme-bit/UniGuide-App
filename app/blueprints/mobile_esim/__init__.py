from flask import Blueprint

mobile_esim_bp = Blueprint('mobile_esim', __name__, url_prefix='/mobile-esim')
from . import routes  # noqa: F401, E402
