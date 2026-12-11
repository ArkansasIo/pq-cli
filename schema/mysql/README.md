# MySQL migrations

Apply in lexical order to MySQL 8.0.21+:

```sh
mysql -u autobattle -p < schema/mysql/001_core.sql
mysql -u autobattle -p < schema/mysql/002_seed.sql
```

Use a least-privilege database user in production. Keep migration credentials separate from runtime credentials.
