from flask import Blueprint

groceries_bp = Blueprint('groceries', __name__, url_prefix='/groceries')
from . import routes  # noqa: F401, E402
