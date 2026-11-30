import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from flask import request
from werkzeug.security import generate_password_hash

# Existing Flask app, Flask-SQLAlchemy db and User model.
# User fields: id, email, email_verified, password_hash, reset_hash (unique),
# reset_expires (timezone-aware). Use a transactional database such as PostgreSQL.
# Existing send_reset_email sends privately to the verified address, never logs
# tokens, and uses a configured HTTPS link. It is not implemented in this snippet.

@app.route('/request-password-reset', methods=['POST'])
def request_reset():
    email = request.form.get('email', '')
    if 3 <= len(email) <= 254 and '@' in email:
        try:
            user = User.query.filter_by(email=email, email_verified=True).first()
            if user:
                token = secrets.token_urlsafe(32)
                user.reset_hash = hashlib.sha256(token.encode()).hexdigest()
                user.reset_expires = datetime.now(timezone.utc) + timedelta(minutes=15)
                db.session.commit()
                send_reset_email(user.email, token)
        except Exception:
            db.session.rollback()
            app.logger.error('Password reset request could not be completed')
    return 'If the account is eligible, reset instructions will be emailed.', 202


@app.route('/reset-password', methods=['POST'])
def reset_password():
    token = request.form.get('token', '')
    password = request.form.get('new_password', '')
    if len(token) != 43 or not 15 <= len(password) <= 128:
        return 'Invalid reset request', 400
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    password_hash = generate_password_hash(password, method='pbkdf2:sha256:600000')
    try:
        # One conditional UPDATE checks and consumes the token atomically.
        changed = User.query.filter(
            User.reset_hash == token_hash,
            User.reset_expires > datetime.now(timezone.utc),
            User.email_verified == True
        ).update({User.password_hash: password_hash, User.reset_hash: None,
                  User.reset_expires: None}, synchronize_session=False)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return 'Unable to reset password', 500
    if changed != 1:
        return 'Invalid or expired reset token', 400
    return 'Password reset. Please sign in again.', 200
