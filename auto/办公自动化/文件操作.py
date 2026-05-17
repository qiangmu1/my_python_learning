path_homework=r'C:\Users\29787\Desktop\作业'
path_download=r"C:\Users\29787\Downloads"
path_word=r"C:\Users\29787\Documents"
import os,shutil
double1=[]
double2=[]
for path,dirs,files in os.walk(path_download):
    for file in files:
        if file.endswith('.cpp') or file.endswith('.c') or file.endswith('.exe'):
             if os.path.exists(os.path.join(path_homework,file)):
                double1.append(file)
             else:
                 shutil.move(os.path.join(path,file),os.path.join(path_homework,file))
for path,dirs,files in os.walk(path_word):
    for file in files:
        if file.endswith('.cpp') or file.endswith('.c') or file.endswith('.exe'):
             if os.path.exists(os.path.join(path_homework,file)):
                 double2.append(file)
             else:
                 shutil.move(os.path.join(path,file),os.path.join(path_homework,file))
import filecmp
for i in double1:
    file1 = os.path.join(path_homework, i)
    file2=os.path.join(path_download,i)
    sign=filecmp.cmp(file1,file2)
    if sign:
        print('文件',i,'重复')
    else:
        name=i.split('.')
        name[0]+='(1)'
        name[0]+='.'+name[1]
        file1 = os.path.join(path_homework, name[0])
        file2 = os.path.join(path_download, i)
        shutil.move(file2,file1)
