# Disk full
Error: No space left on device.
Check: df -h
Find large folders: sudo du -xh /var --max-depth=1 | sort -h