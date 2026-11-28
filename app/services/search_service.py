"""Search service: global and per-module search helpers across active records."""
from sqlalchemy import or_
from app.extensions import db
from app.models.housing import HousingListing
from app.models.event import Event
from app.models.grocery import GroceryProduct
from app.models.gym import GymListing


def search_housing(query: str, city: str = None, limit: int = 20):
    q = db.session.query(HousingListing).filter(HousingListing.is_active.is_(True))
    if query:
        like = f'%{query}%'
        q = q.filter(
            or_(
                HousingListing.title.ilike(like),
                HousingListing.description.ilike(like),
                HousingListing.area.ilike(like),
            )
        )
    if city:
        q = q.filter(HousingListing.city.ilike(city))
    return q.limit(limit).all()


def search_events(query: str, limit: int = 20):
    q = db.session.query(Event).filter(Event.is_active.is_(True))
    if query:
        like = f'%{query}%'
        q = q.filter(
            or_(
                Event.title.ilike(like),
                Event.description.ilike(like),
            )
        )
    return q.limit(limit).all()


def search_groceries(query: str, limit: int = 20):
    q = db.session.query(GroceryProduct).filter(GroceryProduct.is_available.is_(True))
    if query:
        like = f'%{query}%'
        q = q.filter(
            or_(
                GroceryProduct.name.ilike(like),
                GroceryProduct.description.ilike(like),
            )
        )
    return q.limit(limit).all()


def search_gyms(query: str, limit: int = 20):
    q = db.session.query(GymListing).filter(GymListing.is_active.is_(True))
    if query:
        like = f'%{query}%'
        q = q.filter(
            or_(
                GymListing.name.ilike(like),
                GymListing.description.ilike(like),
            )
        )
    return q.limit(limit).all()


def global_search(query: str, limit: int = 10) -> dict:
    """Search housing, events, groceries, and gyms, returning categorized results."""
    cleaned = (query or '').strip()
    if not cleaned:
        return {
            'query': '',
            'housing': [],
            'events': [],
            'groceries': [],
            'gyms': [],
            'total': 0,
        }

    housing = search_housing(cleaned, limit=limit)
    events = search_events(cleaned, limit=limit)
    groceries = search_groceries(cleaned, limit=limit)
    gyms = search_gyms(cleaned, limit=limit)

    return {
        'query': cleaned,
        'housing': housing,
        'events': events,
        'groceries': groceries,
        'gyms': gyms,
        'total': len(housing) + len(events) + len(groceries) + len(gyms),
    }
