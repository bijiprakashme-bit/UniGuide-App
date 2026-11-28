from flask import render_template
from app.blueprints.services import services_bp


SERVICE_MODULES = [
    {'slug': 'mobile-esim', 'endpoint': 'mobile_esim.index', 'name': 'Mobile & eSIM', 'icon': 'smartphone', 'summary': 'Sample UK eSIM plans and activation steps.'},
    {'slug': 'housing', 'endpoint': 'housing.index', 'name': 'Housing', 'icon': 'home_work', 'summary': 'Browse sample student accommodation listings.'},
    {'slug': 'first-night-kits', 'endpoint': 'kits.index', 'name': 'First-Night Kits', 'icon': 'inventory_2', 'summary': 'Choose sleep, kitchen, study and bath essentials.'},
    {'slug': 'groceries', 'endpoint': 'groceries.index', 'name': 'Groceries', 'icon': 'shopping_cart', 'summary': 'Plan demo grocery deliveries and world foods.'},
    {'slug': 'banking-finance', 'endpoint': 'finance.index', 'name': 'Banking & Finance', 'icon': 'account_balance', 'summary': 'UK bank account, NHS, and council tax checklists.'},
    {'slug': 'travel-transit', 'endpoint': 'travel.index', 'name': 'Travel & Transit', 'icon': 'directions_transit', 'summary': 'Sample transit passes and airport transfer enquiries.'},
    {'slug': 'gym-memberships', 'endpoint': 'gyms.index', 'name': 'Gym & Memberships', 'icon': 'fitness_center', 'summary': 'Compare local gyms and send demo enquiries.'},
    {'slug': 'events', 'endpoint': 'events.index', 'name': 'Events', 'icon': 'event', 'summary': 'Discover campus events and RSVP.'},
    {'slug': 'community', 'endpoint': 'community.index', 'name': 'Community', 'icon': 'forum', 'summary': 'Join student groups and societies.'},
]


@services_bp.route('/')
def index():
    return render_template(
        'services/index.html',
        modules=SERVICE_MODULES,
        active='services',
        page_title='All Services',
    )
