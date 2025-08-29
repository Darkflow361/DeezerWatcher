name: Deezer Watcher

on:
  schedule:
    - cron: '0 * * * *'   # Vérifie toutes les heures
  workflow_dispatch:      # Permet de le lancer manuellement depuis GitHub

jobs:
  check-deezer:
    runs-on: ubuntu-latest

    steps:
    - name: Checkout repository
      uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.x'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install requests beautifulsoup4

    - name: Run Deezer Watcher
      env:
        DISCORD_WEBHOOK: "https://discord.com/api/webhooks/1411101726999711929/VT79TU0qs6STFp9RcBtNziPoaxBWeXtEs_9ooYGlXsNZeBhN2NIpYhfWH_XVbPLMrwtQ"
      run: |
        python deezer_watcher.py
