#!/usr/bin/env bash
# Render-ийн build команд. Үнэгүй хувилбарт Shell, pre-deploy байхгүй тул
# өгөгдлийн сангийн бүх бэлтгэлийг энд хийнэ. Алхам бүр давтан ажиллахад аюулгүй.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py upgrade_content   # v4 → v6 (12 сэдэв); нэг удаа л ажиллана
python manage.py seed_initial
python manage.py ensure_superuser
