# Automated Backup & Restore (to AWS S3)
A simple Python script to backup local directories to AWS S3 and restore them.

## Requirements
- Python 3.8+
- boto3 (`pip install -r requirements.txt`)
- AWS credentials configured (via `aws configure` or environment variables)

## Usage
- Backup: `python backup.py --source /path/to/folder --bucket my-bucket --prefix backups/host1`
- List: `python backup.py --list --bucket my-bucket --prefix backups/host1`
- Restore: `python backup.py --restore KEY --bucket my-bucket --dest /restore/path`

WARNING: This script is a small utility for demo and learning. Test carefully before using in production.
