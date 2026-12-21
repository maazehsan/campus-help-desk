# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

**Name:** Maaz Ehsan  **Qalam ID:** 610568  **Class:** BSCS16-C
**GitHub repository:** https://github.com/maazehsan/campus-help-desk

## 1. Design and why I chose it

I kept everything small and simple, because a simple solution that works is better than a large one that does not.

- **Web page:** one plain `index.html` with a separate `style.css`. No framework is needed for a page that only shows information. A separate stylesheet keeps content and looks apart and also gives me a second request to inspect in the Network panel. The page has a title, a short description and four numbered steps for reporting a problem.
- **Data:** CSV cleaned by hand, then loaded into SQLite. SQLite is a single file, needs no server and is enough for a few hundred devices. The table uses `PRIMARY KEY` on `device_id` and `NOT NULL` on every column so that bad data cannot come back.
- **Program:** a command-line Python script. Plain `input()` works on any lab computer.
- **Version control:** Git and GitHub, so every change is recorded and reviewable.
![Git](screenshots/version-control.png)
![Pull Request](screenshots/pull-request.png)
![](screenshots/merged-pull-request.png)

## 2. Browser evidence: 200 and 404

I ran `python -m http.server 8000` and opened `http://localhost:8000` with the Network panel open (F12).

| Request | Status | Why |
|---------|--------|-----|
| `GET /` (index.html) | **200 OK** | The file exists, so the server returned it. (Also `style.css` returned 200.) |
| `GET /printer-status.html` | **404 Not Found** | I deliberately linked to a page that does not exist. |

![200 request](screenshots/200.png)
![404 request](screenshots/404.png)
![Server](screenshots/server.png)
**Why 404 does not mean the server is down:** a 404 is itself a reply from the server. To send it, the server must be running, must have received my request and must have understood it. It only says that this one path has no file. If the server were really down, the browser would show "connection refused" or a timeout and there would be no HTTP status code at all.

## 3. Data cleaning decisions and query results

Raw file had 7 rows; clean file has 6.

| Problem | Example | Decision | Reason |
|---------|---------|----------|--------|
| Extra spaces | `" desktop "` | Trimmed leading/trailing spaces | Otherwise `"desktop "` would not match `"Desktop"` in a query. |
| Mixed capitals | `LAPTOP`, `printer`, `active` | Converted to Title Case (`Laptop`, `Printer`, `Active`) | One spelling per value so `GROUP BY` and `WHERE` count correctly. |
| Repeated ID | `D203` appears twice | Kept one row, removed the other | `device_id` must be unique; it is the primary key. The two rows described the same printer in Lab A. |
| Missing value | second `D203` row has empty status | Kept the row **with** a status (`Repair`) and dropped the incomplete duplicate | Guessing a status would invent data; the complete row already holds the true value. |

I did not change the `assigned_to` names, because they are already consistent.

**Queries** (`queries.sql`, run on `devices.db`):

1. *Which devices need repair?* `SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Repair';`
   Result: **D203 Printer (Lab A)** and **D206 Desktop (Bilal)**.
   ![Query1](screenshots/query1.png)
2. *How many devices of each type?* `... GROUP BY device_type`
   Result: Desktop 2, Laptop 2, Printer 1, Router 1.
   ![Query2](screenshots/query2.png)
3. *How many devices per status?* `... GROUP BY status`
   Result: Active 3, Repair 2, Spare 1.
![Query3](screenshots/query3.png)
## 4. Program test cases (`backup_estimator.py`)

Formula: time = (total MB × 8) ÷ Mbps, and 1 GB = 1024 MB. My own feature: **number of backup copies** (space and time are multiplied) and a **low-space warning** (when less than 10% of the storage would remain).

