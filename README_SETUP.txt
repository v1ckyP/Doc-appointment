MEDIBOOK - DJANGO + MYSQL
=========================

WHAT IS INCLUDED
----------------
- Original MediBook homepage styling and the five supplied image assets.
- Patient registration, patient login, profile and dashboard.
- Separate doctor login and doctor dashboard.
- Doctor directory and doctor profile pages.
- Appointment request, patient cancellation and doctor approval/rejection/completion.
- Django admin management for patients, doctors, specializations and appointments.

IMPORTANT DATABASE NOTE
-----------------------
This project is configured to use your existing MySQL database named
medibook_db. No database is dropped or recreated. Back up the database
before applying schema changes.

The Doctor table receives one new nullable column named user_id. Existing
doctor rows are preserved because the new field is nullable.

SETUP ON WINDOWS POWERSHELL
---------------------------
1. Extract this ZIP to your project folder.

2. Open PowerShell in the folder that contains manage.py.

3. Activate your existing virtual environment, if you kept it separately:
   .\venv\Scripts\Activate.ps1

4. Install dependencies if required:
   pip install -r requirements.txt

5. Set the MySQL password for this PowerShell session (replace the value
   with the password already used by your local MySQL installation):
   $env:MEDIBOOK_DB_PASSWORD = "YOUR_MYSQL_PASSWORD"

6. Apply migrations. This updates the existing database; it does not reset it:
   python manage.py migrate

7. Start the development server:
   python manage.py runserver

8. Open:
   http://127.0.0.1:8000/

PATIENT ACCOUNTS
----------------
Patients can register from the Register button. They can then log in using
the Patient Login button.

DOCTOR LOGIN SETUP (ADMIN)
--------------------------
Doctor accounts are created by the administrator:

1. Open /admin/ and log in with your Django superuser.
2. Under Users, add a Django user for the doctor. Set a username and password.
3. Open Doctors, edit the matching doctor record, and select that user in
   the "Doctor login" field.
4. Save. The doctor can now use /doctors/login/ with that username/password.

Existing doctor records are not automatically assigned login users. This is
intentional: the administrator decides which user belongs to each doctor.

ADMIN
-----
/admin/ is the Django administration site. Use your existing superuser.

DATABASE AND CREDENTIAL SAFETY
------------------------------
The original archive contained a literal MySQL password in config/settings.py.
This updated project reads it from MEDIBOOK_DB_PASSWORD instead, so no
database password is stored in this ZIP. Do not upload your real password.

IMAGES
------
The existing hero-doctor.png and doctor1.png through doctor4.png files are
included under static/images/.

NOTES
-----
- This is a college/demo development setup. Do not deploy DEBUG=True or the
  sample development SECRET_KEY to a public production server.
- Existing sample patient credentials from your seed_data.py are not changed.
- If you already have a running local server, stop it with Ctrl+C before
  applying migrations and restarting.
