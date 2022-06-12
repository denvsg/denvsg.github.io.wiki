import os
import subprocess

a = [14, 25, 73, 42, 51]

b = sorted(a)
c = sorted(a, reverse=True)
print(a)
print(b)
print(c)

print(os.environ.get("PATH"))

all_env = os.environ.get("PATH")
if "git" in all_env.lower():
    print("yes")

env = all_env.split(";")
print(env)
git = [git for git in env if "Git" in git][0]
print(git)
# git_path = git.replace("\\", "/")
cmd_path = os.path.join(git, "..\\usr\\bin")
print(cmd_path)
if os.path.exists(cmd_path):
    print("exist path")
a = subprocess.check_output("ls", shell=True, cwd=f"{cmd_path}")
print(a.decode("utf8"))

print(subprocess.getstatusoutput('git --version'))
print(subprocess.getstatusoutput('node -v'))
