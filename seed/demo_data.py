"""
Demo data seeder for UniGuide.
Run via: flask seed-demo
"""
from __future__ import annotations

import json
from datetime import date, datetime, timedelta
from decimal import Decimal

from werkzeug.security import generate_password_hash

from app.extensions import db
from app.models.checklist import ChecklistTask, UserChecklistItem
from app.models.community import CommunityGroup, GroupMembership
from app.models.event import Event, EventRsvp
from app.models.finance import FinanceGuide, UserFinanceProgress
from app.models.grocery import GroceryCategory, GroceryProduct
from app.models.gym import GymListing
from app.models.housing import HousingFavourite, HousingListing
from app.models.kit import KitCategory, KitItem, KitOrder, KitOrderItem
from app.models.notification import Notification
from app.models.profile import Profile
from app.models.support import SupportTicket
from app.models.travel import TransitInfo
from app.models.university import University
from app.models.user import User


def get_or_create(model, defaults=None, **kwargs):
    """Return (instance, created) without duplicating existing records."""
    instance = db.session.query(model).filter_by(**kwargs).first()
    if instance:
        return instance, False
    instance = model(**{**kwargs, **(defaults or {})})
    db.session.add(instance)
    return instance, True


def seed() -> None:
    """Idempotent seed function creating all demo data."""
    print("Starting idempotent seed...")

    now = datetime.utcnow()

    # 1. Universities
    universities = [
        {
            'name': 'Newcastle University',
            'slug': 'newcastle-university',
            'city': 'Newcastle',
            'website_url': 'https://www.ncl.ac.uk',
            'is_active': True,
        },
        {
            'name': 'Northumbria University',
            'slug': 'northumbria-university',
            'city': 'Newcastle',
            'website_url': 'https://www.northumbria.ac.uk',
            'is_active': True,
        },
        {
            'name': 'Durham University',
            'slug': 'durham-university',
            'city': 'Durham',
            'website_url': 'https://www.dur.ac.uk',
            'is_active': True,
        },
        {
            'name': 'Sunderland University',
            'slug': 'sunderland-university',
            'city': 'Sunderland',
            'website_url': 'https://www.sunderland.ac.uk',
            'is_active': True,
        },
    ]
    for uni_data in universities:
        slug = uni_data['slug']
        defaults = {k: v for k, v in uni_data.items() if k != 'slug'}
        get_or_create(University, defaults=defaults, slug=slug)

    # 2. Users + Profiles
    alex, _ = get_or_create(
        User,
        defaults={
            'password_hash': generate_password_hash('UniGuideDemo1!'),
            'role': 'student',
            'is_active': True,
        },
        email='alex.student@uniguide.local',
    )
    sam, _ = get_or_create(
        User,
        defaults={
            'password_hash': generate_password_hash('UniGuideDemo2!'),
            'role': 'student',
            'is_active': True,
        },
        email='sam.student@uniguide.local',
    )
    admin, _ = get_or_create(
        User,
        defaults={
            'password_hash': generate_password_hash('UniGuideAdmin1!'),
            'role': 'admin',
            'is_active': True,
        },
        email='admin@uniguide.local',
    )
    db.session.flush()

    get_or_create(
        Profile,
        defaults={
            'display_name': 'Alex Johnson',
            'university': 'Newcastle University',
            'course': 'Computer Science',
            'city': 'Newcastle',
            'arrival_date': date(2025, 9, 15),
            'dietary_preference': 'vegetarian',
            'language_preference': 'en',
        },
        user_id=alex.id,
    )
    get_or_create(
        Profile,
        defaults={
            'display_name': 'Sam Patel',
            'university': 'Northumbria University',
            'course': 'Business Management',
            'city': 'Newcastle',
            'arrival_date': date(2025, 9, 20),
            'dietary_preference': 'halal',
            'language_preference': 'en',
        },
        user_id=sam.id,
    )
    get_or_create(
        Profile,
        defaults={
            'display_name': 'UniGuide Admin',
            'university': None,
            'city': 'Newcastle',
            'language_preference': 'en',
        },
        user_id=admin.id,
    )

    # 3. Checklist Tasks
    tasks_data = [
        {'slug': 'activate-esim', 'title': 'Activate your UK eSIM', 'subtitle': 'Get connected before arrival', 'sort_order': 1, 'module_slug': 'mobile-esim'},
        {'slug': 'shortlist-housing', 'title': 'Shortlist accommodation', 'subtitle': 'Find your new home', 'sort_order': 2, 'module_slug': 'housing'},
        {'slug': 'choose-kit', 'title': 'Choose a first-night kit', 'subtitle': 'Plan your arrival essentials', 'sort_order': 3, 'module_slug': 'first-night-kits'},
        {'slug': 'explore-community', 'title': 'Explore the community', 'subtitle': 'Meet people across universities', 'sort_order': 4, 'module_slug': 'community'},
        {'slug': 'open-bank-account', 'title': 'Open a UK bank account', 'subtitle': 'Get your finances sorted', 'sort_order': 5, 'module_slug': 'banking-finance'},
        {'slug': 'register-gp', 'title': 'Register with a GP', 'subtitle': 'Access NHS healthcare', 'sort_order': 6, 'module_slug': 'banking-finance'},
        {'slug': 'plan-groceries', 'title': 'Plan your first grocery order', 'subtitle': 'Stock up on essentials', 'sort_order': 7, 'module_slug': 'groceries'},
        {'slug': 'explore-events', 'title': 'Find your first event', 'subtitle': 'Meet your community', 'sort_order': 8, 'module_slug': 'events'},
    ]
    tasks_by_slug = {}
    for task_data in tasks_data:
        slug = task_data['slug']
        defaults = {k: v for k, v in task_data.items() if k != 'slug'}
        defaults['is_active'] = True
        task_obj, _ = get_or_create(ChecklistTask, defaults=defaults, slug=slug)
        tasks_by_slug[slug] = task_obj
    db.session.flush()

    # 4. UserChecklistItems
    for slug in ('activate-esim', 'shortlist-housing', 'choose-kit'):
        get_or_create(
            UserChecklistItem,
            defaults={'is_complete': True, 'completed_at': now},
            user_id=alex.id,
            task_id=tasks_by_slug[slug].id,
        )
    get_or_create(
        UserChecklistItem,
        defaults={'is_complete': True, 'completed_at': now},
        user_id=sam.id,
        task_id=tasks_by_slug['activate-esim'].id,
    )

    # 5. Housing Listings
    listings_data = [
        {
            'slug': 'jesmond-ensuite-room',
            'title': 'En-suite Room in Jesmond Victorian House',
            'description': 'Sample listing · Spacious en-suite room in a well-maintained Victorian terraced house. Close to Newcastle University and Jesmond Metro station. Shared kitchen and lounge.',
            'address': '14 Osborne Road',
            'area': 'Jesmond',
            'city': 'Newcastle',
            'postcode': 'NE2 2AA',
            'room_type': 'ensuite',
            'rent_pcm': Decimal('650.00'),
            'bedrooms': 1,
            'bathrooms': 1,
            'amenities': json.dumps(['WiFi', 'Bills included', 'Metro nearby', 'Furnished', 'Washing machine']),
            'images': json.dumps([]),
            'available_from': date(2025, 9, 1),
            'is_verified': True,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'heaton-house-share',
            'title': 'House Share in Heaton — 4 Bedrooms',
            'description': 'Sample listing · Modern 4-bedroom house share in popular Heaton area. Large shared kitchen, garden, and fast broadband. 15 minutes from city centre by bus.',
            'address': '32 Cardigan Terrace',
            'area': 'Heaton',
            'city': 'Newcastle',
            'postcode': 'NE6 5NZ',
            'room_type': 'house_share',
            'rent_pcm': Decimal('520.00'),
            'bedrooms': 4,
            'bathrooms': 2,
            'amenities': json.dumps(['WiFi', 'Garden', 'Bus nearby', 'Furnished', 'Washing machine']),
            'images': json.dumps([]),
            'available_from': date(2025, 9, 1),
            'is_verified': True,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'city-centre-studio',
            'title': 'Self-contained Studio in City Centre',
            'description': 'Sample listing · Compact studio apartment in Newcastle city centre. Fully self-contained with kitchenette and shower room. Ideal for single students wanting independence.',
            'address': '8 Pilgrim Street',
            'area': 'City Centre',
            'city': 'Newcastle',
            'postcode': 'NE1 6QG',
            'room_type': 'studio',
            'rent_pcm': Decimal('850.00'),
            'bedrooms': 0,
            'bathrooms': 1,
            'amenities': json.dumps(['WiFi', 'Bills included', 'City centre', 'Furnished', 'Gym access']),
            'images': json.dumps([]),
            'available_from': date(2025, 8, 15),
            'is_verified': True,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'sandyford-shared-room',
            'title': 'Shared Room in Sandyford Student House',
            'description': 'Sample listing · Budget-friendly shared room in a large student house. Great social atmosphere. Close to Northumbria University campus.',
            'address': '5 Forsyth Road',
            'area': 'Sandyford',
            'city': 'Newcastle',
            'postcode': 'NE2 3DH',
            'room_type': 'shared',
            'rent_pcm': Decimal('380.00'),
            'bedrooms': 6,
            'bathrooms': 2,
            'amenities': json.dumps(['WiFi', 'Northumbria nearby', 'Furnished', 'Shared kitchen']),
            'images': json.dumps([]),
            'available_from': date(2025, 9, 1),
            'is_verified': False,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'arthurs-hill-ensuite',
            'title': "En-suite Room in Arthur's Hill",
            'description': 'Sample listing · Well-maintained en-suite room in a friendly student house. Quiet residential area with good transport links. Recently refurbished bathroom.',
            'address': '19 Stanhope Street',
            'area': "Arthur's Hill",
            'city': 'Newcastle',
            'postcode': 'NE4 5NA',
            'room_type': 'ensuite',
            'rent_pcm': Decimal('580.00'),
            'bedrooms': 5,
            'bathrooms': 3,
            'amenities': json.dumps(['WiFi', 'Bills included', 'Furnished', 'Near bus routes']),
            'images': json.dumps([]),
            'available_from': date(2025, 9, 15),
            'is_verified': True,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'fenham-house-share',
            'title': 'Large House Share in Fenham',
            'description': 'Sample listing · Spacious 5-bedroom house share in Fenham. Large garden and communal areas. Good value for money with all bills included.',
            'address': '67 Claremont Road',
            'area': 'Fenham',
            'city': 'Newcastle',
            'postcode': 'NE4 9AG',
            'room_type': 'house_share',
            'rent_pcm': Decimal('490.00'),
            'bedrooms': 5,
            'bathrooms': 2,
            'amenities': json.dumps(['WiFi', 'Bills included', 'Garden', 'Furnished', 'Parking']),
            'images': json.dumps([]),
            'available_from': date(2025, 9, 1),
            'is_verified': False,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'spital-tongues-studio',
            'title': 'Studio Apartment near RVI',
            'description': 'Sample listing · Self-contained studio near the Royal Victoria Infirmary. Quiet area, ideal for medical or science students. Bike storage available.',
            'address': '3 Richardson Road',
            'area': 'Spital Tongues',
            'city': 'Newcastle',
            'postcode': 'NE2 4AX',
            'room_type': 'studio',
            'rent_pcm': Decimal('720.00'),
            'bedrooms': 0,
            'bathrooms': 1,
            'amenities': json.dumps(['WiFi', 'Bike storage', 'Quiet area', 'Furnished']),
            'images': json.dumps([]),
            'available_from': date(2025, 8, 1),
            'is_verified': True,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'benton-house-share',
            'title': 'Modern House Share in Benton',
            'description': 'Sample listing · Modern newly-built house share in Benton. Metro line nearby for easy commute. Great for students wanting suburban living.',
            'address': '12 Front Street',
            'area': 'Benton',
            'city': 'Newcastle',
            'postcode': 'NE7 7EL',
            'room_type': 'house_share',
            'rent_pcm': Decimal('460.00'),
            'bedrooms': 4,
            'bathrooms': 2,
            'amenities': json.dumps(['WiFi', 'Metro nearby', 'Modern fixtures', 'Furnished', 'Driveway']),
            'images': json.dumps([]),
            'available_from': date(2025, 10, 1),
            'is_verified': True,
            'is_active': True,
            'data_source': 'sample',
        },
    ]
    listings_by_slug = {}
    for listing_data in listings_data:
        slug = listing_data['slug']
        defaults = {k: v for k, v in listing_data.items() if k != 'slug'}
        listing_obj, _ = get_or_create(HousingListing, defaults=defaults, slug=slug)
        listings_by_slug[slug] = listing_obj
    db.session.flush()

    # 6. HousingFavourites
    get_or_create(
        HousingFavourite,
        user_id=alex.id,
        listing_id=listings_by_slug['jesmond-ensuite-room'].id,
    )

    # 7. Grocery Categories + Products
    grocery_categories_data = [
        {'name': 'South Asian', 'slug': 'south-asian', 'emoji': '🌶️', 'sort_order': 1},
        {'name': 'East Asian', 'slug': 'east-asian', 'emoji': '🍜', 'sort_order': 2},
        {'name': 'Middle Eastern', 'slug': 'middle-eastern', 'emoji': '🫔', 'sort_order': 3},
        {'name': 'Everyday Essentials', 'slug': 'everyday-essentials', 'emoji': '🛒', 'sort_order': 4},
        {'name': 'Fresh Produce', 'slug': 'fresh-produce', 'emoji': '🥦', 'sort_order': 5},
        {'name': 'Dairy & Eggs', 'slug': 'dairy-eggs', 'emoji': '🥚', 'sort_order': 6},
    ]
    gcat_by_slug = {}
    for cat_data in grocery_categories_data:
        slug = cat_data['slug']
        defaults = {k: v for k, v in cat_data.items() if k != 'slug'}
        cat_obj, _ = get_or_create(GroceryCategory, defaults=defaults, slug=slug)
        gcat_by_slug[slug] = cat_obj
    db.session.flush()

    grocery_products_data = [
        # South Asian (5)
        {'category_slug': 'south-asian', 'slug': 'basmati-rice-5kg', 'name': 'Basmati Rice 5kg', 'price': Decimal('8.99'), 'unit': '5kg bag', 'stock_qty': 30, 'dietary_tags': 'vegetarian,vegan,halal,gluten-free', 'description': 'Sample product · Aged long-grain basmati rice.'},
        {'category_slug': 'south-asian', 'slug': 'red-lentils-1kg', 'name': 'Lentils (Red) 1kg', 'price': Decimal('1.49'), 'unit': '1kg pack', 'stock_qty': 40, 'dietary_tags': 'vegetarian,vegan,halal,gluten-free', 'description': 'Sample product · Split red masoor dal lentils.'},
        {'category_slug': 'south-asian', 'slug': 'naan-bread-6pk', 'name': 'Naan Bread (pack of 6)', 'price': Decimal('1.80'), 'unit': '6 pack', 'stock_qty': 25, 'dietary_tags': 'vegetarian', 'description': 'Sample product · Soft plain tandoori naan breads.'},
        {'category_slug': 'south-asian', 'slug': 'garam-masala-100g', 'name': 'Garam Masala 100g', 'price': Decimal('1.60'), 'unit': '100g jar', 'stock_qty': 35, 'dietary_tags': 'vegetarian,vegan,halal,gluten-free', 'description': 'Sample product · Aromatic whole-spice blend.'},
        {'category_slug': 'south-asian', 'slug': 'chickpeas-tinned-4pk', 'name': 'Chickpeas (4 tins)', 'price': Decimal('2.40'), 'unit': '4x400g', 'stock_qty': 40, 'dietary_tags': 'vegetarian,vegan,halal,gluten-free', 'description': 'Sample product · Ready-to-cook chickpeas in water.'},
        # East Asian (4)
        {'category_slug': 'east-asian', 'slug': 'ramen-noodles-5pk', 'name': 'Ramen Noodles (5-pack)', 'price': Decimal('2.50'), 'unit': '5 pack', 'stock_qty': 45, 'dietary_tags': 'vegetarian', 'description': 'Sample product · Quick-cook wheat ramen noodles.'},
        {'category_slug': 'east-asian', 'slug': 'soy-sauce-500ml', 'name': 'Soy Sauce 500ml', 'price': Decimal('2.20'), 'unit': '500ml bottle', 'stock_qty': 35, 'dietary_tags': 'vegan,vegetarian', 'description': 'Sample product · Naturally brewed light soy sauce.'},
        {'category_slug': 'east-asian', 'slug': 'jasmine-rice-2kg', 'name': 'Jasmine Rice 2kg', 'price': Decimal('4.25'), 'unit': '2kg bag', 'stock_qty': 25, 'dietary_tags': 'vegan,vegetarian,halal,gluten-free', 'description': 'Sample product · Fragrant Thai jasmine rice.'},
        {'category_slug': 'east-asian', 'slug': 'sesame-oil-250ml', 'name': 'Toasted Sesame Oil 250ml', 'price': Decimal('2.95'), 'unit': '250ml bottle', 'stock_qty': 20, 'dietary_tags': 'vegan,vegetarian,halal,gluten-free', 'description': 'Sample product · Rich toasted sesame oil for stir-fries.'},
        # Middle Eastern (4)
        {'category_slug': 'middle-eastern', 'slug': 'tahini-300g', 'name': 'Tahini 300g', 'price': Decimal('3.50'), 'unit': '300g jar', 'stock_qty': 25, 'dietary_tags': 'vegan,vegetarian,gluten-free', 'description': 'Sample product · Smooth roasted sesame seed paste.'},
        {'category_slug': 'middle-eastern', 'slug': 'hummus-400g', 'name': 'Hummus 400g', 'price': Decimal('2.00'), 'unit': '400g tub', 'stock_qty': 30, 'dietary_tags': 'vegan,vegetarian,gluten-free', 'description': 'Sample product · Classic chickpea and tahini dip.'},
        {'category_slug': 'middle-eastern', 'slug': 'pitta-bread-6pk', 'name': 'Wholemeal Pitta Bread (6)', 'price': Decimal('1.20'), 'unit': '6 pack', 'stock_qty': 35, 'dietary_tags': 'vegan,vegetarian,halal', 'description': 'Sample product · Soft wholemeal pitta pockets.'},
        {'category_slug': 'middle-eastern', 'slug': 'medjool-dates-500g', 'name': 'Medjool Dates 500g', 'price': Decimal('4.80'), 'unit': '500g box', 'stock_qty': 20, 'dietary_tags': 'vegan,vegetarian,halal,gluten-free', 'description': 'Sample product · Sweet, soft pitted Medjool dates.'},
        # Everyday Essentials (5)
        {'category_slug': 'everyday-essentials', 'slug': 'pasta-500g', 'name': 'Pasta 500g', 'price': Decimal('1.00'), 'unit': '500g pack', 'stock_qty': 60, 'dietary_tags': 'vegan,vegetarian', 'description': 'Sample product · Durum wheat penne pasta.'},
        {'category_slug': 'everyday-essentials', 'slug': 'chopped-tomatoes-4pk', 'name': 'Chopped Tomatoes (4 tins)', 'price': Decimal('2.50'), 'unit': '4x400g', 'stock_qty': 50, 'dietary_tags': 'vegan,vegetarian', 'description': 'Sample product · Rich Italian chopped tomatoes.'},
        {'category_slug': 'everyday-essentials', 'slug': 'chicken-breast-500g', 'name': 'Chicken Breast 500g', 'price': Decimal('4.50'), 'unit': '500g pack', 'stock_qty': 25, 'dietary_tags': 'gluten-free,halal', 'description': 'Sample product · Halal-certified skinless chicken breast fillets.'},
        {'category_slug': 'everyday-essentials', 'slug': 'olive-oil-500ml', 'name': 'Extra Virgin Olive Oil 500ml', 'price': Decimal('5.25'), 'unit': '500ml bottle', 'stock_qty': 30, 'dietary_tags': 'vegan,vegetarian,halal,gluten-free', 'description': 'Sample product · Cold-pressed cooking and dressing oil.'},
        {'category_slug': 'everyday-essentials', 'slug': 'sliced-bread-800g', 'name': 'Wholemeal Sliced Bread 800g', 'price': Decimal('1.35'), 'unit': '800g loaf', 'stock_qty': 35, 'dietary_tags': 'vegan,vegetarian,halal', 'description': 'Sample product · Medium-sliced wholemeal loaf.'},
        # Fresh Produce (4)
        {'category_slug': 'fresh-produce', 'slug': 'broccoli-each', 'name': 'Broccoli (each)', 'price': Decimal('0.85'), 'unit': 'each', 'stock_qty': 45, 'dietary_tags': 'vegan,vegetarian,gluten-free', 'description': 'Sample product · Fresh British broccoli head.'},
        {'category_slug': 'fresh-produce', 'slug': 'bananas-5pk', 'name': 'Bananas (5-pack)', 'price': Decimal('0.95'), 'unit': '5 pack', 'stock_qty': 50, 'dietary_tags': 'vegan,vegetarian,gluten-free', 'description': 'Sample product · Sweet yellow bananas.'},
        {'category_slug': 'fresh-produce', 'slug': 'red-onions-1kg', 'name': 'Red Onions 1kg', 'price': Decimal('1.10'), 'unit': '1kg net', 'stock_qty': 40, 'dietary_tags': 'vegan,vegetarian,gluten-free', 'description': 'Sample product · Crisp red cooking onions.'},
        {'category_slug': 'fresh-produce', 'slug': 'baby-spinach-240g', 'name': 'Baby Spinach 240g', 'price': Decimal('1.50'), 'unit': '240g bag', 'stock_qty': 30, 'dietary_tags': 'vegan,vegetarian,gluten-free', 'description': 'Sample product · Washed ready-to-eat baby spinach.'},
        # Dairy & Eggs (4)
        {'category_slug': 'dairy-eggs', 'slug': 'semi-skimmed-milk-2l', 'name': 'Semi-skimmed Milk 2L', 'price': Decimal('1.65'), 'unit': '2L bottle', 'stock_qty': 40, 'dietary_tags': 'vegetarian', 'description': 'Sample product · Fresh British semi-skimmed milk.'},
        {'category_slug': 'dairy-eggs', 'slug': 'free-range-eggs-12', 'name': 'Free Range Eggs (12)', 'price': Decimal('3.20'), 'unit': '12 eggs', 'stock_qty': 35, 'dietary_tags': 'vegetarian', 'description': 'Sample product · Medium British free-range eggs.'},
        {'category_slug': 'dairy-eggs', 'slug': 'greek-yogurt-500g', 'name': 'Greek Style Yogurt 500g', 'price': Decimal('1.75'), 'unit': '500g pot', 'stock_qty': 25, 'dietary_tags': 'vegetarian,gluten-free', 'description': 'Sample product · Thick and creamy natural yogurt.'},
        {'category_slug': 'dairy-eggs', 'slug': 'cheddar-cheese-350g', 'name': 'Mature Cheddar 350g', 'price': Decimal('3.00'), 'unit': '350g block', 'stock_qty': 30, 'dietary_tags': 'vegetarian,gluten-free', 'description': 'Sample product · Mature British cheddar block.'},
    ]
    for prod_data in grocery_products_data:
        slug = prod_data['slug']
        cat_id = gcat_by_slug[prod_data['category_slug']].id
        defaults = {
            'category_id': cat_id,
            'name': prod_data['name'],
            'description': prod_data['description'],
            'price': prod_data['price'],
            'unit': prod_data['unit'],
            'stock_qty': prod_data['stock_qty'],
            'is_available': True,
            'dietary_tags': prod_data['dietary_tags'],
            'data_source': 'sample',
        }
        get_or_create(GroceryProduct, defaults=defaults, slug=slug)

    # 8. Kit Categories + Items
    kit_categories_data = [
        {'name': 'Sleep Kit', 'slug': 'sleep-kit', 'emoji': '🛏️', 'description': "Everything for your first night's sleep.", 'sort_order': 1},
        {'name': 'Kitchen Starter', 'slug': 'kitchen-starter', 'emoji': '🍳', 'description': 'Essential cooking and eating items.', 'sort_order': 2},
        {'name': 'Study Essentials', 'slug': 'study-essentials', 'emoji': '📚', 'description': 'Desk and study basics.', 'sort_order': 3},
        {'name': 'Bathroom Kit', 'slug': 'bathroom-kit', 'emoji': '🚿', 'description': 'Towels and bathroom essentials.', 'sort_order': 4},
    ]
    kcat_by_slug = {}
    for kcat_data in kit_categories_data:
        slug = kcat_data['slug']
        defaults = {k: v for k, v in kcat_data.items() if k != 'slug'}
        kcat_obj, _ = get_or_create(KitCategory, defaults=defaults, slug=slug)
        kcat_by_slug[slug] = kcat_obj
    db.session.flush()

    kit_items_data = [
        # Sleep Kit (4)
        {'category_slug': 'sleep-kit', 'name': 'Pillow', 'description': 'Sample item · Soft hollowfibre pillow for a comfortable first night.', 'price_gbp': Decimal('8.99')},
        {'category_slug': 'sleep-kit', 'name': 'Single Duvet 10.5 tog', 'description': 'Sample item · All-season 10.5 tog single duvet.', 'price_gbp': Decimal('18.99')},
        {'category_slug': 'sleep-kit', 'name': 'Duvet Cover Set', 'description': 'Sample item · Polycotton single duvet cover and pillowcase.', 'price_gbp': Decimal('14.99')},
        {'category_slug': 'sleep-kit', 'name': 'Mattress Protector', 'description': 'Sample item · Quilted single fitted mattress protector.', 'price_gbp': Decimal('9.99')},
        # Kitchen Starter (5)
        {'category_slug': 'kitchen-starter', 'name': 'Kettle', 'description': 'Sample item · Fast-boil 1.7L cordless electric kettle (UK plug).', 'price_gbp': Decimal('14.99')},
        {'category_slug': 'kitchen-starter', 'name': 'Mug set x4', 'description': 'Sample item · Four durable ceramic mugs.', 'price_gbp': Decimal('7.99')},
        {'category_slug': 'kitchen-starter', 'name': 'Plate set x4', 'description': 'Sample item · Four dinner plates, microwave and dishwasher safe.', 'price_gbp': Decimal('11.99')},
        {'category_slug': 'kitchen-starter', 'name': 'Cutlery set x4', 'description': 'Sample item · 16-piece stainless steel cutlery set.', 'price_gbp': Decimal('8.99')},
        {'category_slug': 'kitchen-starter', 'name': 'Non-stick frying pan', 'description': 'Sample item · 24cm non-stick frying pan suitable for all hobs.', 'price_gbp': Decimal('12.99')},
        # Study Essentials (4)
        {'category_slug': 'study-essentials', 'name': 'Desk lamp', 'description': 'Sample item · Adjustable LED desk lamp with UK plug.', 'price_gbp': Decimal('16.99')},
        {'category_slug': 'study-essentials', 'name': 'A4 notepad 3-pack', 'description': 'Sample item · Three lined A4 refill pads.', 'price_gbp': Decimal('4.99')},
        {'category_slug': 'study-essentials', 'name': 'Pen set', 'description': 'Sample item · Pack of smooth ballpoint pens and highlighters.', 'price_gbp': Decimal('3.99')},
        {'category_slug': 'study-essentials', 'name': 'Planner', 'description': 'Sample item · Academic year weekly desk planner.', 'price_gbp': Decimal('6.99')},
        # Bathroom Kit (4)
        {'category_slug': 'bathroom-kit', 'name': 'Bath towel x2', 'description': 'Sample item · Two soft 100% cotton bath towels.', 'price_gbp': Decimal('12.99')},
        {'category_slug': 'bathroom-kit', 'name': 'Hand towel x2', 'description': 'Sample item · Two matching cotton hand towels.', 'price_gbp': Decimal('6.99')},
        {'category_slug': 'bathroom-kit', 'name': 'Shower caddy', 'description': 'Sample item · Portable plastic shower basket for shared bathrooms.', 'price_gbp': Decimal('7.99')},
        {'category_slug': 'bathroom-kit', 'name': 'Bath mat', 'description': 'Sample item · Non-slip absorbent cotton bath mat.', 'price_gbp': Decimal('8.49')},
    ]
    kit_items_by_name = {}
    for item_data in kit_items_data:
        cat_id = kcat_by_slug[item_data['category_slug']].id
        item_obj, _ = get_or_create(
            KitItem,
            defaults={
                'description': item_data['description'],
                'price_gbp': item_data['price_gbp'],
                'stock_qty': 20,
                'is_available': True,
                'data_source': 'sample',
            },
            category_id=cat_id,
            name=item_data['name'],
        )
        kit_items_by_name[item_data['name']] = item_obj
    db.session.flush()

    # 9. Draft Kit Order for Sam (Pillow + Kettle)
    pillow = kit_items_by_name['Pillow']
    kettle = kit_items_by_name['Kettle']
    sam_kit_order = db.session.query(KitOrder).filter_by(user_id=sam.id, status='draft').first()
    if not sam_kit_order:
        sam_kit_order = KitOrder(
            user_id=sam.id,
            status='draft',
            total_gbp=pillow.price_gbp + kettle.price_gbp,
            is_demo=True,
        )
        db.session.add(sam_kit_order)
        db.session.flush()
        db.session.add(
            KitOrderItem(
                order_id=sam_kit_order.id,
                item_id=pillow.id,
                quantity=1,
                unit_price_gbp=pillow.price_gbp,
            )
        )
        db.session.add(
            KitOrderItem(
                order_id=sam_kit_order.id,
                item_id=kettle.id,
                quantity=1,
                unit_price_gbp=kettle.price_gbp,
            )
        )

    # 10. Events
    events_data = [
        {
            'slug': 'international-students-mixer',
            'title': 'International Students Mixer',
            'description': 'Sample event · Join fellow international students from across Newcastle for an evening of introductions, games, and light refreshments. A great chance to make friends before term begins.',
            'event_date': now + timedelta(days=14),
            'venue': "Newcastle Students' Union",
            'city': 'Newcastle',
            'category': 'mixer',
            'capacity': 100,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'city-walking-tour',
            'title': 'Newcastle City Walking Tour',
            'description': "Sample event · Explore Newcastle's historic landmarks and hidden gems on this guided walking tour. Perfect for new arrivals wanting to get to know their city.",
            'event_date': now + timedelta(days=21),
            'venue': "Grey's Monument",
            'city': 'Newcastle',
            'category': 'cultural',
            'capacity': 30,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'weekend-trip-lake-district',
            'title': 'Weekend Trip: Lake District',
            'description': 'Sample event · A sample group trip to the Lake District. Coach travel, scenic walks and group activities. Limited spots available.',
            'event_date': now + timedelta(days=35),
            'venue': 'Windermere, Lake District',
            'city': 'Lake District',
            'category': 'trip',
            'capacity': 20,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'study-skills-workshop',
            'title': 'Study Skills Workshop',
            'description': 'Sample event · A workshop covering note-taking, referencing, and exam preparation strategies for UK universities.',
            'event_date': now + timedelta(days=10),
            'venue': 'Newcastle University Library',
            'city': 'Newcastle',
            'category': 'workshop',
            'capacity': 50,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'south-asian-food-festival',
            'title': 'South Asian Food Festival',
            'description': 'Sample event · Celebrate South Asian culture and cuisine with live cooking demos, food stalls, and cultural performances.',
            'event_date': now + timedelta(days=28),
            'venue': 'Newcastle Civic Centre',
            'city': 'Newcastle',
            'category': 'cultural',
            'capacity': 200,
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'sports-day-exhibition',
            'title': 'Multi-Sport Try-Out Day',
            'description': 'Sample event · Try cricket, badminton, table tennis and more. All skill levels welcome. Great way to stay active and meet sporty students.',
            'event_date': now + timedelta(days=42),
            'venue': 'Northumbria Sport Centre',
            'city': 'Newcastle',
            'category': 'sports',
            'capacity': 80,
            'is_active': True,
            'data_source': 'sample',
        },
    ]
    events_by_slug = {}
    for ev_data in events_data:
        slug = ev_data['slug']
        defaults = {k: v for k, v in ev_data.items() if k != 'slug'}
        defaults['host_id'] = admin.id
        ev_obj, _ = get_or_create(Event, defaults=defaults, slug=slug)
        events_by_slug[slug] = ev_obj
    db.session.flush()

    # 11. EventRsvps
    mixer = events_by_slug['international-students-mixer']
    workshop = events_by_slug['study-skills-workshop']
    get_or_create(EventRsvp, defaults={'status': 'confirmed'}, user_id=alex.id, event_id=mixer.id)
    get_or_create(EventRsvp, defaults={'status': 'confirmed'}, user_id=sam.id, event_id=mixer.id)
    get_or_create(EventRsvp, defaults={'status': 'confirmed'}, user_id=sam.id, event_id=workshop.id)

    # 12. Community Groups + Memberships
    groups_data = [
        {
            'slug': 'newcastle-south-asian-society',
            'name': 'Newcastle South Asian Society',
            'description': 'A community for South Asian students across Newcastle universities. Cultural events, food, festivals, and friendship.',
            'category': 'cultural',
            'university': 'All Newcastle universities',
            'max_members': 200,
        },
        {
            'slug': 'cs-study-pod-ncl',
            'name': 'CS Study Pod — Newcastle Uni',
            'description': 'Computer Science students at Newcastle University. Coursework help, pair programming sessions, and industry talks.',
            'category': 'study',
            'university': 'Newcastle University',
            'max_members': 50,
        },
        {
            'slug': 'international-cricket-club',
            'name': 'International Cricket Club',
            'description': 'Cricket for all skill levels. Regular practice sessions at Northumbria Sport, plus friendly matches.',
            'category': 'sports',
            'university': 'All Newcastle universities',
            'max_members': 40,
        },
        {
            'slug': 'postgrad-social-newcastle',
            'name': 'Postgrad Social Newcastle',
            'description': 'Events, pub nights, and trips for postgraduate students across all Newcastle universities.',
            'category': 'social',
            'university': 'All Newcastle universities',
            'max_members': 150,
        },
    ]
    groups_by_slug = {}
    for grp_data in groups_data:
        slug = grp_data['slug']
        defaults = {k: v for k, v in grp_data.items() if k != 'slug'}
        defaults['owner_id'] = admin.id
        defaults['is_active'] = True
        grp_obj, _ = get_or_create(CommunityGroup, defaults=defaults, slug=slug)
        groups_by_slug[slug] = grp_obj
    db.session.flush()

    get_or_create(
        GroupMembership,
        defaults={'role': 'member'},
        group_id=groups_by_slug['newcastle-south-asian-society'].id,
        user_id=alex.id,
    )
    get_or_create(
        GroupMembership,
        defaults={'role': 'member'},
        group_id=groups_by_slug['cs-study-pod-ncl'].id,
        user_id=alex.id,
    )
    get_or_create(
        GroupMembership,
        defaults={'role': 'member'},
        group_id=groups_by_slug['newcastle-south-asian-society'].id,
        user_id=sam.id,
    )

    # 13. Finance Guides + UserFinanceProgress
    finance_guides_data = [
        {
            'slug': 'choose-digital-bank',
            'title': 'Choose a digital bank',
            'category': 'bank_setup',
            'description': 'Compare Monzo, Revolut, Starling and other digital banks popular with international students.',
            'content': 'Sample guidance · Monzo and Starling are popular choices for international students as they can be opened without a UK address proof upfront. You will need: passport, UK phone number, and selfie verification.',
            'sort_order': 1,
        },
        {
            'slug': 'required-documents',
            'title': 'Gather required documents',
            'category': 'documents',
            'description': 'Checklist of documents you will need for banking, tenancy, and registration.',
            'content': 'Sample guidance · You typically need: passport, visa/BRP, university acceptance letter, proof of UK address (tenancy agreement or utility bill), and your UK phone number.',
            'sort_order': 2,
        },
        {
            'slug': 'student-visa-guidance',
            'title': 'Student visa and BRP',
            'category': 'visa',
            'description': 'Guidance on registering your BRP and understanding visa conditions.',
            'content': 'Sample guidance · Collect your BRP from the designated post office within 10 days of arrival. Keep a digital copy. Register with your university international office.',
            'sort_order': 3,
        },
        {
            'slug': 'council-tax-exemption',
            'title': 'Council tax exemption',
            'category': 'council_tax',
            'description': 'How to apply for student council tax exemption.',
            'content': 'Sample guidance · Full-time students are exempt from council tax. Obtain a council tax exemption certificate from your university and submit it to Newcastle City Council online.',
            'sort_order': 4,
        },
        {
            'slug': 'nhs-gp-registration',
            'title': 'Register with an NHS GP',
            'category': 'nhs',
            'description': 'Find and register with a local GP practice.',
            'content': 'Sample guidance · Find a GP accepting new patients via NHS.uk/find-a-gp. You will need your UK address and passport. NHS care is free for international students on a visa of 6+ months.',
            'sort_order': 5,
        },
    ]
    guides_by_slug = {}
    for guide_data in finance_guides_data:
        slug = guide_data['slug']
        defaults = {k: v for k, v in guide_data.items() if k != 'slug'}
        defaults['is_active'] = True
        guide_obj, _ = get_or_create(FinanceGuide, defaults=defaults, slug=slug)
        guides_by_slug[slug] = guide_obj
    db.session.flush()

    for slug in ('choose-digital-bank', 'required-documents'):
        get_or_create(
            UserFinanceProgress,
            defaults={'is_complete': True},
            user_id=alex.id,
            guide_id=guides_by_slug[slug].id,
        )
    get_or_create(
        UserFinanceProgress,
        defaults={'is_complete': True},
        user_id=sam.id,
        guide_id=guides_by_slug['choose-digital-bank'].id,
    )

    # 14. Transit Info
    transit_items_data = [
        {
            'slug': 'tyne-and-wear-metro-pass',
            'title': 'Tyne & Wear Metro Student Pass',
            'pass_type': 'metro',
            'provider': 'Nexus',
            'student_price_gbp': Decimal('60.00'),
            'standard_price_gbp': Decimal('80.00'),
            'validity': 'Monthly',
            'city': 'Newcastle',
            'description': 'Sample transit info · The Tyne and Wear Metro serves Newcastle, Gateshead, Sunderland and the coast. Student discount available with valid university ID.',
            'purchase_url': 'https://www.nexus.org.uk/',
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'go-north-east-student-pass',
            'title': 'Go North East Student Bus Pass',
            'pass_type': 'bus',
            'provider': 'Go North East',
            'student_price_gbp': Decimal('45.00'),
            'standard_price_gbp': Decimal('65.00'),
            'validity': 'Monthly',
            'city': 'Newcastle',
            'description': 'Sample transit info · Unlimited bus travel across Newcastle and surrounding areas. Requires proof of student status.',
            'purchase_url': 'https://www.gonortheast.co.uk/',
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'national-railcard-16-25',
            'title': '16-25 Railcard',
            'pass_type': 'national_rail',
            'provider': 'National Rail',
            'student_price_gbp': Decimal('30.00'),
            'standard_price_gbp': Decimal('30.00'),
            'validity': 'Annual',
            'city': 'Newcastle',
            'description': 'Sample transit info · Gives 1/3 off train fares across Great Britain for a year. Great for weekend trips and travel to other UK cities.',
            'purchase_url': 'https://www.16-25railcard.co.uk/',
            'is_active': True,
            'data_source': 'sample',
        },
    ]
    for transit_data in transit_items_data:
        slug = transit_data['slug']
        defaults = {k: v for k, v in transit_data.items() if k != 'slug'}
        get_or_create(TransitInfo, defaults=defaults, slug=slug)

    # 15. Gym Listings
    gyms_data = [
        {
            'slug': 'newcastle-university-sport',
            'name': 'Newcastle University Sport',
            'description': 'Sample listing · On-campus sport centre with swimming pool, gym, squash courts, and fitness classes. Student membership available.',
            'address': "King's Road, Newcastle University",
            'city': 'Newcastle',
            'postcode': 'NE1 7RU',
            'facilities': json.dumps(['Swimming pool', '100+ gym machines', 'Squash courts', 'Fitness classes', 'Sauna']),
            'membership_options': json.dumps([
                {'name': 'Full Student Annual', 'duration': '12 months', 'price_gbp': '240.00', 'notes': 'Sample price · all facilities included'},
                {'name': 'Student Monthly', 'duration': '1 month', 'price_gbp': '28.00', 'notes': 'Sample price · rolling'},
            ]),
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'pure-gym-newcastle',
            'name': 'PureGym Newcastle City',
            'description': 'Sample listing · 24/7 budget gym in Newcastle city centre. No joining fee, flexible memberships. Over 200 pieces of equipment.',
            'address': '32 New Bridge Street West',
            'city': 'Newcastle',
            'postcode': 'NE1 8AS',
            'facilities': json.dumps(['24/7 access', '200+ equipment pieces', 'Free weights area', 'Cardio machines', 'Classes included']),
            'membership_options': json.dumps([
                {'name': 'Monthly No Contract', 'duration': '1 month', 'price_gbp': '21.99', 'notes': 'Sample price'},
                {'name': 'Annual', 'duration': '12 months', 'price_gbp': '189.00', 'notes': 'Sample price'},
            ]),
            'is_active': True,
            'data_source': 'sample',
        },
        {
            'slug': 'northumbria-sport',
            'name': 'Northumbria Sport',
            'description': 'Sample listing · Award-winning sport centre at Northumbria University. World-class facilities including athletics track and climbing wall.',
            'address': 'Northumberland Road',
            'city': 'Newcastle',
            'postcode': 'NE1 8ST',
            'facilities': json.dumps(['Athletics track', 'Climbing wall', 'Olympic lifting', 'Fitness studio', 'Swimming']),
            'membership_options': json.dumps([
                {'name': 'Northumbria Student', 'duration': '12 months', 'price_gbp': '210.00', 'notes': 'Sample price'},
                {'name': 'Community Monthly', 'duration': '1 month', 'price_gbp': '35.00', 'notes': 'Sample price'},
            ]),
            'is_active': True,
            'data_source': 'sample',
        },
    ]
    for gym_data in gyms_data:
        slug = gym_data['slug']
        defaults = {k: v for k, v in gym_data.items() if k != 'slug'}
        get_or_create(GymListing, defaults=defaults, slug=slug)

    # 16. Notifications
    mixer_date_str = mixer.event_date.strftime('%d %b %Y')
    alex_notifications = [
        {
            'title': '🏠 Housing shortlist saved — Jesmond listing saved to your favourites.',
            'body': 'You saved En-suite Room in Jesmond Victorian House to your shortlist.',
            'category': 'housing',
            'is_read': True,
            'action_url': '/housing/',
        },
        {
            'title': f'📅 RSVP confirmed — International Students Mixer on {mixer_date_str}.',
            'body': "Your spot is confirmed at Newcastle Students' Union.",
            'category': 'event',
            'is_read': False,
            'action_url': '/events/',
        },
        {
            'title': '✅ Welcome to UniGuide! Start by completing your arrival checklist.',
            'body': 'Track your pre-arrival and first-week tasks from your dashboard.',
            'category': 'system',
            'is_read': True,
            'action_url': '/dashboard/',
        },
    ]
    for n_data in alex_notifications:
        get_or_create(
            Notification,
            defaults={k: v for k, v in n_data.items() if k != 'title'},
            user_id=alex.id,
            title=n_data['title'],
        )

    sam_notifications = [
        {
            'title': '📦 Kit basket ready — 2 items in your first-night kit basket.',
            'body': 'Pillow and Kettle are waiting in your draft first-night kit order.',
            'category': 'order',
            'is_read': False,
            'action_url': '/kits/',
        },
        {
            'title': '📅 RSVP confirmed — International Students Mixer.',
            'body': "Your spot is confirmed at Newcastle Students' Union.",
            'category': 'event',
            'is_read': False,
            'action_url': '/events/',
        },
        {
            'title': '📅 RSVP confirmed — Study Skills Workshop.',
            'body': 'Your spot is confirmed at Newcastle University Library.',
            'category': 'event',
            'is_read': False,
            'action_url': '/events/',
        },
        {
            'title': '✅ Welcome to UniGuide!',
            'body': 'Your account is ready. Start by completing your arrival checklist.',
            'category': 'system',
            'is_read': True,
            'action_url': '/dashboard/',
        },
    ]
    for n_data in sam_notifications:
        get_or_create(
            Notification,
            defaults={k: v for k, v in n_data.items() if k != 'title'},
            user_id=sam.id,
            title=n_data['title'],
        )

    # 17. Support Ticket
    get_or_create(
        SupportTicket,
        defaults={
            'body': 'Sample ticket · I would like to know more about how the viewing request process works.',
            'category': 'housing',
            'status': 'open',
        },
        user_id=alex.id,
        subject='Question about housing viewing requests',
    )

    db.session.commit()
    print("Seed complete.")
