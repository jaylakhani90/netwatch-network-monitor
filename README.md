
# NetWatch - Network Health Monitoring Dashboard

**Student:** Jay Lakhani  
**Program:** Computer Systems Technician  
**College:** St. Lawrence College  
**Target Employer:** Bell Canada  

## Project Overview

NetWatch is a Python-based network monitoring application
that helps IT support technicians identify service outages,
measure connection latency and generate network health reports.

## Industry Challenge

Telecommunications companies depend on reliable network
infrastructure. Unexpected service interruptions can affect
customers and business operations.

NetWatch demonstrates how connectivity monitoring can help
technicians identify and document service interruptions.

## How to Run

1. Install Python 3.10 or newer.
2. Download this repository using Code > Download ZIP.
3. Extract the ZIP file and open a terminal in the project folder.
4. Install the required dependencies:

   python -m pip install -r requirements.txt

5. Start the application:

   python app.py

6. Open a second terminal and start the local test server:

   python -m http.server 8001 --bind 127.0.0.1

7. Open http://127.0.0.1:5000 in your browser.

## Key Features

- Real-time TCP connectivity checks on refresh.
- Connection latency measurement in milliseconds.
- Colour-coded online and offline service indicators.
- Network failure and recovery detection.
- Downloadable CSV network health reports.

## Testing

With both servers running, the dashboard displays three
configured services, two online and one intentionally offline.

Stop the test server on port 8001 and refresh the dashboard
to demonstrate service failure detection.

Restart the test server to demonstrate service recovery.

Click Download CSV Report to export the monitoring results.

## Technologies Used

- Python
- Flask
- HTML5
- CSS3
- TCP/IP networking
- CSV reporting
- GitHub version control

## Project Structure

    netwatch-network-monitor/
    |-- app.py
    |-- requirements.txt
    |-- .gitignore
    |-- README.md
    |-- templates/
        |-- index.html

## Industry Reference

Canadian Radio-television and Telecommunications Commission
(CRTC), Telecom Decision 2025-225: Notification of major
service outages.

https://crtc.gc.ca/eng/comm/telecom/notifresilienc.htm

## Future Improvements

- Automatic background monitoring.
- Email notifications for service failures.
- Historical performance graphs.
- Centralized monitoring of multiple authorized servers.
- Secure user authentication.

## Project Scope

This is an educational prototype using local test services.
It is not affiliated with Bell Canada and does not access
Bell Canada's internal infrastructure.
