# A Backend Engineer Technical Execrcise

Our customers provide daily files of invoice data that we load into our system.
Each day, a new batch of invoices would be loaded in by a new file. 

## Environment Setup

The project dependencies are listed in the requirements.txt file. You may like to create yourself a virtual environment from which to run the project. 

You will need to initialize the database by running the following commands:

```bash
python manage.py migrate
```

Run the project with:

```bash
python manage.py runserver
```

Optionally, you can create an admin user for use with the Django admin:

```bash
python manage.py createsuperuser
```

## Tasks

The tasks are based on the import of CSV files into an existing database structure. 

See models.py to see the definition of the database schema. 

You can run `python manage.py import_data invoices0.csv` and see the resulting objects in the django admin. 

Work through each CSV in turn, addressing any issues. By the end, you should be able to run ALL the files.

At any point, you should be able to delete all your data and re-run all the csv files in sequence. 

### invoices0.csv

This file should run and load data into your database. It is safe to run multiple times without affecting the result.

#### invoices1.csv

7 New invoices have been added, but when run only 6 are added. How can you edit the script so that you end up with 33 total invoices. 

Also, the company number for ALP1 has changed from 00008010636 to 00008010420 but this change isn't reflected
in the database. Update the script so this new value is updated. 

#### invoices2.csv

This CSV has some incorrect data.

INV713928 appears without an amount. 

INV1835182 is an existing invoice ID with a different amount and date_posted. 

For INV713928, fix the script to load this invoice. 

For INV1835182, you do not need to edit the script, but what do you think the correct behaviour should be?

#### invoices3.csv

The date format has changed!
And the columns for amount and date have been switched. 
How can you keep the script working? 

Remember, you should be able to delete your data and run the same script against all files. 

#### invoices4.csv

This file is based on invoices1.csv but with a new column added for currency. 
You now need to update the database schema and script to add this field.

After changing models.py, you will need to run:

```bash
python manage.py makemigrations
python manage.py migrate
```

Update the script to populate this field and update admin.py to view the result. 

If at any time you need to start again, remove the migrations files and delete db.sqlite3 and start from the beginning. 

#### putting it all together

Starting from a blank database, you should be able to run all scripts and see

Invoices imported successfully.
Total invoices: 26
Total suppliers: 3

Invoices imported successfully.
Total invoices: 33
Total suppliers: 3

Invoices imported successfully.
Total invoices: 33
Total suppliers: 3

Invoices imported successfully.
Total invoices: 36
Total suppliers: 3

Invoices imported successfully.
Total invoices: 41
Total suppliers: 3

And view the entire data set in the admin. 