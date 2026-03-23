# Django Notes

- start the project by 'django-admin startproject myproject'
- after there are some files it will create automatically
- ### asgi.py

  - stands for asynchrounous server gateway interface
  - file that allows responsive and allow multiple request at the same time
  - can set up realtime features here (chat apps etc)

- ### settings.py

  - very important
  - contains configuration settings for your project
  - for example databse settings, secret keys
  - in that file usually DEBUG=True because we're in development phase, but turn that to False when you go for production
  - STATIC_URL is for your assets
  - there are also middleware, installed apps settings so you can easily modify if you want

- ### urls.py

  - basically maps url for your views functions

- ### wsgi.py

  - it is a standard interface between web servers and python web applications
  - this file serves as an entry ppoint for wsgi applications

- ### manage.py
  - very important
  - it is a command line utility that comes from every django project
  - manage.py provides various commands for performing common tasks such as
    - creating db tables
    - running development servers
    - creating super users
    - also running tests

## STARTING A PROJECT

- go to the created folder 'cd myfirstdjango'
- then 'python manage.py startapp myfirstapp'
- to start the server 'python manage.py runserver'
- uv venv creates the enviornment then you can add dependencies using uv add (uv init for focuses on the project structure wheras uv venv focus on the enviornment)
- ### Workflow Example:
  - Initialize Project: uv init my-project
  - Move In: cd my-project
  - Create Venv: uv venv (Alternatively, uv run will automatically create one if it is missing).
  - Add Dependencies: uv add requests (Installs into .venv and updates pyproject.toml).
  - Run Code: uv run main.py (Executes the script inside the virtual environment).
  - to see current packages on the enviornment 'uv pip list'

### files after created django project via 'python manage.py startapp myfirstapp'

- ## **init**.py

  - import your app module inside your django project

- ## admin.py

  - register your app's models in django aadmin pannel
  - by registering your models here, django is going to provide user friendly interface to interact with data model directly from the admin interface

- ## apps.py

  - contains configuration class for your application
  - to store each applcation's specific settings in that file

- ## models.py

  - one of the most important file
  - here you define data models for your app
  - each class in models.py represent a database table

- ## tests.py

  - for write unit test for your applications functionality

- ## views.py
  - handles req, res logic for your application

# Workflow

## 1. store the name of your application(in apps.py) in settings.py

- in settings.py go to INSTALLED_APPS, add it (myfirstproject.apps.MyfirstappConfig)

## 2. go to views.py

- import http response (from django.http import HttpResponse)
- create an index function (see in views.py)

## 3. handle URL Routing

- we need to create manually on applications level there is also url.py outside but that is not we want
- if you have more applicattion youu have to create each applicatioin an urls.py
- so create that (see that in code)
- in urls.py we define the url patters to match index view to this urls

## 4. wire the views, urls into main project

- we go to the urls.py (outside of the project)
- and include the urls from the project (see the code)
- when you click save there will be a db.sqlite3 automatiically will be created

## 5. run the server

- python manage.py runserver
- check your index view show on the browser

## 6. database setup

- go to models.py
- create a model by defining a class (class Tour - see that in code)
- there is a migration folder
- migrations are django way to propagate changes for our models (add a field, change a field data type etc )

## 7. migrate our changes

- for that first go to settings.py and check our app is in the INSTALLED_APPS
- migrate it with 'python manage.py makemigrations'
- you can now check inside of the migrations folder
- now we make these migrations into the database with 'python manage.py migrate'

## 8. databse records

- first in you virtual enviornment 'uv add ipython'
- on the terminal type 'python manage.py shell'
- import the Tour class
  - ### from myfirstapp.models import Tour
- instantiate an object from that Tour class
  - ### to1 = Tour(origin_country="Japan", destination_country="China", no_of_nights=10, price=8000)
- now we created our first tour in the table. in our python shell if you add to1 + enter, it will give you Tour object so this is not enough so we must create a dunder method **Str**

- so in out models.py create **Str** (see in code)
- now in terminal we ccreate the instance which is to1 then to1.save() to save in the database

## 9. Render HTML template

- go to views.py, there is an import called 'render'. It's only purpose is to render HTML pages
- render the HTML page there (see code)
- create templates/tours/index.html inside your application folder
- inside your index.html we're going to use django template language
- django template language allows to add looping, conditionals, functions etc inside your html file
- now go to the views.py then fetch all tours data there (see code)

## 10. Admin dashboard

- for that we need to interact with admin.py (see code, comments)
- create a super user by 'python manage.py createsuperuser' this will ask you credentials give it and register as a super user
- then go to the browser and type (127.0.01/admin), you have an admin panel that you manage your models (add tour, edit tour, delete tour etc)
- also you can add user there
- you can also create group and add the authorizations (who can do what)
- if you go to admin dashboard some users you created might not have staff status meaning they don't have access to the admin dashboard you can change it by go to their profile and check staff status

## 11. Render static assets

- images, css styles, js files etc
- what is django approach to static files
  - we create STATICFILES_DIRS in settings.py so that django knows the location of the static files
- create a folder called static (inside create folders for images, styles, js)
- go to bottom of the settings.py , we can see STATIC_URL = 'static/' (this is the base url for static files)
- there is also base url for serving media files, which are user uploaded contents by convention we put like
  MEDIA_URL = 'images/' below static url (this is anything uploaded by useres eg: profile pic, document upload, etc)
- STATICFILES_DIRS is a tuple which contain all the paths to the directories within the project
  (see in code settings.py)
- if you want to include static assets inside your html file you have to load it like
  {% load static %} (see index.html)
- link your styles.css (see code index.html)
- link the javascript files (see code index.html)

## 12. Django Forms

- django forms contains,

  - ### validating inputs
  - ### security
    - csrf tokens this prevents malicious submission of forms
  - ### you define once reuse anywhere
  - ### customization

- first create forms.py (this is the main file we're going to create our forms)
- create ContactForm class and define fields (see the code)
- create a method that handling sending an email once the form validated (see code)
- go to views.py and create methods (see the code under contact form comment)
- go to urls.py and add the form urls
- now create the form files

## 13. Authentication

- django gives registration, login, logout functionalities
- django.contrib.auth gives you the framework for authentication (it is by default implemented in your settings.py)
- this section covered in Django_Authentication
- first you start with user registration, before that go to settings.py and see django.contrib things on INSTALLED_APPS these are very important for authentication, add STATICFILESDIRS (see code in settings.py)
- now create forms.py & create registration form (see code in forms.py)
- views to handle user registration, login, logout (see in views.py)
- then we view the home_view page only if the user is loggged in (see in views.py)
- add protected view functionality (see in views.py)
- create templates (see folder structure in templates folder)
- create static folder structure
- start with migration (python manage.py makemigrations after that do python manage.py migrate)
- design registration.html
- design login.html
- design logout.html
- design home.html
- design protected.html
- now set the urls ( create urls.py file in your application then set up this urls.py into the main urls.py)
- set up our manually created urls.py
- go to settings.py to configure something after redirect to page after we log in (see settings.py)
