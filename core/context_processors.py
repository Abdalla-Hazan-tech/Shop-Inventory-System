from django.db import connection, OperationalError


def db_ready(request):
    """Return a flag indicating whether the DB (sessions table) is available.

    This allows templates to avoid touching `user` (which reads sessions)
    before migrations have been applied.
    """
    try:
        with connection.cursor() as cursor:
            # try a lightweight read against django_session table
            cursor.execute("SELECT 1 FROM django_session LIMIT 1;")
            # If we get here, DB/session table exists
            return {'db_ready': True}
    except OperationalError:
        return {'db_ready': False}
    except Exception:
        return {'db_ready': True}
