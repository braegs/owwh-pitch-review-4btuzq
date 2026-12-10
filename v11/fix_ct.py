import zipfile,sys,shutil
src,dst=sys.argv[1],sys.argv[2]
zi=zipfile.ZipFile(src);zo=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
for it in zi.infolist():
    d=zi.read(it.filename)
    if it.filename=='[Content_Types].xml': d=d.replace(b'"image/jpg"',b'"image/jpeg"')
    zo.writestr(it,d)
zo.close()
