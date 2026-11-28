import os
import click
from flask import Flask, render_template

from app.extensions import db, migrate, login_manager, csrf
from app.config import config_map, DevelopmentConfig


def create_app(config_name: str = None, test_config=None) -> Flask:
    """Application factory."""
    app = Flask(
        __name__,
        template_folder='../templates',
        static_folder='../static',
    )

    # ------------------------------------------------------------------ config
    if test_config is not None:
        app.config.from_object(test_config)
    else:
        env = config_name or os.environ.get('FLASK_ENV', 'development')
        cfg_class = config_map.get(env, DevelopmentConfig)
        app.config.from_object(cfg_class)

    # ------------------------------------------------------------ extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    # ------------------------------------------------------- user loader
    @login_manager.user_loader
    def load_user(user_id: str):
        from app.models.user import User
        return db.session.get(User, int(user_id))

    # ------------------------------------------------------------ blueprints
    _register_blueprints(app)

    # ---------------------------------------------------- context processors
    _register_context_processors(app)

    # ------------------------------------------------------- error handlers
    _register_error_handlers(app)

    # ---------------------------------------------------------- CLI commands
    _register_cli(app)

    @app.route('/')
    def root_index():
        from flask import redirect, url_for
        from flask_login import current_user
        if current_user.is_authenticated:
            return redirect(url_for('dashboard.index'))
        return redirect(url_for('auth.login'))

    @app.route('/search')
    def global_search_route():
        from flask import request, jsonify
        from app.services.search_service import global_search
        from app.services.helpers import wants_json

        q = (request.args.get('q') or '').strip()
        results = global_search(q)
        if wants_json():
            return jsonify({
                'ok': True,
                'query': results['query'],
                'total': results['total'],
                'housing': [
                    {'id': h.id, 'slug': h.slug, 'title': h.title, 'area': h.area, 'rent_pcm': str(h.rent_pcm)}
                    for h in results['housing']
                ],
                'events': [
                    {'id': e.id, 'slug': e.slug, 'title': e.title, 'venue': e.venue}
                    for e in results['events']
                ],
                'groceries': [
                    {'id': g.id, 'slug': g.slug, 'name': g.name, 'price': str(g.price)}
                    for g in results['groceries']
                ],
                'gyms': [
                    {'id': gm.id, 'slug': gm.slug, 'name': gm.name, 'city': gm.city}
                    for gm in results['gyms']
                ],
            })
        return render_template(
            'search/results.html',
            query=results['query'],
            results=results,
            active='',
            page_title=f'Search: {results["query"]}' if results['query'] else 'Search',
        )

    @app.route('/login')
    def legacy_login():
        from flask import redirect, url_for
        return redirect(url_for('auth.login'))

    @app.route('/logout', methods=['POST'])
    def legacy_logout():
        from flask import redirect, url_for
        return redirect(url_for('auth.logout'), code=307)

    @app.route('/module/<slug>')
    def legacy_module(slug: str):
        from flask import redirect, url_for, abort
        slug_map = {
            'dashboard': 'dashboard.index',
            'mobile-esim': 'mobile_esim.index',
            'housing': 'housing.index',
            'first-night-kits': 'kits.index',
            'groceries': 'groceries.index',
            'banking-finance': 'finance.index',
            'travel-transit': 'travel.index',
            'gym-memberships': 'gyms.index',
            'events': 'events.index',
            'community': 'community.index',
            'services': 'services.index',
            'notifications': 'notifications.index',
            'help-support': 'support.index',
            'settings': 'settings.index',
        }
        endpoint = slug_map.get(slug)
        if not endpoint:
            abort(404)
        return redirect(url_for(endpoint))

    return app


def _register_blueprints(app: Flask) -> None:
    from app.blueprints.auth import auth_bp
    from app.blueprints.dashboard import dashboard_bp
    from app.blueprints.housing import housing_bp
    from app.blueprints.groceries import groceries_bp
    from app.blueprints.kits import kits_bp
    from app.blueprints.finance import finance_bp
    from app.blueprints.travel import travel_bp
    from app.blueprints.gyms import gyms_bp
    from app.blueprints.events import events_bp
    from app.blueprints.community import community_bp
    from app.blueprints.notifications import notifications_bp
    from app.blueprints.support import support_bp
    from app.blueprints.settings import settings_bp
    from app.blueprints.services import services_bp
    from app.blueprints.mobile_esim import mobile_esim_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(housing_bp)
    app.register_blueprint(groceries_bp)
    app.register_blueprint(kits_bp)
    app.register_blueprint(finance_bp)
    app.register_blueprint(travel_bp)
    app.register_blueprint(gyms_bp)
    app.register_blueprint(events_bp)
    app.register_blueprint(community_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(support_bp)
    app.register_blueprint(settings_bp)
    app.register_blueprint(services_bp)
    app.register_blueprint(mobile_esim_bp)


def _register_context_processors(app: Flask) -> None:
    from flask_login import current_user

    @app.context_processor
    def inject_globals():
        # Unread notification count
        unread_count = 0
        if current_user.is_authenticated:
            try:
                from app.models.notification import Notification
                unread_count = (
                    db.session.query(Notification)
                    .filter_by(user_id=current_user.id, is_read=False)
                    .count()
                )
            except Exception:
                unread_count = 0

        nav_items = [
            {'label': 'Dashboard', 'endpoint': 'dashboard.index', 'icon': 'grid'},
            {'label': 'Housing', 'endpoint': 'housing.index', 'icon': 'home'},
            {'label': 'Groceries', 'endpoint': 'groceries.index', 'icon': 'shopping-cart'},
            {'label': 'Starter Kits', 'endpoint': 'kits.index', 'icon': 'package'},
            {'label': 'Finance', 'endpoint': 'finance.index', 'icon': 'credit-card'},
            {'label': 'Travel', 'endpoint': 'travel.index', 'icon': 'map'},
            {'label': 'Gyms', 'endpoint': 'gyms.index', 'icon': 'activity'},
            {'label': 'Events', 'endpoint': 'events.index', 'icon': 'calendar'},
            {'label': 'Community', 'endpoint': 'community.index', 'icon': 'users'},
        ]
        secondary_nav_items = [
            {'label': 'Services', 'endpoint': 'services.index', 'icon': 'tool'},
            {'label': 'Mobile & eSIM', 'endpoint': 'mobile_esim.index', 'icon': 'smartphone'},
            {'label': 'Support', 'endpoint': 'support.index', 'icon': 'help-circle'},
            {'label': 'Settings', 'endpoint': 'settings.index', 'icon': 'settings'},
        ]

        user_info = {
            'display_name': getattr(current_user, 'display_name', 'Guest'),
            'initials': getattr(current_user, 'initials', 'G'),
            'role': getattr(current_user, 'role', None),
        }

        return dict(
            nav_items=nav_items,
            secondary_nav_items=secondary_nav_items,
            unread_notification_count=unread_count,
            current_user_info=user_info,
        )


def _register_error_handlers(app: Flask) -> None:
    @app.errorhandler(404)
    def not_found(e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(e):
        db.session.rollback()
        return render_template('errors/500.html'), 500


def _register_cli(app: Flask) -> None:
    @app.cli.command('seed-demo')
    def seed_demo_command():
        """Seed the database with demo data."""
        from seed.demo_data import seed
        seed()
        click.echo('Demo data seeded.')
