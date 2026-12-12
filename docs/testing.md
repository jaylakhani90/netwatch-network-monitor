
# NetWatch - Functional Testing

## Test Environment

- Operating System: Windows 11
- Python: 3.14.11
- Flask: 3.1.3
- Web Browser: Google Chrome

## Test Results

| Test | Expected Result | Result |
|---|---|---|
| Application launch | Dashboard opens successfully | PASS |
| Connectivity monitoring | Two online and one offline service | PASS |
| TCP latency measurement | Response time displayed in milliseconds | PASS |
| Failure detection | Stopped service appears offline | PASS |
| Service recovery | Restarted service returns online | PASS |
| CSV report generation | Report downloads with monitoring results | PASS |

## Failure and Recovery Testing

The local test server on port 8001 was stopped.
After refreshing the dashboard, NetWatch displayed
one online service and two offline services.

The test server was restarted to restore connectivity.

## CSV Report Testing

The generated CSV report was opened using Microsoft Excel
and contained service names, network endpoints,
connection status, TCP latency and timestamps.

## Conclusion

Testing demonstrated that NetWatch can monitor local
network services, identify connectivity failures and
export network health reports.

This testing was conducted in a local educational
environment, not on Bell Canada's infrastructure.
