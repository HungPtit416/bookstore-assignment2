import os
import sys

# ensure project root is on path
ROOT = os.path.dirname(os.path.dirname(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore_code.settings')

import django
django.setup()

from django.contrib.auth.hashers import make_password
from store.models.staff.models import Staff

print('Clearing existing Staff entries...')
Staff.objects.all().delete()

pw = '123456'
hashed = make_password(pw)

s = Staff.objects.create(name='staff', role='staff', password=hashed)
print(f'Created staff id={s.id}, name={s.name}')
print('Done. New staff password is 123456 (stored hashed).')
