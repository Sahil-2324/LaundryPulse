# Linux Files and Navigation Notes (Day 2)

| Command | Purpose | Example |
| :--- | :--- | :--- |
| `pwd` | Print the full path of the current working directory. | `pwd` → `/home/sahil/LaundryPulse` |
| `ls -la` | List all directory contents, including hidden dotfiles, with permissions and sizes. | `ls -la ~/LaundryPulse` |
| `cd` | Change the current working directory. | `cd ~/lab/day2` |
| `mkdir -p` | Create a directory and any missing parent directories in one step. | `mkdir -p ~/lab/day2/{logs,config,data}` |
| `cp -r` | Copy files or entire directories recursively. | `cp -r config/ config_backup/` |
| `mv` | Move or rename files and directories. | `mv data/device.conf.bak data/washer_01.conf` |
| `rm -i` | Remove files interactively, prompting for confirmation before each deletion. | `rm -i config_backup/device.conf` |
| `cat` | Print the entire contents of a file to standard output. | `cat data/washer_01.conf` |
| `less` | Open a file in a scrollable, paginated viewer (`q` to exit). | `less /var/log/syslog` |
| `head` | Display the first 10 lines (or `-n` lines) of a file. | `head -n 5 logs/app.log` |
| `tail -f` | Monitor the end of a file in real time as new lines are appended (`Ctrl+C` to stop). | `tail -f logs/app.log` |
| `nano` | Edit text files directly in the terminal (`Ctrl+O` save, `Ctrl+X` exit). | `nano config/device.conf` |

## Search and Text Processing (Day 3)

| Command | Purpose | Example |
| :--- | :--- | :--- |
| `grep -rn` | Search recursively (`-r`) for a pattern and show line numbers (`-n`). | `grep -rn "ERROR" ~/lab/day3/` |
| `find -name` | Search a directory hierarchy for files matching a name pattern. | `find ~/lab -name "*.log"` |
| `wc -l` | Count the total number of lines in a file or input stream. | `wc -l service.log` |
| `sort` | Sort lines of text alphabetically or numerically (`-n`, `-r`). | `sort error_hours.txt` |
| `uniq -c` | Collapse adjacent duplicate lines and prefix each with its count. | `sort hours.txt \| uniq -c` |
| `cut` | Extract specific columns or character ranges from each line. | `cut -d ' ' -f2 service.log \| cut -c1-2` |
| `awk '{print $1}'` | Extract whitespace-delimited fields or run pattern-action text processing. | `awk '{print $3, $4}' service.log` |
| `\|` (Pipe) | Pass standard output (`stdout`) from one command directly as input (`stdin`) to the next. | `grep "ERROR" service.log \| wc -l` |
| `>` | Redirect `stdout` to a file, overwriting existing contents. | `echo "header" > report.txt` |
| `>>` | Redirect `stdout` to a file, appending to the end without overwriting. | `echo "footer" >> report.txt` |
| `2>&1` | Redirect standard error (`stderr`, fd 2) to the same destination as `stdout` (fd 1). | `ls valid missing > out.log 2>&1` |

## Users and Permissions (Day 4)

| Command | Purpose | Example |
| :--- | :--- | :--- |
| `whoami` | Print the effective username of the current session. | `whoami` → `sahil` |
| `id` | Display numeric UID, primary GID, and all group memberships. | `id laundrypulse` |
| `groups` | List the group names a user belongs to. | `groups sahil` |
| `sudo` | Execute a single command with `root` (superuser) privileges. | `sudo mkdir -p /opt/laundrypulse` |
| `useradd -r` | Create a non-interactive system user account for running services. | `sudo useradd -r -s /usr/sbin/nologin laundrypulse` |
| `chown` | Change the user and/or group ownership of files and directories. | `sudo chown -R laundrypulse:laundrypulse /opt/laundrypulse` |
| `chmod 750` | Set directory permissions to `rwxr-x---` (owner full, group read/enter, others none). | `sudo chmod 750 /opt/laundrypulse` |
| `chmod 640` | Set file permissions to `rw-r-----` (owner read/write, group read, others none). | `sudo chmod 640 /opt/laundrypulse/config.env` |

## Processes and Environment (Day 5)

| Command | Purpose | Example |
| :--- | :--- | :--- |
| `ps aux` | List all running processes with user, PID, CPU/RAM usage, and command. | `ps aux \| grep heartbeat_worker.py` |
| `top` / `htop` | Interactive real-time viewer of running processes and system resource load (`q` to exit). | `top` |
| `kill -15 <PID>` | Send `SIGTERM` to request a graceful shutdown so the process can clean up. | `kill -15 4821` |
| `kill -9 <PID>` | Send `SIGKILL` to force-terminate an unresponsive process immediately. | `kill -9 4821` |
| `jobs` | List active background or stopped jobs in the current shell session. | `jobs -l` |
| `bg` | Resume a suspended (`Ctrl+Z`) job in the background. | `bg %1` |
| `fg` | Bring a background or suspended job back to the foreground. | `fg %1` |
| `nohup` | Run a command immune to hangup (`SIGHUP`) signals when closing the terminal. | `nohup python3 heartbeat_worker.py > worker.log 2>&1 &` |
| `env` | Print all currently exported environment variables. | `env \| grep LAUNDRYPULSE` |
| `export` | Set an environment variable so child processes inherit it. | `export LAUNDRYPULSE_ENV="development"` |
| `~/.bashrc` | Shell startup script executed for interactive Bash sessions to persist variables/aliases. | `source ~/.bashrc` |

## Networking Basics (Day 6)

| Command | Purpose | Example |
| :--- | :--- | :--- |
| `ip a` | Display all network interfaces and their assigned IPv4/IPv6 addresses. | `ip a` |
| `ip route` | Show the kernel routing table and default gateway. | `ip route` |
| `ping` | Test ICMP reachability and round-trip latency to a host (`-c` sets packet count). | `ping -c 3 8.8.8.8` |
| `ss -tulpn` | List all listening TCP/UDP sockets with numeric ports and owning PIDs. | `ss -tulpn \| grep 8080` |
| `curl -v` | Make an HTTP request and print verbose request/response headers and body. | `curl -v http://127.0.0.1:8080/` |
| `dig` | Query DNS servers to resolve domain names to IP addresses. | `dig +short github.com` |
| `nc -zv` | Probe whether a specific TCP port on a host is open and accepting connections. | `nc -zv 127.0.0.1 1883` |

## Git and GitHub (Day 8)

| Command | Purpose | Example |
| :--- | :--- | :--- |
| `git status` | Show staged, unstaged, and untracked files in the working tree. | `git status` |
| `git add` | Stage file changes for the next commit. | `git add .` |
| `git commit -m` | Record staged changes in repository history with a message. | `git commit -m "feat: add config loader"` |
| `git log --oneline` | Display a compact single-line summary of commit history. | `git log --oneline -n 5` |
| `git branch` | List, create, or delete local branches. | `git branch -a` |
| `git switch` | Switch between branches (`-c` creates a new branch). | `git switch main` |
| `git merge` | Merge changes from a target branch into your current branch. | `git merge docs/add-git-notes` |
| `git push` | Upload local branch commits to the remote GitHub repository. | `git push -u origin main` |
| `git pull` | Fetch and integrate changes from the remote repository into your local branch. | `git pull origin main` |
