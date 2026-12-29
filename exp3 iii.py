import os
import stat
import sys
import time

directory = sys.argv[1] if len(sys.argv) > 1 else "."

# ---- stat(): file status information ----
st = os.stat(directory)
print("stat() information for:", directory)
print(" Inode number\t:", st.st_ino)
print(" File type/mode :", stat.filemode(st.st_mode))
print(" Hard links\t:", st.st_nlink)
print(" Owner UID/GID :", st.st_uid, "/", st.st_gid)
print(" Size (bytes)\t:", st.st_size)
print(" Last modified :", time.ctime(st.st_mtime))

# ---- opendir() + readdir(): os.scandir opens the directory stream and
#     each iteration reads the next directory entry ----
print("\nContents of directory (opendir/readdir):")
print(" %-15s %-10s %10s" % ("NAME", "TYPE", "SIZE"))
with os.scandir(directory) as dirp:  # opendir()
    for entry in sorted(dirp, key=lambda e: e.name):  # readdir() loop
        info = entry.stat()
        kind = "directory" if entry.is_dir() else "file"
        print(" %-15s %-10s %10d" % (entry.name, kind, info.st_size))
# Leaving the 'with' block calls closedir().