| # | Input | Predicted result | Actual result |
|---|-------|------------------|---------------|
| 1 Normal | 3 files (500, 250, 250 MB); 10 GB; 100 Mbps; 2 copies | Total 1000 MB = 0.977 GB. Two copies need 1.953 GB, which fits in 10 GB (8.047 GB left). Time = 1000×8÷100 = 80 s per copy, so 160 s in total. No warning. | Same: 1000.00 MB, 1.953 GB needed, 160 seconds (2m 40s), FITS, 8.047 GB left. |
| 2 Invalid | 1 file; size `0`, then `-5`, then `abc`, then `100`; 1 GB; 8 Mbps; 1 copy | `0` and `-5` are rejected ("must be greater than zero"), `abc` is rejected ("type a number"), the program asks again and then accepts 100. 100 MB needs 100×8÷8 = 100 s and fits. | Same messages shown; then 100 MB, 100 seconds, FITS. |
| 3 Low space | 1 file of 1000 MB; 1 GB; 8 Mbps; 1 copy | 0.977 GB fits, but only 0.023 GB (2.3%) is left, so a low-space warning appears. Time = 1000 s. | Fits, 0.023 GB left, WARNING shown, 1000 seconds. |

![Backup Estimator](screenshots/backup_estimator.png)
## 5. Cloud and virtual machine plan

| Item | Where | Service model | Why |
|------|-------|---------------|-----|
| Working records (`devices.db`, CSVs), help desk page during the lab | **Local** (lab computer) | none | Fast, works offline and the staff control it directly. |
| Backup copy of records and repository | **Cloud**: Google Drive / OneDrive (approved storage) and GitHub | **SaaS** | The provider runs everything; we only use it. Gives an off-site copy if the lab computer fails. |
| Public hosting of the help desk page (if needed later) | **Cloud**: a service such as GitHub Pages or Render | **PaaS** | We upload only the site; the provider manages servers and the operating system. |
| Linux practice environment | **Virtual machine** (VirtualBox locally, or a cloud VM such as AWS EC2 / Azure VM) | **IaaS** (for a cloud VM) | We get a raw machine and manage the operating system ourselves. A mistake can be undone by deleting the VM, so the real lab is safe. |

**View-only sharing test:** I shared a fictional file (`sample_devices.csv`, fictional data only) with a classmate as **Viewer**, confirmed that the person could open but not edit it, and then removed the access. 
![](screenshots/share.png)
![](screenshots/share-remove-access.png)
| # | Risk | One way to reduce it |
|---|------|----------------------|
| 1 | Data loss (disk failure, deleted file) | Keep a second backup copy in the cloud and test restoring it. |
| 2 | Unauthorised access to shared files or accounts | Share with *Viewer* only, to named people, remove access when finished, and use strong passwords with two-factor authentication. |
| 3 | Real personal data or passwords uploaded by mistake | Use fictional data only, and keep secrets out of Git with `.gitignore`. |

## 6. One problem I faced

**Problem:** the first time I tried to remove the duplicate `D203`, I was unsure which of the two rows to keep, because one had no status.
**Solution:** I compared both rows. They matched except for the empty status, so I kept the complete one instead of guessing a value. I then added `PRIMARY KEY` and `NOT NULL` to the table so SQLite would refuse such rows in future.
**Improvement:** I would write a Python script that cleans the CSV automatically so new records are cleaned the same way every time, and I would add a web form that stores problem reports in the database.

## Optional challenge: the page does not open on a classmate's computer

Check in this order, stopping at the first failure:

1. **Connection:** is the classmate on the same network (Wi-Fi/LAN) as the server computer? Test with `ping <server IP>`.
2. **IP address:** `localhost` always means *the computer you are using*, so my `http://localhost:8000` only works on my own machine. My classmate must use my real IP, e.g. `http://192.168.x.x:8000` (find it with `ipconfig` on Windows or `ip a` on Linux).
3. **Server:** is `python -m http.server 8000` still running? Is the port right? Does the firewall allow port 8000? (Test on my own machine first.)
4. **HTTP status:** if a page loads with a code, read it: 200 = fine, 404 = wrong path or missing file, 403 = permission problem, 500 = server error. A browser error with no code (refused, timed out) points back to steps 1–3.