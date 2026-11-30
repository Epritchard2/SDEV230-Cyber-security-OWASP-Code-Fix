from flask import jsonify
from flask_login import current_user
from sqlalchemy.exc import SQLAlchemyError

# Existing Flask app, Flask-SQLAlchemy db, User model and Flask-Login setup.
@app.route('/account/<user_id>')
def get_account(user_id):
    if not current_user.is_authenticated:
        return jsonify(error='Please sign in'), 401
    if user_id != str(current_user.get_id()):
        return jsonify(error='Access denied'), 403
    try:
        user = db.session.get(User, current_user.id)
        if user is None:
            return jsonify(error='Account not found'), 404
        return jsonify(id=str(user.id), username=user.username), 200, {
            'Cache-Control': 'no-store'
        }
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify(error='Unable to load account'), 500
