import os,subprocess,signal,time
start=time.monotonic()
w=subprocess.Popen(['sh','scratch/bounded.sh','scratch/EligibleAttempt'], start_new_session=True)
while w.poll() is None:
    snapshot=subprocess.check_output(['ps','-Ao','pgid=,rss=,comm='],text=True)
    rss=sum(int(fields[1]) for fields in (s.split() for s in snapshot.splitlines()) if len(fields)>1 and fields[0]==str(w.pid))
    if rss>6200000 or time.monotonic()-start>50:
        print('local limit',rss,'KiB',int(time.monotonic()-start),'s')
        os.killpg(w.pid,signal.SIGINT)
        break
    time.sleep(0.35)
print('exit code',w.wait())
