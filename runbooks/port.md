# Port already in use
Error: Bind failed, address already in use.
Check: sudo ss -ltnp | grep :8080
Confirm what the process is before stopping it.