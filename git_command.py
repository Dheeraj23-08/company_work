#Case A: Clone an existing repository
git clone URL
cd project
# edit files
git add .
git commit -m "message"
git push


#Case B: Start a new local project
mkdir project
cd project
git init
# create files
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin URL
git push -u origin main

#case-3 for branching
git clone URL
cd project
git switch -c login-feature(parallle branch name)
# edit files
git add .
git commit -m "message"
git push origin login-feature

#
git pull:- for getting unsaveed upadtes from the github and they we will overlap our local file work
git fetch:- for downloading """"""""



git status	Check repository status
git pull	Get the latest changes from the remote repository
git switch -c feature-name	Create and switch to a new feature branch
git add .	Stage all changes
git commit -m "message"	Save a snapshot of staged changes
git push origin feature-name	Upload your feature branch
git switch main	Switch back to the main branch
git pull origin main	Update your local main branch
git merge feature-name	Merge a feature branch into the current branch (often done locally or by GitHub)
git branch	List local branches