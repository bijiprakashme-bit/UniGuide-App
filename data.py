"""Static content for the UniGuide prototype.

Everything the templates display that is not user-specific lives here, so the
navigation, module descriptions and capability lists are defined exactly once.
When a real backend is added, these structures are the natural thing to replace
with database queries.
"""

# Primary sidebar navigation (slug, display name, icon glyph).
NAV_ITEMS = [
    {"slug": "dashboard", "name": "Dashboard", "icon": "⌂"},
    {"slug": "mobile-esim", "name": "Mobile & eSIM", "icon": "▣"},
    {"slug": "housing", "name": "Housing", "icon": "⌂"},
    {"slug": "first-night-kits", "name": "First-Night Kits", "icon": "◇"},
    {"slug": "groceries", "name": "Groceries", "icon": "🛒"},
    {"slug": "banking-finance", "name": "Banking & Finance", "icon": "▤"},
    {"slug": "travel-transit", "name": "Travel & Transit", "icon": "✈"},
    {"slug": "gym-memberships", "name": "Gym & Memberships", "icon": "♧"},
    {"slug": "events", "name": "Events", "icon": "▦"},
    {"slug": "community", "name": "Community", "icon": "♙"},
    {"slug": "services", "name": "Services", "icon": "◈"},
]

# Lower sidebar navigation (the "Sign out" action is rendered separately
# because it is a POST form, not a link).
SECONDARY_NAV_ITEMS = [
    {"slug": "notifications", "name": "Notifications", "icon": "♧"},
    {"slug": "help-support", "name": "Help & Support", "icon": "?"},
    {"slug": "settings", "name": "Settings", "icon": "⚙"},
]

# Every module page. ``tagline`` is only set for the ten modules that appear as
# shortcut cards on the dashboard. ``headline`` and ``summary`` were part of the
# wireframe's data but were never displayed there; they are kept here and
# ``summary`` is used as the page's meta description.
MODULES = [
    {
        "slug": "mobile-esim",
        "name": "Mobile & eSIM",
        "emoji": "📱",
        "tagline": "Get your UK number",
        "headline": "Get connected before you arrive",
        "summary": "Explore UK eSIM plans and activation steps.",
        "intro": "Get connected before arrival.",
        "capabilities": [
            "Compare UK eSIM plans and data bundles",
            "Check device compatibility and activation steps",
            "Complete passport / identity verification checklist",
            "View plan status, usage and renewal options",
        ],
    },
    {
        "slug": "housing",
        "name": "Housing",
        "emoji": "🏠",
        "tagline": "Find verified accommodation",
        "headline": "Find your place in the UK",
        "summary": "Browse verified student and resident accommodation.",
        "intro": "Find verified accommodation and manage move-in.",
        "capabilities": [
            "Search by city, neighbourhood, rent, room type and amenities",
            "View listing details, photos, landlord verification and availability",
            "Save favourites, compare properties and request a viewing",
            "Track application, deposit, tenancy and guarantor steps",
            "Review utility and council-tax exemption guidance",
        ],
    },
    {
        "slug": "first-night-kits",
        "name": "First-Night Kits",
        "emoji": "📦",
        "tagline": "Prepare your essentials",
        "headline": "Arrive to a room that feels like home",
        "summary": "Choose sleep, kitchen, study and bathroom essentials.",
        "intro": "Prepare your room essentials for arrival.",
        "capabilities": [
            "Browse Sleep, Kitchen, Study and Bath kits",
            "Customise items and review bundle prices",
            "Set accommodation address and delivery date/window",
            "Review order summary and track delivery status",
        ],
    },
    {
        "slug": "groceries",
        "name": "Groceries",
        "emoji": "🛒",
        "tagline": "Plan weekly deliveries",
        "headline": "Your familiar favourites, delivered",
        "summary": "Explore weekly boxes and local specialty grocers.",
        "intro": "Shop local and culturally familiar food.",
        "capabilities": [
            "Browse South Asian, East Asian, Middle Eastern and everyday groceries",
            "Search products and filter dietary preferences",
            "Choose weekly or bi-weekly subscriptions",
            "Manage delivery schedule, basket and subscription status",
        ],
    },
    {
        "slug": "banking-finance",
        "name": "Banking & Finance",
        "emoji": "🏦",
        "tagline": "Sort out your setup",
        "headline": "Get your essentials sorted",
        "summary": "Review bank setup, finance and document checklists.",
        "intro": "Organise financial and administrative onboarding.",
        "capabilities": [
            "Compare supported digital bank setup options",
            "Review eligibility and required documents",
            "Track bank-account setup checklist",
            "Review visa, student-status and council-tax guidance",
            "Find NHS / GP registration guidance using postcode",
        ],
    },
    {
        "slug": "travel-transit",
        "name": "Travel & Transit",
        "emoji": "🚆",
        "tagline": "Get around the city",
        "headline": "Explore your new home",
        "summary": "Find commuter passes, airport transfers and weekend trips.",
        "intro": "Arrange transfers, commute locally and explore the UK.",
        "capabilities": [
            "Explore local bus and Metro passes and student discounts",
            "Enter airport, arrival date and time to plan a transfer",
            "Browse partner tours, itineraries and group pricing",
            "Review trip booking summary and companion-matching concept",
        ],
    },
    {
        "slug": "gym-memberships",
        "name": "Gym & Memberships",
        "emoji": "🏋️",
        "tagline": "Find flexible passes",
        "headline": "Make time for your wellbeing",
        "summary": "Discover flexible local gym memberships.",
        "intro": "Find flexible fitness options.",
        "capabilities": [
            "Browse local gyms and university sports centres",
            "Compare location, facilities, prices and pass terms",
            "Choose short-term membership and view digital pass concept",
        ],
    },
    {
        "slug": "events",
        "name": "Events",
        "emoji": "🎟️",
        "tagline": "Discover local events",
        "headline": "Find your people and your next plan",
        "summary": "Discover meetups, workshops and city events.",
        "intro": "Discover and host local activities.",
        "capabilities": [
            "Browse cultural meetups, workshops, mixers and trips",
            "Filter events by date, category and location",
            "RSVP and view booking / QR ticket concept",
            "Create an event with venue, time, capacity and ticket type",
        ],
    },
    {
        "slug": "community",
        "name": "Community",
        "emoji": "👥",
        "tagline": "Meet students nearby",
        "headline": "A city-wide community",
        "summary": "Connect with students across local universities.",
        "intro": "Connect with students and residents across universities.",
        "capabilities": [
            "Discover peers by university, course, language and interests",
            "Browse or join study pods, sports and cultural groups",
            "Create a group and invite members",
            "Explore secure messaging and community safety controls",
        ],
    },
    {
        "slug": "services",
        "name": "Services",
        "emoji": "✨",
        "tagline": "Manage your move",
        "headline": "Everything in one place",
        "summary": "Manage relocation and everyday living services.",
        "intro": "Manage your relocation journey in one place.",
        "capabilities": [
            "Review pre-arrival, arrival-day and first-month checklists",
            "Open connectivity, housing, kits, groceries and finance services",
            "Track service tasks and find help",
        ],
    },
    {
        "slug": "notifications",
        "name": "Notifications",
        "emoji": "🔔",
        "tagline": None,
        "headline": "Stay in the loop",
        "summary": "Your updates and reminders will appear here.",
        "intro": "Review reminders and service updates.",
        "capabilities": [
            "View booking, delivery and event notifications",
            "Review upcoming reminders and mark items read",
        ],
    },
    {
        "slug": "help-support",
        "name": "Help & Support",
        "emoji": "💬",
        "tagline": None,
        "headline": "How can we help?",
        "summary": "Browse help topics or contact the UniGuide support team.",
        "intro": "Find guidance while settling into the UK.",
        "capabilities": [
            "Browse FAQs by service category",
            "Submit a demo support request",
            "Review contact and urgent-help information",
        ],
    },
    {
        "slug": "settings",
        "name": "Settings",
        "emoji": "⚙️",
        "tagline": None,
        "headline": "Make UniGuide yours",
        "summary": "Manage your profile and preferences.",
        "intro": "Manage your profile and preferences.",
        "capabilities": [
            "Edit profile, university, city and arrival date (demo)",
            "Set language, dietary and accessibility preferences",
            "Manage notification preferences and security options",
        ],
    },
]

