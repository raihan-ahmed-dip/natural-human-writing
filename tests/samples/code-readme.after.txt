This script makes automated backups. To run it:

```bash
./backup.sh --target /var/data --keep 7
```

`--keep` sets how many recent backups to keep, in this case 7. You need Bash 4.4 or later.
