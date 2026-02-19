# Taskboard

* it is a platform to manage projects and track the progress~

## Docker commands

```
docker compose up --build
```

```
docker compose down -v
```

```
docker compose ps
```

```
docker compose up -d
```

### Migrations

```
docker compose exec backend alembic upgrade head
```

### Data seeding

```
docker-compose exec backend python app/utils/seed_data.py
```

### View table in the docker:

```
docker exec -it mod_ticketing-postgres-1 psql -U taskboard -d taskboard
```

```
\dt
```
