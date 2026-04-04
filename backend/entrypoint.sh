python /app/manage.py migrate contenttypes
python /app/manage.py migrate sessions
python /app/manage.py migrate

exec "$@"
