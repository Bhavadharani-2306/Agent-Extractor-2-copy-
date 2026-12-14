# Deployment

The registry SQLite database and its `backups` folder are stored under the
directory configured by `REGISTRY_DIR`. The default is `./data`, relative to
the app's current working directory.

Set `REGISTRY_DIR` before starting the app when the deployment needs a
persistent data location. For example:

```bash
export REGISTRY_DIR=/var/lib/parent-name-extractor
```

In PowerShell:

```powershell
$env:REGISTRY_DIR = "D:\ParentNameExtractor\data"
```

The app creates the directory, `master_registry.sqlite3`, and `backups`
directory at startup. Ensure the account running the app can write to
`REGISTRY_DIR`. If it cannot, the app displays a warning and continues in
preview mode without saving registry changes.