MODULES_BY_SLUG = {module["slug"]: module for module in MODULES}

# Dashboard shortcut cards: every module that has a tagline, in order.
SERVICES = [module for module in MODULES if module["tagline"]]

# Glyphs cycled through the capability cards on module pages.
CAPABILITY_ICONS = ["✓", "◇", "→", "✦"]

# Static placeholder shown in the dashboard welcome area (no live weather).
WEATHER = {"icon": "🌤️", "temperature": "12°C", "summary": "Newcastle upon Tyne · Partly cloudy"}

DASHBOARD_TASKS = [
    {"title": "Activate your UK eSIM", "subtitle": "Get connected before arrival"},
    {"title": "Shortlist accommodation", "subtitle": "Find your new home"},
    {"title": "Choose a first-night kit", "subtitle": "Plan your arrival essentials"},
    {"title": "Explore the community", "subtitle": "Meet people across universities"},
]

RECOMMENDATIONS = [
    {
        "icon": "🛏️",
        "title": "Verified student housing",
        "subtitle": "Explore places around Newcastle",
        "pill": "Verified listings",
        "pill_class": "",
    },
    {
        "icon": "🥗",
        "title": "Grocery subscriptions",
        "subtitle": "Weekly essentials and world foods",
        "pill": "Explore bundles",
        "pill_class": "pill-amber",
    },
]

UPCOMING_EVENTS = [
    {"month": "OCT", "day": "25", "title": "International Students Mixer", "subtitle": "Newcastle · Meet your community"},
    {"month": "NOV", "day": "02", "title": "City Walking Tour", "subtitle": "Newcastle city centre"},
    {"month": "NOV", "day": "15", "title": "Weekend Trip", "subtitle": "Explore the wider UK"},
]

LOGIN_FEATURES = [
    "📱 Get connected before arrival",
    "🏠 Find verified housing",
    "📦 Prepare your first night",
    "🎉 Meet your community",
]
