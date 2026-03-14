import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','MyFirstDjangoProject.settings')


import django
django.setup()

from FirstApp.models import author, book, bookOfTheYear
import random
from faker import Faker

fakegen = Faker()

def populate(N=1):
    years = random.sample(range(2024-N-10, 2024), N)
    for i in range(N):
        #Author----------------------------------
        fake_auth = fakegen.name()
        fake_pen = fakegen.user_name()
        fake_DOB = fakegen.date_of_birth()
        fake_living = fakegen.boolean()
        fake_email = '.'.join(fake_auth.lower().split())+"@gmail.com"

        AUTHOR = author.objects.get_or_create(
            auth_name = fake_auth, 
            auth_penname = fake_pen,
            auth_DOB = fake_DOB, 
            auth_living = fake_living,
            auth_email = fake_email
        )[0]

        #Book---------------------------------------------
        fake_book = fakegen.sentence(nb_words=4).rstrip('.')
        fake_year_pub = random.randint(2024-3*N-11, 2024-N-11)

        BOOK = book.objects.get_or_create(
            book_writer = AUTHOR, 
            book_title = fake_book,
            book_year = fake_year_pub
            )[0]


        #Book of the year-------------------------------------
        fake_BOTY_year = years[i]

        BOTY = bookOfTheYear.objects.get_or_create(
            BOTY_book = BOOK,
            BOTY_year = fake_BOTY_year
        )[0]


if __name__ == "__main__":
    print("Populating Database...")
    populate(5)
    print("Done!")

    # bookOfTheYear.objects.all().delete()
    # book.objects.all().delete()
    # author.objects.all().delete()