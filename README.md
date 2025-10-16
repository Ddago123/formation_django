# formation_django
application crud en django pour gerer la liste des étudiants

Voici toutes les étapes à suivre pour importer et exécuter un projet Django dans Visual Studio Code (VS Code)

1. Lance VS Code.

2. Clique sur File → Open Folder...

3. Sélectionne le dossier racine du projet (celui qui contient manage.py).

4. Créer (ou activer) un environnement virtuel Cela permet d’isoler les dépendances du projet.


	4.1.	Sur Windows :
		python -m venv venv
		.\venv\Scripts\activate (pour windows)
	
	4.2. Sur macOS / Linux :
		python3 -m venv venv
		source venv/bin/activate

5. Installer les dépendances du projet : pip install -r requirements.txt ou pip install django

6. Installer les dépendances du projet : python manage.py migrate


7. Créer un superutilisateur : python manage.py createsuperuser

8. Lancer le serveur de développement : python manage.py runserver

9. Puis ouvre ton navigateur à l’adresse : http://127.0.0.1:8000/
