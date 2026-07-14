# Walkthrough - Advanced Search, Resilient Caching, and Async Backend Jobs

We have completed the implementation of the advanced search features, thread-based async scheduled tasks, and the resilient cache configuration. Below is a detailed walkthrough of all the features and instructions on how to verify them yourself.

## Features Implemented

### 1. Advanced Category-Based Search
* **Unified Route**: Extended the `/search` API inside [search_apis.py](file:///c:/Users/vatsa/Downloads/trekking-management-app/backend/controllers/search_apis.py) to support searching for **Treks**, **Users (Trekkers)**, and **Staff Members** by adding a `type` filter.
* **Modern Frontend Selector**: Redesigned [SearchView.vue](file:///c:/Users/vatsa/Downloads/trekking-management-app/frontend/src/views/SearchView.vue) with a search category dropdown. Depending on the selection, the UI dynamically displays location/difficulty filters (for treks) or a name/email keyword input (for users/staff).
* **Caching Integration**: Caches trek search queries for 2 minutes to optimize database load and API response times.

### 2. Async Export (No Celery)
* **Thread-Based Background Worker**: Changed [user_apis.py](file:///c:/Users/vatsa/Downloads/trekking-management-app/backend/controllers/user_apis.py) to run the `export_bookings_csv` task in a Python background thread instead of using Celery. This removes broker dependencies.
* **Student/User Dashboard Trigger**: Added the "Export Booking History (CSV)" trigger button to [UserDashboard.vue](file:///c:/Users/vatsa/Downloads/trekking-management-app/frontend/src/views/UserDashboard.vue) in addition to the booking history view.
* **Clickable Downloads**: Formatted notification messages in [NotificationsView.vue](file:///c:/Users/vatsa/Downloads/trekking-management-app/frontend/src/views/NotificationsView.vue) using regular expressions to parse static export URLs and render a styled, green **"Download CSV File"** button.

### 3. Background Jobs Scheduler
* **Startup & Time-Based Scheduling**: Implemented a lightweight scheduling thread inside [app.py](file:///c:/Users/vatsa/Downloads/trekking-management-app/backend/app.py) that starts automatically when Flask launches.
* **Execution Times**: Runs **Daily Reminders** at 9:00 AM every day and the **Monthly HTML Activity Report** at 8:00 AM on the 1st of every month.
* **Startup Run for Immediate Verification**: The scheduler automatically executes both tasks *once* shortly after booting, allowing instant testing.
* **Google Chat Webhooks, Email, & SMS Integration**:
  * **Daily Reminders** logs notifications to console/stdout representing `[Email]` and `[SMS]` formats. If `GCHAT_WEBHOOK_URL` is set in your environment variables, it uses `urllib.request` to send a live webhook card payload to your Google Chat space.
  * **Monthly Report** generates an HTML overview of trek/user statistics under `static/exports/monthly_report.html`, sends a notification link to the Admin, and simulates sending an email to the Admin.

### 4. Resilient Caching (SmartCache)
* **Redis Connection Fallback**: Rewrote [controllers/cache.py](file:///c:/Users/vatsa/Downloads/trekking-management-app/backend/controllers/cache.py) with a `SmartCache` wrapper. If a local Redis server is running, the app uses it for caching. If Redis is down or unavailable, it transparently falls back to an in-memory dictionary-based cache with key expiry, preventing connection-timeout crashes.

---

## How to Test and Verify

### Step 1: Start the Application
1. Double-click or run `run_project.bat` to launch all services.
2. Observe the terminal logs. Shortly after the Flask backend starts, you should see output demonstrating the automatic startup execution of the scheduled jobs:
   ```text
   --- Background Tasks Scheduler Started (No Celery) ---
   --- Triggering Scheduled Tasks Once at Startup for Verification ---
   [Email] Sending to user@tma.com: Reminder: Explore and book your next trek today!
   [G-Chat] (No webhook URL configured) Mock sending: Hello Test User! ...
   [Email] Sending Monthly Activity Report (HTML) to Admin (admin@tma.com).
   Report Link: http://127.0.0.1:5000/static/exports/monthly_report.html
   Monthly Activity HTML Report Generated
   ```

### Step 2: Test Advanced Search
1. Open the application in your browser and log in.
2. Navigate to the **Search** page in the navbar.
3. Change the **Search Category** dropdown to **Users (Trekkers)** or **Staff Members**.
4. Type `vatsal` or `Test` in the search input and hit enter (or click **Search**).
5. Verify that the table results display the registered accounts matching your query.
6. Toggle back to **Trek Routes** and check if searching by location or difficulty works.

### Step 3: Trigger CSV Export
1. Go to the **User Dashboard** or **Booking History** page.
2. Click the **Export Booking History (CSV)** button.
3. You will receive an alert popup: *"Export task started in background. You will receive a notification with a download link once it is ready."* Click OK.

### Step 4: Download CSV from Notifications
1. Go to the **Notifications** page from the navbar.
2. You will find a notification: *"Your booking history export is ready. Download here..."*
3. Verify that a green **"Download CSV File"** button is displayed next to the text. Click it to download your CSV report directly.

### Step 5: (Optional) Test Real Google Chat Webhooks
To verify real Google Chat notifications:
1. Stop the backend server.
2. Set the environment variable:
   `set GCHAT_WEBHOOK_URL="your-google-chat-webhook-url-here"`
3. Start the backend (`python app.py` inside the `backend` folder) and check your Google Chat room!
