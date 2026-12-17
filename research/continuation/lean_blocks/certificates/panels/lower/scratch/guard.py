import subprocess as sub,os,signal,sys,time,re
def used():
    s=sub.check_output(['sysctl','-n','vm.swapusage'],text=True)
    return float(re.search(r'used =\s*([\d.]+)',s)[1])
limit=used()+3200
worker=sub.Popen(sys.argv[1:],start_new_session=True)
while worker.poll() is None:
    if used()>limit:
        os.killpg(worker.pid,signal.SIGINT)
        print('Stopped on increased swap use.')
        break
    time.sleep(0.4)
sys.exit(worker.wait())
