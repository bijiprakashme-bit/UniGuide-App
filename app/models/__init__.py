# Import all models so Alembic and Flask-Migrate can discover them.
from app.models.user import User  # noqa: F401
from app.models.profile import Profile  # noqa: F401
from app.models.university import University  # noqa: F401
from app.models.housing import HousingListing, HousingFavourite, ViewingRequest  # noqa: F401
from app.models.grocery import GroceryCategory, GroceryProduct, GroceryOrder, GroceryOrderItem  # noqa: F401
from app.models.kit import KitCategory, KitItem, KitOrder, KitOrderItem  # noqa: F401
from app.models.finance import FinanceGuide, UserFinanceProgress  # noqa: F401
from app.models.travel import TransitInfo, TravelEnquiry  # noqa: F401
from app.models.gym import GymListing, GymEnquiry  # noqa: F401
from app.models.event import Event, EventRsvp  # noqa: F401
from app.models.community import CommunityGroup, GroupMembership  # noqa: F401
from app.models.checklist import ChecklistTask, UserChecklistItem  # noqa: F401
from app.models.notification import Notification  # noqa: F401
from app.models.support import SupportTicket, TicketReply  # noqa: F401
from app.models.audit import AuditLog  # noqa: F401

__all__ = [
    'User', 'Profile', 'University',
    'HousingListing', 'HousingFavourite', 'ViewingRequest',
    'GroceryCategory', 'GroceryProduct', 'GroceryOrder', 'GroceryOrderItem',
    'KitCategory', 'KitItem', 'KitOrder', 'KitOrderItem',
    'FinanceGuide', 'UserFinanceProgress',
    'TransitInfo', 'TravelEnquiry',
    'GymListing', 'GymEnquiry',
    'Event', 'EventRsvp',
    'CommunityGroup', 'GroupMembership',
    'ChecklistTask', 'UserChecklistItem',
    'Notification',
    'SupportTicket', 'TicketReply',
    'AuditLog',
]
