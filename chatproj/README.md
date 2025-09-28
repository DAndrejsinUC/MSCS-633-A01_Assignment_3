# chatproj

Small Django project containing a simple chatbot management command.

Contents
- `manage.py` - Django management wrapper
- `chatbot.sqlite3` - SQLite database (local)
- `bot/` - Django app with a management command `chatbot`
- `chatproj/` - Django project settings and WSGI/ASGI

Quick start

1. Create and activate a virtual environment (recommended):

   - Windows (PowerShell):

     ```powershell
     python -m venv .venv; .\.venv\Scripts\Activate.ps1
     ```

2. Install dependencies. This project was developed with Django; if you don't have a `requirements.txt`, install Django directly:

   ```powershell
   pip install django
   ```

3. Apply migrations and create a superuser (if needed):

   ```powershell
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Run the development server:

   ```powershell
   python manage.py runserver
   ```

Running the chatbot management command

This project includes a custom management command `chatbot` located at `bot/management/commands/chatbot.py`.

To run it:

```powershell
python manage.py chatbot
```

Behavior and notes
- The repository includes a local SQLite database (`chatbot.sqlite3`). Be careful when running migrations if you want to preserve its data.
- The `bot` app contains models and a management command that implements the chatbot behavior. Inspect `bot/management/commands/chatbot.py` for details.

Project structure

```
chatproj/
    manage.py
    chatbot.sqlite3
    bot/
        management/commands/chatbot.py   # custom command
        models.py
        views.py
    chatproj/
        settings.py
        urls.py
```

Assumptions
- Python 3.10+ is installed and available as `python` on PATH.
- The user will install dependencies into a virtual environment.

Next steps (optional)
- Add a `requirements.txt` with pinned versions (e.g., `Django==4.2.6`) for reproducibility.
- Add a small `README` section documenting the `chatbot` command options if it accepts arguments.

If you'd like, I can add a `requirements.txt` and/or expand the README with command-specific usage examples.
