Python Flask backend

User Registration 
User Login
Update Profile
Delete Profile



step 1 is create a virtual env 
python3 -m venv .venv

enter the environment 
source .venv/bin/activate

install the dependencies
pip install flask flask_sqlalchemy flask_bcrypt flask_jwt_extended


Load requirements.txt
pip freeze > requirements.txt


Install dependencies if incase you clone the project
pip install -r requirements.txt


create the database 


apis 
/register  POST  Creates account
/login     POST  login
/profile   Get   get the profile
/profile   PUT   update the profile
/profile   Delete helps us delete a profile 
