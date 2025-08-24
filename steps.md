## Setting up db

## On Mac

`brew install postgresql@15`

`brew services start postgresql`

`brew services list`

`initdb /opt/homebrew/var/postgresql@14`

`createdb -U your_username mydb`

`psql -d mydb`

`createuser irtizahussain --pwprompt --superuser`

## On Windows

1. Download Installer

2. Go to the official PostgreSQL download page:
   👉 https://www.postgresql.org/download/windows/

3. Download the EDB PostgreSQL Installer for Windows.

4. Run the Installer

5. Double-click the .exe file you downloaded.

6. Select your installation directory.

7. Choose Components

8. Keep the defaults checked:

9. PostgreSQL Server

10. pgAdmin 4 (GUI tool)

11. Stack Builder (optional for extra packages)

12. Set Password for postgres User

13. You’ll be asked to create a password for the superuser account (postgres).

Remember this — you’ll need it to log in.

14. Select Port

Default port is 5432 (leave it unless you have another instance running).

15. Finish Installation

Installer will install PostgreSQL, pgAdmin 4, and configure Windows services.

16. Make sure its running:

`sc query postgresql-x64-15`

17. Add PostgreSQL to PATH (if needed)
    a). If psql isn't recognized in the terminal:
    b). Find the bin directory (e.g., C:\Program Files\PostgreSQL\15\bin)
    Add it to the System PATH:
    c). Right-click This PC → Properties
    Advanced system settings → Environment Variables
    d). Edit Path under "System Variables" → Add the path above
    e). Restart the terminal (e.g., cmd or PowerShell)

18. Open a terminal and connect to PostgreSQL:
    `psql -U postgres -h localhost -p 5432`

    It will prompt for the password you set during installation.

19. 5. Create a database
       Once inside the psql shell:
       `CREATE DATABASE mydb;`
       `\c mydb`

20. (Optional) Create a new user

    ```
    CREATE USER myuser WITH PASSWORD 'mypassword';
    GRANT ALL PRIVILEGES ON DATABASE mydb TO myuser;
    ```

21. Install pgAdmin and connect with the credentials

## Linux

`sudo apt install postgresql postgresql-contrib`
