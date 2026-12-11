# Auto Battle database and operations

## MySQL
Supported baseline: MySQL 8.0.21+ with InnoDB and utf8mb4.
1. Apply `schema/mysql/001_core.sql`.
2. Apply `schema/mysql/002_seed.sql`.
3. Install the optional driver with `python -m pip install mysql-connector-python` in the server environment.
4. Configure `AUTOBATTLE_DATABASE_URL` in the server deployment.
5. Back up the database before migrations; test restores regularly.

The schema stores account/session records, worlds, characters and attributes, item definitions/instances, equipment, skills, quests, professions, wallets and ledgers, achievements, dungeon/raid definitions and instances, parties, guilds, friends, mail, auctions, trades, PvP matches, world events, audit history, scheduled jobs and versioned character snapshots.

## PostgreSQL
The existing `schema/mmorpg.sql` is the PostgreSQL baseline. Apply it using your migration runner before enabling a PostgreSQL adapter.

## Cron / workers
Run `python -m pqcli.rpg.server.cron` as a separate process. The included scheduler provides heartbeat, world-event and metrics job hooks. Production jobs must use durable `scheduled_jobs` rows, row locking/leases, idempotency keys and retry limits before multiple workers are started.

## Environment
- `AUTOBATTLE_API_BASE`: browser API base URL (set explicitly by the hosting environment).
- `AUTOBATTLE_DATABASE_URL`: server-side DB connection string; never expose to browser bundles.
- `LOG_LEVEL`: worker logging verbosity.

Never commit credentials, production database URLs, API secrets, or real player data.
